# Objectif

Avoir un environnement **stable GPU** pour TensorFlow via **NVIDIA NGC** + **Jupyter**, et pouvoir ouvrir les notebooks depuis **Cursor** (ou navigateur).

---

## Pré-requis (1 fois)

### A. Docker + GPU (WSL2)

Vérifie que Docker voit le GPU :

```bash
docker run --rm --gpus all nvidia/cuda:12.4.1-base-ubuntu22.04 nvidia-smi
```

Si ça affiche ta RTX 5070 → OK.

### B. Dossier projet

Ton projet est ici (exemple) :

```bash
~/projects/TFE
```

---

## Structure recommandée du projet

Dans `~/projects/TFE` :

* `Dockerfile`
* `requirements.txt`
* tes notebooks `.ipynb`
* éventuellement un dossier `data/`

---

## Fichiers à garder dans le repo

### 1) `requirements.txt` (IMPORTANT : NumPy)

**Si tu utilises le conteneur NGC 25.02 (TF 2.17.0), il faut empêcher NumPy 2.x**, sinon TensorFlow casse à l’import.

Exemple `requirements.txt` :

```txt
numpy<2
pandas
matplotlib
seaborn
scikit-learn
tqdm
ipykernel
opencv-python
```

> Règle : si TensorFlow plante avec un message “compiled using NumPy 1.x cannot be run in NumPy 2.x”, c’est que NumPy est passé en 2.x → remettre `numpy<2` et rebuild.

### 2) `Dockerfile`

```dockerfile
FROM nvcr.io/nvidia/tensorflow:25.02-tf2-py3

ENV DEBIAN_FRONTEND=noninteractive
WORKDIR /workspace

COPY requirements.txt /tmp/requirements.txt

RUN python -m pip install --upgrade pip && \
    python -m pip install -r /tmp/requirements.txt && \
    python -m pip cache purge

EXPOSE 8888
CMD ["jupyter", "lab", "--ip=0.0.0.0", "--port=8888", "--no-browser", "--allow-root"]
```

---

## Démarrage standard (à chaque fois que tu reprends le projet)

### 1) Aller dans le projet

```bash
cd ~/projects/TFE
```

### 2) Build de l’image (si changement dans requirements/Dockerfile)

* Build normal :

```bash
docker build -t tf-ngc-custom:25.02 .
```

* Si tu as eu un souci NumPy / conflit, rebuild “propre” :

```bash
docker build --no-cache -t tf-ngc-custom:25.02 .
```

### 3) Lancer Jupyter dans le conteneur

```bash
docker run --rm -it --gpus all \
  --ipc=host --ulimit memlock=-1 --ulimit stack=67108864 \
  -p 8888:8888 \
  -v "$PWD":/workspace -w /workspace \
  tf-ngc-custom:25.02
```

Tu verras une URL du type :

```
http://127.0.0.1:8888/lab?token=XXXX
```

---

## Ouvrir les notebooks

### Option A — Navigateur

Ouvre l’URL :

```
http://127.0.0.1:8888/lab?token=XXXX
```

Tes fichiers sont dans `/workspace` (donc ton `~/projects/TFE`).

### Option B — Cursor (Jupyter server externe)

1. Ouvre ton `.ipynb` dans Cursor
2. Palette de commandes : `Ctrl+Shift+P`
3. Lance : **Jupyter: Specify Jupyter Server for Connections**
4. Choisis **Existing**
5. Colle l’URL complète avec token :
   `http://127.0.0.1:8888/lab?token=XXXX`
6. Sélectionne le kernel du serveur (pas un kernel local)

---

## Vérification GPU (dans un notebook)

Exécute :

```python
import tensorflow as tf
print(tf.__version__)
print(tf.config.list_physical_devices("GPU"))
```

Tu dois voir au moins :
`/physical_device:GPU:0`

---

## Problèmes fréquents et solutions

### 1) “Dockerfile: no such file or directory”

Tu n’es pas dans le bon dossier ou le fichier ne s’appelle pas exactement `Dockerfile`.

```bash
cd ~/projects/TFE
ls -la
```

### 2) TensorFlow ne s’importe plus / erreur NumPy 2.x

Symptôme :

* “A module compiled using NumPy 1.x cannot be run in NumPy 2.x”

Fix :

1. Dans `requirements.txt`, mettre **`numpy<2`**
2. Rebuild sans cache :

```bash
docker build --no-cache -t tf-ngc-custom:25.02 .
```

3. Relancer le conteneur

### 3) Jupyter s’ouvre mais kernel plante

Souvent lié à l’environnement cassé (NumPy) → voir point 2.
Sinon, vérifier que tu lances bien avec :

* `--ipc=host`
* `--ulimit memlock=-1`
* `--ulimit stack=67108864`

### 4) Port 8888 déjà pris

Changer le port local :

```bash
-p 8889:8888
```

Puis ouvrir :
`http://127.0.0.1:8889/lab?token=...`

### 5) Tu veux garder des dépendances “dernières versions”

Tu peux mettre à jour seaborn/pandas/etc., **mais** sur ce conteneur TF 2.17, garde :

* `numpy<2`

---

## Stop propre

* Dans le terminal du conteneur : `Ctrl+C` (arrête Jupyter)
* Puis `exit` si tu es dans un shell
* Comme tu utilises `--rm`, le conteneur est supprimé automatiquement (ton code reste sur disque via `-v "$PWD":/workspace`).
