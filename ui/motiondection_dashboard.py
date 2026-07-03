import tkinter as tk
from PIL import Image, ImageTk
import cv2

from user_module.motion_dectetiom import MotionDetector

# ✅ NEW IMPORT (ONLY CHANGE)
from services.save_motiondect import save_motion_event_service


class MotionDetectionApp:
    def __init__(self, window, user_id, email):
        self.window = window
        self.user_id = user_id
        self.email = email

        self.detector = MotionDetector()
        self.preview_img = None

        self.window.title("Motion Detection")
        self.window.state("zoomed")
        self.window.configure(bg="#0b0f1a")

        self.build_ui()
        self.window.protocol("WM_DELETE_WINDOW", self.close)

    # ================= UI =================
    def build_ui(self):
        header = tk.Frame(self.window, bg="#020617", height=60)
        header.pack(side="top", fill="x")

        tk.Button(
            header, text="⬅ Back",
            font=("Segoe UI", 10, "bold"),
            bg="#2563eb", fg="white",
            bd=0, padx=15, pady=6,
            command=self.go_back
        ).pack(side="left", padx=15)

        tk.Label(
            header,
            text="Motion Detection Dashboard",
            font=("Segoe UI", 16, "bold"),
            bg="#020617",
            fg="white"
        ).pack(side="left", padx=20)

        main = tk.Frame(self.window, bg="#0b0f1a")
        main.pack(fill="both", expand=True)

        sidebar = tk.Frame(main, bg="#020617", width=260)
        sidebar.pack(side="left", fill="y")
        sidebar.pack_propagate(False)

        tk.Button(
            sidebar, text="▶ Start Detection",
            bg="#16a34a", fg="white",
            font=("Segoe UI", 11, "bold"),
            bd=0, pady=10,
            command=self.start_detection
        ).pack(pady=10)

        tk.Button(
            sidebar, text="⏹ Stop Detection",
            bg="#dc2626", fg="white",
            font=("Segoe UI", 11, "bold"),
            bd=0, pady=10,
            command=self.stop_detection
        ).pack(pady=10)

        tk.Button(
            sidebar, text="💾 Save Motion Frame",
            bg="#2563eb", fg="white",
            font=("Segoe UI", 11, "bold"),
            bd=0, pady=10,
            command=self.save_motion_frame
        ).pack(pady=10)

        viewer = tk.Frame(main, bg="#000000")
        viewer.pack(side="right", fill="both", expand=True)

        self.label = tk.Label(
            viewer,
            text="Click Start Detection",
            font=("Segoe UI", 16),
            fg="#9ca3af",
            bg="#000000"
        )
        self.label.pack(expand=True)

    # ================= CONTROL =================
    def start_detection(self):
        if self.detector.start():
            self.update_frame()

    def stop_detection(self):
        self.detector.stop()
        self.label.config(
            image="",
            text="Motion Detection Stopped",
            fg="#9ca3af"
        )

    def update_frame(self):
        frame = self.detector.process_frame()

        if frame is not None:
            img = Image.fromarray(frame)
            img.thumbnail((900, 700))
            self.preview_img = ImageTk.PhotoImage(img)

            self.label.config(image=self.preview_img, text="")
            self.label.image = self.preview_img

        if self.detector.running:
            self.window.after(10, self.update_frame)

    # ================= SAVE =================
    def save_motion_frame(self):
        frame = self.detector.last_motion_frame
        if frame is None:
            return

        # ✅ SAVE MOVED TO SERVICE
        save_motion_event_service(
            user_id=self.user_id,
            frame=frame
        )

    # ================= NAV =================
    def go_back(self):
        self.stop_detection()
        self.window.destroy()
        from ui.user_dashboard import UserDashboard
        root = tk.Tk()
        UserDashboard(root, self.user_id, self.email)
        root.mainloop()

    def close(self):
        self.stop_detection()
        self.window.destroy()
