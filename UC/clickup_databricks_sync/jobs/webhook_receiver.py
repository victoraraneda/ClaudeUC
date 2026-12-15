"""
webhook_receiver.py
====================
Receiver liviano para el webhook de ClickUp. Su único trabajo es:

  1. Validar la firma HMAC-SHA256 del payload (header `X-Signature`) contra
     el `secret` que ClickUp entregó al crear el webhook (ver
     setup_webhook.py). Esto evita que cualquiera que descubra la URL pueda
     disparar sincronizaciones falsas.
  2. Revisar los `history_items` del payload para confirmar que el cambio
     relevante ocurrió: la tarea "producto" pasó a status `gobd gate` (el
     gate de gobernanza, después de QA DEV y Documentación, antes de pasar a
     producción). Cualquier otro evento se descarta sin llamar a Databricks.
  3. Si corresponde, llamar a la API de Jobs de Databricks (`run-now`) para
     disparar `sync_clickup_gobernanza.py` en modo "una tarea", pasando el
     `task_id` como parámetro. El notebook hace el trabajo pesado; este
     receiver solo debe responder rápido (ClickUp espera un 200 en pocos
     segundos) y no necesita ninguna librería de Databricks.

Este archivo NO asume un proveedor cloud específico: `handle_webhook_event`
es la función pura y testeable, y más abajo hay adaptadores delgados para
AWS Lambda y Azure Functions. Despliega el que corresponda a tu
infraestructura (o pégalo en cualquier otro runtime HTTP liviano).

Variables de entorno esperadas en el runtime del receiver (NO en el código):
  CLICKUP_WEBHOOK_SECRET   secret devuelto por ClickUp al crear el webhook
  DATABRICKS_HOST           ej. https://adb-xxxx.azuredatabricks.net
  DATABRICKS_TOKEN          token de un service principal con permiso para
                             correr el job (no un PAT personal)
  DATABRICKS_JOB_ID         job_id de "clickup_gobernanza_sync" (ver
                             databricks.yml / bundle summary tras el deploy)
"""

from __future__ import annotations

import hashlib
import hmac
import json
import os
from typing import Any

import requests

GATE_STATUS = "gobd gate"


def _valid_signature(raw_body: bytes, signature_header: str, secret: str) -> bool:
    if not signature_header:
        return False
    computed = hmac.new(secret.encode("utf-8"), raw_body, hashlib.sha256).hexdigest()
    return hmac.compare_digest(computed, signature_header)


def _extract_gate_transition(payload: dict) -> str | None:
    """Devuelve el task_id si algún history_item del payload representa una
    transición de status HACIA `gobd gate`; None si no aplica."""
    if payload.get("event") != "taskStatusUpdated":
        return None
    task_id = payload.get("task_id")
    for item in payload.get("history_items", []):
        after = (item.get("after") or {}).get("status")
        if isinstance(after, str) and after.strip().lower() == GATE_STATUS:
            return task_id
    return None


def trigger_databricks_job(task_id: str, databricks_host: str, databricks_token: str, job_id: int) -> dict:
    resp = requests.post(
        f"{databricks_host.rstrip('/')}/api/2.1/jobs/run-now",
        headers={"Authorization": f"Bearer {databricks_token}"},
        json={
            "job_id": job_id,
            "notebook_params": {
                "task_ids": task_id,
                "sync_trigger": "webhook",
            },
        },
        timeout=15,
    )
    resp.raise_for_status()
    return resp.json()


def handle_webhook_event(raw_body: bytes, signature_header: str, env: dict[str, str] | None = None) -> tuple[int, dict]:
    """Función pura: recibe el body crudo + header de firma, devuelve
    (status_code, response_body). No depende de ningún SDK cloud, así que se
    puede probar con datos de ejemplo sin desplegar nada."""
    env = env or os.environ

    secret = env.get("CLICKUP_WEBHOOK_SECRET", "")
    if not _valid_signature(raw_body, signature_header, secret):
        return 401, {"error": "firma inválida"}

    try:
        payload = json.loads(raw_body)
    except json.JSONDecodeError:
        return 400, {"error": "body no es JSON válido"}

    task_id = _extract_gate_transition(payload)
    if not task_id:
        # evento válido pero irrelevante (otro status, otro campo, etc.)
        return 200, {"status": "ignorado"}

    try:
        run = trigger_databricks_job(
            task_id=task_id,
            databricks_host=env["DATABRICKS_HOST"],
            databricks_token=env["DATABRICKS_TOKEN"],
            job_id=int(env["DATABRICKS_JOB_ID"]),
        )
    except Exception as exc:
        # Devolver 500 hace que ClickUp reintente el webhook más tarde
        # (varios reintentos con backoff); la reconciliación nocturna es la
        # red de seguridad final si incluso los reintentos fallan.
        return 500, {"error": f"no se pudo disparar el job de Databricks: {exc}"}

    return 200, {"status": "disparado", "task_id": task_id, "databricks_run": run.get("run_id")}


# ---------------------------------------------------------------------------
# Adaptador AWS Lambda (API Gateway HTTP API, payload format 2.0)
# ---------------------------------------------------------------------------
def lambda_handler(event: dict, context: Any) -> dict:
    raw_body = (event.get("body") or "").encode("utf-8")
    if event.get("isBase64Encoded"):
        import base64

        raw_body = base64.b64decode(raw_body)
    headers = {k.lower(): v for k, v in (event.get("headers") or {}).items()}
    signature = headers.get("x-signature", "")

    status, body = handle_webhook_event(raw_body, signature)
    return {"statusCode": status, "body": json.dumps(body)}


# ---------------------------------------------------------------------------
# Adaptador Azure Functions (HTTP trigger)
# ---------------------------------------------------------------------------
def azure_main(req):  # req: azure.functions.HttpRequest
    import azure.functions as func  # import local para no forzar la dependencia si se usa AWS

    raw_body = req.get_body()
    signature = req.headers.get("x-signature", "")

    status, body = handle_webhook_event(raw_body, signature)
    return func.HttpResponse(json.dumps(body), status_code=status, mimetype="application/json")
