import os
import pickle
import numpy as np
from deepface import DeepFace

class FaceEncoder:
    def __init__(self):
        self.known_encodings = []
        self.known_names = []

    def encode_face(self,image_path):
        try:
            result = DeepFace.represent(
            img_path=image_path,
            model_name="Facenet",
            enforce_detection=False,
            detector_backend="opencv")
            if result and len(result) > 0:
                return result[0]["embedding"]
            return None
        except Exception as e:
            print(f"Encoding error :{e}")
            return None



    def save_encoding(self,name,encoding):
        self.known_names.append(name)
        self.known_encodings.append(encoding)


    def save_to_disk(self,filepath="data/encodings.pkl"):
        data = {
            "names": self.known_names,
            "encodings":self.known_encodings
        }
        os.makedirs(os.path.dirname(filepath),exist_ok=True)
        with open(filepath,"wb") as f:
            pickle.dump(data,f)


    def load_from_disk(self,filepath="data/encodings.pkl"):
        if not os.path.exists(filepath):
            return
        with open(filepath, "rb") as f:
            data = pickle.load(f)
            self.known_names = data["names"]
            self.known_encodings = data["encodings"]

