import os

import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '.')))

from src.auth_engine import AuthEngine
from src.folder_manager import FolderManager

PROTECTED_FOLDER = r"C:\Users\swapn\Downloads\Telegram Desktop\Aptitude"

def main():
    os.makedirs(PROTECTED_FOLDER,exist_ok=True)

    folder = FolderManager(PROTECTED_FOLDER)
    engine = AuthEngine()

    print("🔒Face Folder Lock")
    print("-" * 30)
    print("👁️Look ar camera...")
    success, name=engine.authenticate()
    if success:
        print(f" Welcome {name}! Unlocking Folder...")
        folder.unlock() if folder.is_locked() else print("📂 folder is already unlocked")
        print(f"📁 access granted to : {PROTECTED_FOLDER}")

        input("\n Press enter when done to lock folder again..")
        folder.lock()
        print("🔒 Folder Locked.GoodBye !!")

    else:
        print("❌ access deined.Face not recognize")
        if not folder.is_locked():
            folder.lock()
            print("🔒Folder has been locked")


if __name__ == "__main__":
    main()

