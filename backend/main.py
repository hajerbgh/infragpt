from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional
from audit_logger import log_action, get_all_logs
import uvicorn

app = FastAPI(
    title="InfraGPT API",
    description="API d'audit pour les actions de remédiation IA",
    version="1.0.0",
)


class ActionLog(BaseModel):
    alarm_name: str
    instance_id: str
    cause: str
    action: str
    status: str
    rapport: Optional[str] = None


@app.get("/")
def root():
    return {"message": "InfraGPT API is running 🚀"}


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.post("/log")
def create_log(action: ActionLog):
    """Enregistre une action de remédiation."""
    entry = log_action(
        alarm_name=action.alarm_name,
        instance_id=action.instance_id,
        cause=action.cause,
        action=action.action,
        status=action.status,
        rapport=action.rapport,
    )
    return {"message": "Action loggée", "entry": entry}


@app.get("/logs")
def list_logs():
    """Retourne tous les logs d'audit."""
    return {"logs": get_all_logs()}


@app.get("/logs/latest")
def latest_log():
    """Retourne le dernier log d'audit."""
    logs = get_all_logs()
    if not logs:
        raise HTTPException(status_code=404, detail="Aucun log trouvé")
    return logs[-1]


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
