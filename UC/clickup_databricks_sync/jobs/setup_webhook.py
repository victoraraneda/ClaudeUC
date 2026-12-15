"""
setup_webhook.py
=================
Script de UNA SOLA EJECUCIÓN para registrar el webhook en ClickUp que
dispara la sincronización en tiempo casi real. No corre en Databricks ni en
ningún job recurrente: se ejecuta manualmente una vez por lista (o una vez a
nivel de espacio si prefieres cubrir ambas listas de "Productos base" con un
solo webhook).

Uso:
    export CLICKUP_API_TOKEN=pk_xxx
    python3 setup_webhook.py --team-id <ID> --list-id 901414418086 \
        --endpoint https://<tu-receiver>/clickup-webhook

Guarda el `secret` que devuelve ClickUp: hay que copiarlo en:
  - la variable de entorno CLICKUP_WEBHOOK_SECRET del receiver desplegado
    (webhook_receiver.py)
  - opcionalmente en el mismo secret scope de Databricks (scope 'clickup',
    key 'webhook_secret') si quieres auditarlo/rotarlo desde un solo lugar.

El team_id se obtiene de https://api.clickup.com/api/v2/team (primer
resultado, campo "id") si no lo tienes a mano.
"""

from __future__ import annotations

import argparse
import os
import sys

import requests

API_BASE = "https://api.clickup.com/api/v2"


def get_team_id(token: str) -> str:
    resp = requests.get(f"{API_BASE}/team", headers={"Authorization": token}, timeout=15)
    resp.raise_for_status()
    teams = resp.json().get("teams", [])
    if not teams:
        raise SystemExit("El token no tiene acceso a ningún workspace/team de ClickUp.")
    return teams[0]["id"]


def create_webhook(token: str, team_id: str, endpoint: str, list_id: str | None, space_id: str | None) -> dict:
    payload: dict = {
        "endpoint": endpoint,
        "events": ["taskStatusUpdated"],
    }
    if list_id:
        payload["list_id"] = list_id
    if space_id:
        payload["space_id"] = space_id

    resp = requests.post(
        f"{API_BASE}/team/{team_id}/webhook",
        headers={"Authorization": token, "Content-Type": "application/json"},
        json=payload,
        timeout=15,
    )
    if resp.status_code >= 400:
        raise SystemExit(f"Error creando webhook ({resp.status_code}): {resp.text}")
    return resp.json()


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--team-id", help="Team/workspace ID de ClickUp. Si se omite, se detecta automáticamente.")
    parser.add_argument("--list-id", help="List ID a observar (ej. 901414418086 para 'Productos base' en Gobierno de Datos v1).")
    parser.add_argument("--space-id", help="Alternativa a --list-id: observar todo un Space.")
    parser.add_argument("--endpoint", required=True, help="URL pública del webhook receiver desplegado.")
    args = parser.parse_args()

    if not args.list_id and not args.space_id:
        sys.exit("Debes indicar --list-id o --space-id.")

    token = os.environ.get("CLICKUP_API_TOKEN")
    if not token:
        sys.exit("Falta la variable de entorno CLICKUP_API_TOKEN.")

    team_id = args.team_id or get_team_id(token)
    result = create_webhook(token, team_id, args.endpoint, args.list_id, args.space_id)

    webhook = result.get("webhook", result)
    print("Webhook creado correctamente:")
    print(f"  id:     {webhook.get('id')}")
    print(f"  secret: {webhook.get('secret')}")
    print()
    print("Guarda el 'secret' de inmediato -- ClickUp no lo vuelve a mostrar después de esta llamada.")
    print("Cópialo en la variable CLICKUP_WEBHOOK_SECRET del receiver desplegado.")


if __name__ == "__main__":
    main()
