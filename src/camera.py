import cv2

class CameraCapture:


    def __init__(self,camera_index=0):
        self.camera_index = camera_index   # already done for you
        self.cap = None #store idx,set self.cap=none

    def start(self):
        self.cap = cv2.VideoCapture(self.camera_index)  # already done
        if not self.cap.isOpened():
            raise RuntimeError("Could not open camera. Check if webcam is connected.")

    def get_frame(self):
        success, frame = self.cap.read()   # already done
        if not success:
            raise RuntimeError("Failed to read frame from camera.")        # ← WRITE THIS: a helpful error message
        return frame
    
    def stop(self):
        if self.cap is not None:           # already done
            self.cap.release()             # ← WRITE THIS: one line
            cv2.destroyAllWindows()