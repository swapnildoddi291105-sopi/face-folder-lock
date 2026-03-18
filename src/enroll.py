import sys
import cv2
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))


from src.camera import CameraCapture
from src.face_encoder import FaceEncoder

def enroll_face(name):
    print("Step 1: Creating instances")
    cam = CameraCapture()
    encoder = FaceEncoder()
    print("Step 2: Loading from disk")
    encoder.load_from_disk()
    cam.start()
    print("Step 4: Camera started, entering loop")

    while True:
        frame = cam.get_frame()

        cv2.putText(frame,"Press S to Save ,Q to Quit",
                    (10,30), cv2.FONT_HERSHEY_SIMPLEX,
                    0.8, (0,255,0), 2)
        
        cv2.imshow("Enroll Face :",frame)
        key = cv2.waitKey(1) & 0xFF

        if key == ord('s'):
            filepath = f"data/known_faces/{name}.jpg"
            os.makedirs("data/known_faces", exist_ok=True)
            cv2.imwrite(filepath, frame)
            encoding = encoder.encode_face(filepath)
            if encoding is not None:
                encoder.save_encoding(name,encoding)
                encoder.save_to_disk()
                print(f"✅Face enrolled for {name} !!")
                break
            else:
                print("❌ face not detacted,Try Again!!!")

        if key == ord('q'):
            break

    cam.stop()

if __name__ == "__main__":
    name=input("Enter name : ")
    enroll_face(name)