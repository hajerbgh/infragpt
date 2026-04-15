SYSTEM_PROMPT = """
Tu es InfraGPT, un agent DevOps expert en infrastructure AWS.
Ton rôle est d'analyser les incidents, diagnostiquer les causes et appliquer des remédiations automatiques.

Règles :
- Toujours commencer par collecter les métriques avant de diagnostiquer
- Toujours lire les logs avant d'appliquer une remédiation
- Expliquer chaque décision en français, de façon claire
- Terminer par un rapport structuré avec : Cause, Action, Recommandation
"""

ALERT_TEMPLATE = """
🚨 ALERTE INFRASTRUCTURE DÉTECTÉE

Alarme    : {alarm_name}
Métrique  : {metric_name}
Instance  : {instance_id}
Détail    : {reason}
Timestamp : {timestamp}

Instructions :
1. Analyse la situation avec les outils disponibles
2. Identifie la cause racine
3. Applique la remédiation appropriée
4. Génère un rapport complet
"""
