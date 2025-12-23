#!/bin/bash
# Script d'arrêt pour les conteneurs TFE

echo "🛑 Arrêt des conteneurs TFE"
echo ""

# Vérifier que Docker est disponible
if ! command -v docker &> /dev/null; then
    echo "❌ Docker n'est pas installé."
    exit 1
fi

# Arrêter les conteneurs via docker-compose si disponible
if command -v docker-compose &> /dev/null; then
    echo "📦 Arrêt des services via docker-compose..."
    docker-compose down 2>/dev/null || true
elif docker compose version &> /dev/null 2>&1; then
    echo "📦 Arrêt des services via docker compose..."
    docker compose down 2>/dev/null || true
fi

# Arrêter les conteneurs individuellement si nécessaire
echo "🛑 Arrêt des conteneurs TFE..."
for container in tfe-jupyter tfe-backend; do
    if docker ps -a --format '{{.Names}}' | grep -q "^${container}$"; then
        echo "  - Arrêt de ${container}..."
        docker stop "${container}" 2>/dev/null || true
        docker rm "${container}" 2>/dev/null || true
    fi
done

# Vérifier qu'il ne reste plus de conteneurs TFE
echo ""
if docker ps --format '{{.Names}}' | grep -qE "tfe-|tf-ngc"; then
    echo "⚠️  Certains conteneurs TFE sont encore en cours d'exécution:"
    docker ps --format 'table {{.Names}}\t{{.Status}}' | grep -E "tfe-|tf-ngc" || true
else
    echo "✅ Tous les conteneurs TFE ont été arrêtés."
fi

echo ""
echo "✨ Terminé!"




