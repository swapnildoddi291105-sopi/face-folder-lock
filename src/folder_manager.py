import os
import shutil
import subprocess

class FolderManager:
    def __init__(self, folder_path):
        self.folder_path = folder_path
        self.locked_name = folder_path + "_locked"

    def lock(self):
        if os.path.exists(self.folder_path):
            if os.path.exists(self.locked_name):
                shutil.rmtree(self.locked_name)
            os.rename(self.folder_path, self.locked_name)

            # Only deny permissions — NO hiding
            subprocess.run(
                f'icacls "{self.locked_name}" /deny Everyone:(OI)(CI)F',
                shell=True
            )
            print("🔒 Folder locked and hidden")
        else:
            print("⚠️ Folder already locked")

    def unlock(self):
        if os.path.exists(self.locked_name):
            # Restore permissions first
            subprocess.run(
                f'icacls "{self.locked_name}" /grant Everyone:(OI)(CI)F',
                shell=True
            )
            # Remove the /deny entry specifically
            subprocess.run(
                f'icacls "{self.locked_name}" /remove:d Everyone',
                shell=True
            )
            if os.path.exists(self.folder_path):
                shutil.rmtree(self.folder_path)
            os.rename(self.locked_name, self.folder_path)
            print("🔓 Folder unlocked")
        else:
            print("⚠️ Folder already unlocked")

    def is_locked(self):
        return os.path.exists(self.locked_name)