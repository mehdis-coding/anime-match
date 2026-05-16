# Face Recognition

Projet de reconnaissance faciale avec DeepFace (embeddings) et Qdrant (base vectorielle).

## Prérequis

- Python 3.10+
- Un compte [Qdrant Cloud](https://cloud.qdrant.io) avec une collection créée

## Installation

```bash
# 1. Cloner le repo
git clone <url-du-repo>
cd face-recognition

# 2. Créer et activer un environnement virtuel
python -m venv venv

# Windows
venv\Scripts\activate

# Mac / Linux
source venv/bin/activate

# 3. Installer les dépendances
pip install -r requirements.txt
```

## Configuration

Avant de lancer les scripts, renseigne tes credentials Qdrant dans `test_qdrant.py` :

```python
qdrant_client = QdrantClient(
    url="<ton-url-qdrant>",
    api_key="<ta-clé-api>",
)
```

> **Conseil :** utilise un fichier `.env` et `python-dotenv` pour ne pas exposer tes clés.

## Lancer les scripts

```bash
# Tester la génération d'embeddings avec DeepFace
python test_deepface.py

# Tester la connexion à Qdrant
python test_qdrant.py
```

## Structure du projet

```
face-recognition/
├── test_deepface.py   # Génère un embedding facial avec DeepFace (Facenet512)
├── test_qdrant.py     # Teste la connexion à la base vectorielle Qdrant
├── ma-photo.jpg       # Image de test
└── requirements.txt   # Dépendances Python
```
