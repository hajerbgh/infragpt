import json
import sys
import os

# Ajoute le dossier agent au path pour importer agent.py
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'agent'))

from agent import run_agent
from prompts import ALERT_TEMPLATE


def handler(event, context):
    """
    Point d'entrée Lambda — déclenché par SNS via CloudWatch Alarm.
    """
    try:
        # ── Extraire le message SNS ───────────────────────────
        sns_record = event["Records"][0]["Sns"]
        message = json.loads(sns_record["Message"])

        # ── Construire le prompt d'alerte ────────────────────
        alert_prompt = ALERT_TEMPLATE.format(
            alarm_name=message.get("AlarmName", "Inconnue"),
            metric_name=message.get("Trigger", {}).get("MetricName", "Inconnue"),
            instance_id=message.get("Trigger", {})
                               .get("Dimensions", [{}])[0]
                               .get("value", "Inconnue"),
            reason=message.get("NewStateReason", "Raison inconnue"),
            timestamp=sns_record.get("Timestamp", "Inconnue"),
        )

        print(f"[InfraGPT] Alerte reçue : {message.get('AlarmName')}")

        # ── Lancer l'agent IA ────────────────────────────────
        rapport = run_agent(alert_prompt)

        print(f"[InfraGPT] Rapport généré :\n{rapport}")

        return {
            "statusCode": 200,
            "body": json.dumps({
                "status": "success",
                "alarm": message.get("AlarmName"),
                "rapport": rapport,
            })
        }

    except Exception as e:
        print(f"[InfraGPT] Erreur critique : {str(e)}")
        return {
            "statusCode": 500,
            "body": json.dumps({"status": "error", "message": str(e)})
        }
