import numpy as np
from deepface import DeepFace
from src.face_encoder import FaceEncoder
from src.camera import CameraCapture
import cv2

class AuthEngine:
    def __init__(self,threshold=0.6):
        self.threshold = threshold
        self.encoder = FaceEncoder()
        self.encoder.load_from_disk()

    def cosine_distance(self,a,b):
        a = np.array(a)
        b = np.array(b)
        return 1 - np.dot(a,b) / (np.linalg.norm(a) * np.linalg.norm(b))

    def compare_faces(self,unknown_encoding):
        for i,known_enc in enumerate(self.encoder.known_encodings):
            distance = self.cosine_distance(unknown_encoding,known_enc)
            if distance < self.threshold:
                return self.encoder.known_names[i]
        return None
        


    def authenticate(self):
        cam = CameraCapture()
        cam.start()
        captured_frame = None
        print("👁 Look at camera... Press S to capture")
        while True:
            frame = cam.get_frame()
        
        # Show live feed so user can see themselves
            cv2.putText(frame, "Look at camera - Press S to authenticate",
                    (10, 30), cv2.FONT_HERSHEY_SIMPLEX,
                    0.6, (0, 255, 0), 2)
            cv2.imshow("Authentication", frame)
        
            key = cv2.waitKey(1) & 0xFF
            if key == ord('s'):
                captured_frame = frame
                break
            if key == ord('q'):
                cam.stop()
                return False, None

        cam.stop()
    
        if captured_frame is None:
            return False, None
        
        cv2.imwrite("data/temp.jpg", captured_frame)
        encoding = self.encoder.encode_face("data/temp.jpg")
    
        if encoding is None:
            return False, None
        
        name = self.compare_faces(encoding)
        if name:
            return True, name
        else:
            return False, None



        
