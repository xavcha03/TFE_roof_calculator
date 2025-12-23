#!/bin/bash
# Script de démarrage pour le backend API

set -e

echo "🚀 Démarrage du backend API"
echo ""

# Vérifier que Docker est disponible
if ! command -v docker &> /dev/null; then
    echo "❌ Docker n'est pas installé."
    exit 1
fi

# Vérifier que l'image existe
if ! docker images | grep -q "tf-ngc-custom.*25.02"; then
    echo "📦 Construction de l'image Docker..."
    docker build -t tf-ngc-custom:25.02 .
fi

# Vérifier que le modèle existe
if [ ! -f "models/unet_roof_best.keras" ]; then
    echo "⚠️  Attention: Le modèle models/unet_roof_best.keras n'existe pas."
    echo "   Le backend ne pourra pas démarrer sans modèle."
    read -p "Continuer quand même? (y/N) " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        exit 1
    fi
fi

echo "🎯 Démarrage du backend API sur http://localhost:5000"
echo ""

# Utiliser docker-compose si disponible
if command -v docker-compose &> /dev/null; then
    docker-compose up backend
else
    docker compose up backend
fi


