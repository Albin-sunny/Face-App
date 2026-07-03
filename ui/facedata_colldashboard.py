import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import cv2
import time

from user_module.facedatacollection import extract_face

# ✅ NEW IMPORT (ONLY CHANGE)
from services.save_facesamble import save_face_sample_service


class FaceDataCollectionDashboard:
    def __init__(self, window, user_id, email):
        self.window = window
        self.user_id = user_id
        self.email = email

        self.window.title("LEVEL 5 - Face Data Collection")
        self.window.state("zoomed")
        self.window.configure(bg="#0b0f1a")

        # ================= STATE =================
        self.camera_on = False
        self.collecting = False
        self.count = 0
        self.sample_limit = 15
        self.cap = None
        self.after_id = None

        self.last_save_time = 0
        self.save_gap = 0.3

        # ================= CASCADE =================
        self.face_cascade = cv2.CascadeClassifier(
            cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
        )

        # ================= HEADER =================
        header = tk.Frame(self.window, bg="#020617", height=70)
        header.pack(side="top", fill="x")

        tk.Button(
            header, text="⬅ Back",
            font=("Segoe UI", 11, "bold"),
            bg="#2563eb", fg="white",
            bd=0, padx=18, pady=8,
            command=self.go_back
        ).pack(side="left", padx=20)

        tk.Label(
            header,
            text="LEVEL 5 — FACE DATA COLLECTION",
            font=("Segoe UI", 18, "bold"),
            fg="white", bg="#020617"
        ).pack(side="left", padx=30)

        # ================= MAIN =================
        main = tk.Frame(self.window, bg="#0b0f1a")
        main.pack(fill="both", expand=True)

        # ================= CONTROLS =================
        controls = tk.Frame(main, bg="#020617", width=320)
        controls.pack(side="left", fill="y")

        def ctrl_btn(text, color, cmd):
            tk.Button(
                controls,
                text=text,
                font=("Segoe UI", 12, "bold"),
                bg=color, fg="white",
                bd=0, pady=12,
                command=cmd
            ).pack(fill="x", padx=30, pady=8)

        ctrl_btn("▶ Start Camera", "#16a34a", self.start_camera)
        ctrl_btn("⏹ Stop Camera", "#dc2626", self.stop_camera)
        ctrl_btn("📸 Start Collection", "#2563eb", self.start_collection)

        self.counter_label = tk.Label(
            controls,
            text="Collected: 0 / 15",
            font=("Segoe UI", 15, "bold"),
            fg="white",
            bg="#020617"
        )
        self.counter_label.pack(pady=25)

        # ================= CAMERA VIEW =================
        viewer = tk.Frame(main, bg="#000000")
        viewer.pack(side="right", fill="both", expand=True, padx=20, pady=20)

        self.video_label = tk.Label(viewer, bg="black")
        self.video_label.pack(expand=True, fill="both")

        black_img = Image.new("RGB", (900, 600), (0, 0, 0))
        self.black_photo = ImageTk.PhotoImage(black_img)
        self.video_label.config(image=self.black_photo)

    # ================= CAMERA =================
    def start_camera(self):
        if self.camera_on:
            return
        self.cap = cv2.VideoCapture(0)
        self.camera_on = True
        self.camera_loop()

    def stop_camera(self):
        self.camera_on = False
        self.collecting = False

        if self.after_id:
            self.window.after_cancel(self.after_id)
            self.after_id = None

        if self.cap:
            self.cap.release()
            self.cap = None

        self.video_label.config(image=self.black_photo)

    # ================= COLLECTION =================
    def start_collection(self):
        if not self.camera_on:
            messagebox.showwarning("Camera OFF", "Start camera first")
            return

        self.collecting = True
        self.count = 0
        self.last_save_time = 0
        self.counter_label.config(text="Collected: 0 / 15")

    # ================= LOOP =================
    def camera_loop(self):
        if not self.camera_on or not self.cap:
            return

        ret, frame = self.cap.read()
        if not ret:
            return

        frame = cv2.flip(frame, 1)
        face_img = extract_face(frame, self.face_cascade)
        now = time.time()

        # ✅ ONLY CHANGE IS HERE (SAVE MOVED TO SERVICE)
        if (
            self.collecting
            and face_img is not None
            and self.count < self.sample_limit
            and (now - self.last_save_time) >= self.save_gap
        ):
            self.count += 1
            self.last_save_time = now

            save_face_sample_service(
                self.user_id,
                face_img,
                self.count
            )

            self.counter_label.config(
                text=f"Collected: {self.count} / {self.sample_limit}"
            )

        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        imgtk = ImageTk.PhotoImage(Image.fromarray(rgb))
        self.video_label.imgtk = imgtk
        self.video_label.config(image=imgtk)

        self.after_id = self.window.after(10, self.camera_loop)

    # ================= BACK =================
    def go_back(self):
        self.stop_camera()
        self.window.destroy()
        from ui.user_dashboard import UserDashboard
        root = tk.Tk()
        UserDashboard(root, self.user_id, self.email)
        root.mainloop()
