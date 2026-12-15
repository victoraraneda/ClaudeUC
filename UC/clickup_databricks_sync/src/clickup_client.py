"""
clickup_client.py
==================
Cliente mínimo para la API v2 de ClickUp, con solo lo que necesita el job de
sincronización:

  - obtener una tarea por ID directamente (ruta rápida para el webhook)
  - listar/filtrar tareas de una lista por status y fecha de actualización
    (ruta de reconciliación por lote)

Deliberadamente NO se usa búsqueda por texto/nombre de ClickUp para encontrar
la tarea de un producto: siempre se llega a la tarea por su ID. El ID llega
o bien desde el payload del webhook, o bien desde un listado por list_id
(que también entrega IDs directamente, sin heurísticas de matching de
nombres). Ver README.md, sección "Por qué IDs y no nombres".

Autenticación: el token se lee desde un secret scope de Databricks
(dbutils.secrets), nunca hardcodeado. Fuera de un notebook de Databricks
(ej. corriendo los tests localmente) se puede pasar el token directo al
constructor.
"""

from __future__ import annotations

import time
from dataclasses import dataclass
from typing import Iterable, Optional

import requests

API_BASE = "https://api.clickup.com/api/v2"


class ClickUpAPIError(RuntimeError):
    pass


@dataclass
class ClickUpTask:
    id: str
    name: str
    status: str
    date_updated_ms: int
    markdown_description: str
    url: str
    parent: Optional[str]
    list_id: str

    @property
    def date_updated_iso(self) -> str:
        # ClickUp entrega epoch ms en string
        from datetime import datetime, timezone

        return datetime.fromtimestamp(int(self.date_updated_ms) / 1000, tz=timezone.utc).isoformat()


class ClickUpClient:
    def __init__(self, api_token: str, max_retries: int = 3, backoff_seconds: float = 2.0):
        self._token = api_token
        self._session = requests.Session()
        self._session.headers.update({"Authorization": api_token, "Content-Type": "application/json"})
        self._max_retries = max_retries
        self._backoff_seconds = backoff_seconds

    def _get(self, path: str, params: dict | None = None) -> dict:
        url = f"{API_BASE}{path}"
        last_exc: Exception | None = None
        for attempt in range(1, self._max_retries + 1):
            resp = self._session.get(url, params=params, timeout=30)
            if resp.status_code == 429:
                # rate limit: respeta el header si viene, si no backoff exponencial
                wait = float(resp.headers.get("Retry-After", self._backoff_seconds * attempt))
                time.sleep(wait)
                continue
            if resp.status_code >= 500:
                last_exc = ClickUpAPIError(f"{resp.status_code} en {url}: {resp.text[:300]}")
                time.sleep(self._backoff_seconds * attempt)
                continue
            if resp.status_code >= 400:
                raise ClickUpAPIError(f"{resp.status_code} en {url}: {resp.text[:500]}")
            return resp.json()
        raise ClickUpAPIError(f"Agotados los reintentos contra {url}") from last_exc

    def get_task(self, task_id: str) -> ClickUpTask:
        """Obtiene una tarea por ID, con su descripción en markdown."""
        data = self._get(f"/task/{task_id}", params={"include_markdown_description": "true"})
        return ClickUpTask(
            id=data["id"],
            name=data.get("name", ""),
            status=(data.get("status") or {}).get("status", ""),
            date_updated_ms=int(data.get("date_updated") or 0),
            markdown_description=data.get("markdown_description") or data.get("description") or "",
            url=data.get("url", ""),
            parent=data.get("parent"),
            list_id=(data.get("list") or {}).get("id", ""),
        )

    def list_tasks_by_status(
        self,
        list_id: str,
        statuses: Iterable[str],
        updated_after_ms: Optional[int] = None,
        include_closed: bool = True,
        page_size: int = 100,
    ) -> list[ClickUpTask]:
        """Lista tareas de una lista filtradas por status (para la
        reconciliación nocturna). No incluye subtareas: subtasks=false para
        no traer las tareas de pipeline (Intake, Build, QA DEV, etc.), solo
        las tareas "producto" de nivel superior."""
        results: list[ClickUpTask] = []
        page = 0
        while True:
            params = {
                "page": page,
                "include_closed": str(include_closed).lower(),
                "subtasks": "false",
                "statuses[]": list(statuses),
            }
            if updated_after_ms is not None:
                params["date_updated_gt"] = updated_after_ms
            data = self._get(f"/list/{list_id}/task", params=params)
            tasks = data.get("tasks", [])
            if not tasks:
                break
            for t in tasks:
                results.append(
                    ClickUpTask(
                        id=t["id"],
                        name=t.get("name", ""),
                        status=(t.get("status") or {}).get("status", ""),
                        date_updated_ms=int(t.get("date_updated") or 0),
                        markdown_description=t.get("markdown_description") or t.get("description") or "",
                        url=t.get("url", ""),
                        parent=t.get("parent"),
                        list_id=list_id,
                    )
                )
            if len(tasks) < page_size or data.get("last_page"):
                break
            page += 1
        return results

    def get_task_full_description(self, task_id: str) -> str:
        """Algunos endpoints de listado no incluyen el texto completo si es
        muy largo; para las tareas 'producto' siempre conviene ir por
        get_task para asegurar el markdown_description completo."""
        return self.get_task(task_id).markdown_description


def get_token_from_databricks_secret(scope: str = "clickup", key: str = "api_token") -> str:
    """Helper para notebooks de Databricks. Requiere estar corriendo dentro
    de un notebook (usa el dbutils inyectado en el entorno global)."""
    try:
        dbutils  # type: ignore[name-defined]  # noqa: F821
    except NameError as exc:
        raise RuntimeError(
            "get_token_from_databricks_secret() solo funciona dentro de un notebook de Databricks. "
            "Fuera de Databricks, pasa el token directamente a ClickUpClient(...)."
        ) from exc
    return dbutils.secrets.get(scope=scope, key=key)  # type: ignore[name-defined]  # noqa: F821
