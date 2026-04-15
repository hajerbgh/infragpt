from datetime import datetime
from typing import Optional
import json
import os

LOG_FILE = "audit_log.json"


def log_action(
    alarm_name: str,
    instance_id: str,
    cause: str,
    action: str,
    status: str,
    rapport: Optional[str] = None,
):
    """Enregistre une action de remédiation dans le fichier de log."""
    entry = {
        "timestamp": datetime.utcnow().isoformat(),
        "alarm_name": alarm_name,
        "instance_id": instance_id,
        "cause": cause,
        "action": action,
        "status": status,
        "rapport": rapport,
    }

    # Charger les logs existants
    logs = []
    if os.path.exists(LOG_FILE):
        with open(LOG_FILE, "r") as f:
            try:
                logs = json.load(f)
            except json.JSONDecodeError:
                logs = []

    logs.append(entry)

    # Sauvegarder
    with open(LOG_FILE, "w") as f:
        json.dump(logs, f, indent=2, ensure_ascii=False)

    return entry


def get_all_logs() -> list:
    """Retourne tous les logs d'audit."""
    if not os.path.exists(LOG_FILE):
        return []
    with open(LOG_FILE, "r") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return []
