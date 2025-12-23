# Test rapide des scripts

## Correction effectuée

✅ **Seuil de résolution réduit** : De 12 MP à 5 MP par défaut
✅ **Erreur JSON corrigée** : Conversion des types numpy en types Python natifs

## Test rapide

```bash
cd /home/xavier/projects/TFE

# Test avec vos images dans test_images/
python3 brique2/scripts/acquisition/validate_images.py test_images --output test_validation.json
```

## Personnaliser le seuil de résolution

Si vous voulez un seuil encore plus bas (par exemple 1 MP pour les tests) :

```bash
python3 brique2/scripts/acquisition/validate_images.py test_images --min-resolution 1 --output test_validation.json
```

## Vérification

Le script devrait maintenant :
- ✅ Fonctionner sans erreur de sérialisation JSON
- ✅ Accepter des images de résolution ≥ 5 MP (ou la valeur spécifiée)
- ✅ Générer un fichier JSON avec les résultats




