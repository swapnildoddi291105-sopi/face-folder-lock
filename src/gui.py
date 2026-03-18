import sys
import os

sys.path.insert(0,os.path.abspath(os.path.join(os.path.dirname(__file__),'..')))

import customtkinter as ctk
from tkinter import messagebox,filedialog,simpledialog
from src.auth_engine import AuthEngine
from src.folder_manager import FolderManager
from src.enroll import enroll_face

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class FaceLockApp:
    def __init__(self,root):
        self.root = root
        self.root.title("Face Folder Lock")
        self.root.geometry("500x500")
        self.root.resizable(False,False)

        self.folder_manager = None
        self.auth_engine = AuthEngine()

        self._build_ui()

    def _build_ui(self):
        #title label
        ctk.CTkLabel(self.root,text="🔒 Face Folder Lock",font=ctk.CTkFont(size=22, weight="bold")).pack(pady=20)

        #folder path label
        self.folder_label = ctk.CTkLabel(self.root,
                                        text="No folder selected.",
                                        font=ctk.CTkFont(size=11), text_color="gray")
        self.folder_label.pack()

        #status label
        self.status_label = ctk.CTkLabel(self.root,
                                        text="Status :--",
                                        font=ctk.CTkFont(size=13, weight="bold"))
        self.status_label.pack(pady=8)

        # 4 buttons
        ctk.CTkButton(self.root,text="📁 Select Folder",command=self.select_folder,width=280, height=40).pack(pady=5)

        ctk.CTkButton(self.root,text="🔓 Authenticate & unlock",command=self.authenticate_and_unlock,width=280, height=40).pack(pady=5)

        ctk.CTkButton(self.root,text="🔒 Lock folder",fg_color="red",command=self.lock_folder,width=280, height=40).pack(pady=5)

        ctk.CTkButton(self.root,text="👤 Enroll Face",command=self.enroll_face,width=280, height=40).pack(pady=5)

        self.last_action = ctk.CTkLabel(self.root,
                    text="Last action: --",
                    font=ctk.CTkFont(size=10), text_color="gray")
        self.last_action.pack(pady=15)

    def select_folder(self):
        path = filedialog.askdirectory()
        if path:
            self.folder_manager = FolderManager(path)
            self.folder_label.configure(text=f"📁 {path}")
            self._update_status()

    def _update_status(self):
        if self.folder_manager:
            if self.folder_manager.is_locked():
                self.status_label.configure(
                    text="Status: 🔒 LOCKED", text_color="red")
            else:
                self.status_label.configure(
                    text="Status: 🔓 UNLOCKED", text_color="green")
                

    def lock_folder(self):
        if not self.folder_manager:
            messagebox.showwarning("Warning", "Select a folder first!")
            return
        self.folder_manager.lock()
        self._update_status()
        self.last_action.configure(text="Last action: Folder locked 🔒")

    def authenticate_and_unlock(self):
        if not self.folder_manager:
            messagebox.showwarning("Warning", "Select a folder first!")
            return
        success, name = self.auth_engine.authenticate()
        if success:
            self.folder_manager.unlock()
            self.last_action.configure(text="Last action: Access granted ")
            messagebox.showinfo("Access Granted", f"Welcome {name}!")
        else:
            self.last_action.configure(text="Last action: Access denied")
            messagebox.showerror("Access Denied", "Face not recognized!")
        self._update_status()

    
    def enroll_face(self):
        name = simpledialog.askstring("Enroll", "Enter your name:")
        if name:
            enroll_face(name)
            messagebox.showinfo("Success", f"✅ Face enrolled for {name}!")
            self.last_action.configure(text=f"Last action: Enrolled {name}")

if __name__ == "__main__":
    root = ctk.CTk()
    app = FaceLockApp(root)
    root.mainloop()