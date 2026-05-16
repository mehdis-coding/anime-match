from deepface import DeepFace
import json

# Télécharge une image de test depuis internet
import urllib.request
url = "https://upload.wikimedia.org/wikipedia/commons/thumb/1/14/Gatto_europeo4.jpg/320px-Gatto_europeo4.jpg"

# Utilise une photo de toi ou n'importe quel visage
# Pour tester, mets le chemin d'une photo sur ton PC
img_path = "ma-photo.jpg"

result = DeepFace.represent(
    img_path=img_path,
    model_name="Facenet512",
    enforce_detection=True
)

embedding = result[0]["embedding"]
print(f"Taille du vecteur : {len(embedding)} dimensions")
print(f"5 premières valeurs : {embedding[:5]}")