# 🔒 Face Folder Lock

A biometric security application that protects folders using facial recognition.
Instead of passwords, it uses your face to grant or deny access.

Features
- 👤 Face enrollment via webcam
- 🔍 Real-time face recognition using FaceNet (DeepFace)
- 🔒 Folder locking with Windows permission denial
- 🖥️ Modern dark-mode GUI (CustomTkinter)
- 📁 Protect any folder on your PC

Tech Stack
- Python 3.12
- DeepFace + FaceNet
- OpenCV
- CustomTkinter
- Windows icacls (permission management)

Setup

1.Clone the repo
git clone https://github.com/YOUR_USERNAME/face-folder-lock.git
cd face-folder-lock

2.Create virtual environment
py -3.12 -m venv .venv
.venv\Scripts\activate

3.Install dependencies
pip install -r requirements.txt

4.Enroll your face
python src/enroll.py

5.Run the app
python src/gui.py

Project Structure

face-folder-lock/
├── src/
│   ├── camera.py          # Webcam capture
│   ├── face_encoder.py    # Face encoding
│   ├── auth_engine.py     # Authentication
│   ├── folder_manager.py  # Lock/unlock logic
│   ├── enroll.py          # Face enrollment
│   └── gui.py             # Desktop GUI
├── data/
│   └── known_faces/       # Enrolled face images
├── requirements.txt
└── README.md

How It Works
1. Enroll your face using the webcam
2. Select any folder to protect
3. Lock it — folder becomes inaccessible
4. Unlock — only your face grants access