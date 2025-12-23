#!/bin/bash
# Script pour mettre à jour le build Docker avec les requirements

set -e

echo "🔨 Mise à jour du build Docker"
echo ""

# Vérifier que Docker est disponible
if ! command -v docker &> /dev/null; then
    echo "❌ Docker n'est pas installé. Veuillez l'installer d'abord."
    exit 1
fi

# Vérifier que requirements.txt existe
if [ ! -f "requirements.txt" ]; then
    echo "❌ Le fichier requirements.txt n'existe pas."
    echo "   Veuillez créer ce fichier avec les dépendances nécessaires."
    exit 1
fi

echo "📋 Vérification du fichier requirements.txt..."
echo "   Fichier trouvé: $(wc -l < requirements.txt) lignes"
echo ""

# Afficher les dépendances
echo "📦 Dépendances à installer:"
cat requirements.txt | sed 's/^/   - /'
echo ""

# Demander confirmation
read -p "Voulez-vous reconstruire l'image Docker avec ces dépendances? (y/N) " -n 1 -r
echo
if [[ ! $REPLY =~ ^[Yy]$ ]]; then
    echo "❌ Construction annulée."
    exit 0
fi

# Reconstruire l'image Docker
echo ""
echo "🔨 Construction de l'image Docker (cela peut prendre quelques minutes)..."
echo ""

# Forcer la reconstruction sans cache pour s'assurer que les requirements sont à jour
docker build --no-cache -t tf-ngc-custom:25.02 .

echo ""
echo "✅ Construction terminée avec succès!"
echo ""
echo "📝 L'image tf-ngc-custom:25.02 a été mise à jour avec les dépendances de requirements.txt"
echo ""
echo "💡 Vous pouvez maintenant utiliser:"
echo "   - ./start.sh pour démarrer Jupyter Lab"
echo "   - ./start-backend.sh pour démarrer le backend API"
echo ""




