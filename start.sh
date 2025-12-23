#!/bin/bash
# Script de démarrage simplifié pour le projet TFE

set -e

echo "🚀 Démarrage du projet TFE"
echo ""

# Vérifier que Docker est disponible
if ! command -v docker &> /dev/null; then
    echo "❌ Docker n'est pas installé. Veuillez l'installer d'abord."
    exit 1
fi

# Vérifier que Docker Compose est disponible
if ! command -v docker-compose &> /dev/null && ! docker compose version &> /dev/null; then
    echo "❌ Docker Compose n'est pas installé. Veuillez l'installer d'abord."
    exit 1
fi

# Vérifier que nvidia-docker est configuré
if ! docker run --rm --gpus all nvidia/cuda:12.4.1-base-ubuntu22.04 nvidia-smi &> /dev/null; then
    echo "⚠️  Attention: Docker ne semble pas avoir accès au GPU NVIDIA."
    echo "   Le conteneur démarrera mais sans accès GPU."
    read -p "Continuer quand même? (y/N) " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        exit 1
    fi
fi

# Construire l'image si nécessaire
echo "📦 Vérification de l'image Docker..."
if ! docker images | grep -q "tf-ngc-custom.*25.02"; then
    echo "🔨 Construction de l'image Docker (cela peut prendre quelques minutes)..."
    docker build -t tf-ngc-custom:25.02 .
fi

# Démarrer les services
echo ""
echo "🎯 Démarrage de Jupyter Lab..."
echo ""

# Utiliser docker-compose si disponible, sinon docker compose
if command -v docker-compose &> /dev/null; then
    docker-compose up jupyter
else
    docker compose up jupyter
fi


