# 🚀 InfraGPT — Self-Healing Cloud Infrastructure with AI Ops

> Une infrastructure cloud qui se répare elle-même grâce à un agent IA.  
> Stack : LocalStack · Terraform · LangChain · Groq LLaMA 3.3 · FastAPI · Prometheus · Grafana

---

## 🏗️ Architecture

```
EC2 App (LocalStack)
    └─► CloudWatch Alarm (CPU > 80%)
            └─► SNS Topic
                    └─► Lambda Trigger
                              └─► LangChain Agent (Groq LLaMA 3.3)
                                        ├─► get_cpu_metrics()
                                        ├─► get_recent_logs()
                                        ├─► get_instance_status()
                                        └─► apply_remediation() → Terraform
                                                    └─► FastAPI Audit Log → Grafana
```

---

## ⚡ Démarrage rapide

```bash
# 1. Cloner
git clone https://github.com/TON_USERNAME/infragpt.git
cd infragpt

# 2. Configurer
cp .env.example .env
# → Ajoute ta clé Groq dans .env (gratuit sur groq.com)

# 3. Lancer tout
./start.sh
```

**Accès :**
| Service | URL | Credentials |
|---|---|---|
| Grafana | http://localhost:3000 | admin / admin |
| Prometheus | http://localhost:9090 | — |
| FastAPI | http://localhost:8000/docs | — |
| LocalStack | http://localhost:4566 | — |

---

## 🛠️ Stack technique

| Couche | Technologie |
|---|---|
| Cloud local | **LocalStack** (émulateur AWS) |
| IaC | **Terraform** |
| CI/CD | **GitHub Actions** |
| Observabilité | **Prometheus + Grafana** |
| AI Agent | **LangChain + Groq** (LLaMA 3.3 70B) |
| Backend | **FastAPI** |
| Containers | **Docker Compose** |

---

## 📁 Structure

```
infragpt/
├── infrastructure/        # Terraform (LocalStack)
│   ├── main.tf
│   ├── variables.tf
│   ├── outputs.tf
│   └── playbooks/
│       ├── scale_up.tf
│       └── restart_service.tf
├── agent/                 # LangChain AI Agent
│   ├── agent.py
│   ├── tools.py
│   └── prompts.py
├── backend/               # FastAPI audit logger
│   ├── main.py
│   └── audit_logger.py
├── monitoring/            # Prometheus + Grafana
│   └── prometheus.yml
├── lambda/                # Lambda handler
│   └── lambda_handler.py
├── .github/workflows/     # CI/CD GitHub Actions
├── docker-compose.yml
├── Dockerfile
├── start.sh               # Script de démarrage
└── requirements.txt
```

---

## 🤖 Comment ça fonctionne

1. **Détection** — CloudWatch surveille le CPU de l'EC2
2. **Alerte** — Si CPU > 80%, SNS notifie Lambda
3. **Analyse IA** — L'agent LangChain analyse métriques + logs
4. **Remédiation** — Terraform applique le bon playbook automatiquement
5. **Audit** — FastAPI log chaque action → visible sur Grafana

---

## Auteur

**Hajer** — Étudiante en Ingénierie Informatique (ICE4)  
Passionnée par DevOps, Cloud & AI 🚀
