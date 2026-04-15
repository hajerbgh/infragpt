#!/bin/bash
echo "🚀 Démarrage InfraGPT..."

# 1. Copier .env
if [ ! -f .env ]; then
  cp .env.example .env
  echo "⚠️  Remplis GROQ_API_KEY dans le fichier .env"
  exit 1
fi

# 2. Lancer tous les services
docker-compose up -d

# 3. Attendre LocalStack
echo "⏳ Attente LocalStack..."
sleep 10

# 4. Initialiser Terraform
cd infrastructure
terraform init -backend=false
terraform apply -auto-approve
cd ..

echo ""
echo "✅ InfraGPT est prêt !"
echo "   Grafana   → http://localhost:3000  (admin/admin)"
echo "   Prometheus→ http://localhost:9090"
echo "   API       → http://localhost:8000"
echo "   LocalStack→ http://localhost:4566"
