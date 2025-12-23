from flask import Flask, request, jsonify
from flask_cors import CORS
import tensorflow as tf
import numpy as np
from pathlib import Path
import base64
import io
from PIL import Image

app = Flask(__name__)
CORS(app)  # Permet les requêtes depuis le frontend

# Configuration
# Le modèle est monté dans /workspace/models depuis le conteneur
MODEL_PATH = Path("models/unet_roof_best.keras")
IMG_SIZE = (256, 256)
THR = 0.45

# Charger le modèle une seule fois au démarrage
print("Chargement du modèle...")
model = tf.keras.models.load_model(str(MODEL_PATH), compile=False)
print("Modèle chargé avec succès!")


def preprocess_image(image_bytes):
    """Préprocesse une image pour le modèle"""
    img = tf.image.decode_image(image_bytes, channels=3, expand_animations=False)
    img = tf.image.convert_image_dtype(img, tf.float32)  # [0..1]
    img_resized = tf.image.resize(img, IMG_SIZE, method="bilinear")
    return img_resized  # (256,256,3)


def predict_mask(img_resized, thr=THR):
    """Prédit le masque de toit"""
    x = tf.expand_dims(img_resized, axis=0)  # (1,256,256,3)
    y_prob = model.predict(x, verbose=0)[0, ..., 0]  # (256,256)
    y_bin = (y_prob > thr).astype(np.uint8)
    roof_px = int(y_bin.sum())
    return y_prob, y_bin, roof_px


@app.route('/api/health', methods=['GET'])
def health():
    """Endpoint de santé"""
    return jsonify({"status": "ok", "message": "API fonctionnelle"})


@app.route('/api/predict', methods=['POST'])
def predict():
    """Endpoint pour prédire le masque de toit"""
    try:
        # Vérifier qu'une image a été envoyée
        if 'image' not in request.files:
            return jsonify({"error": "Aucune image fournie"}), 400
        
        file = request.files['image']
        
        if file.filename == '':
            return jsonify({"error": "Aucun fichier sélectionné"}), 400
        
        # Lire l'image
        image_bytes = file.read()
        
        # Préprocesser l'image
        img_resized = preprocess_image(image_bytes)
        
        # Prédire le masque
        y_prob, y_bin, roof_px = predict_mask(img_resized)
        
        # Convertir les résultats en format JSON-friendly
        # Convertir l'image originale en base64 pour l'affichage
        img_np = img_resized.numpy()
        img_pil = Image.fromarray((img_np * 255).astype(np.uint8))
        img_buffer = io.BytesIO()
        img_pil.save(img_buffer, format='PNG')
        img_base64 = base64.b64encode(img_buffer.getvalue()).decode('utf-8')
        
        # Convertir le masque de probabilité en base64
        prob_pil = Image.fromarray((y_prob * 255).astype(np.uint8), mode='L')
        prob_buffer = io.BytesIO()
        prob_pil.save(prob_buffer, format='PNG')
        prob_base64 = base64.b64encode(prob_buffer.getvalue()).decode('utf-8')
        
        # Convertir le masque binaire en base64
        bin_pil = Image.fromarray((y_bin * 255).astype(np.uint8), mode='L')
        bin_buffer = io.BytesIO()
        bin_pil.save(bin_buffer, format='PNG')
        bin_base64 = base64.b64encode(bin_buffer.getvalue()).decode('utf-8')
        
        return jsonify({
            "success": True,
            "roof_pixels": roof_px,
            "threshold": THR,
            "image": img_base64,
            "probability_mask": prob_base64,
            "binary_mask": bin_base64
        })
        
    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
