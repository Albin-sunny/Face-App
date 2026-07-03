import tkinter as tk
from PIL import Image, ImageTk
import cv2

from user_module.facereg import (
    detect_faces,
    detect_eyes,
    detect_smiles
)

# ✅ NEW IMPORT (ONLY CHANGE)
from services.save_facedectetion import save_face_detection_service


class FaceRecognitionDashboard:
    def __init__(self, window, user_id, email):
        self.window = window
        self.user_id = user_id
        self.email = email

        self.window.title("LEVEL 4 - Face Detection Panel")
        self.window.state("zoomed")
        self.window.configure(bg="#0b0b0b")

        # ================= FLAGS =================
        self.camera_on = False
        self.detect_face = False
        self.detect_eye = False
        self.detect_smile = False
        self.current_frame = None

        # ================= HEADER =================
        header = tk.Frame(self.window, bg="#121212", height=60)
        header.pack(side="top", fill="x")

        tk.Button(
            header, text="← Back",
            font=("Segoe UI", 11, "bold"),
            bg="#1f6feb", fg="white",
            bd=0, padx=18, pady=6,
            command=self.go_back
        ).pack(side="left", padx=20)

        tk.Label(
            header, text="LEVEL 4 — FACE DETECTION",
            font=("Segoe UI", 18, "bold"),
            fg="white", bg="#121212"
        ).pack(side="left", padx=30)

        # ================= MAIN =================
        main = tk.Frame(self.window, bg="#0b0b0b")
        main.pack(fill="both", expand=True)

        # ================= CONTROLS =================
        controls = tk.Frame(main, bg="#111111", width=280)
        controls.pack(side="left", fill="y")

        def ctrl_btn(text, bg, cmd):
            tk.Button(
                controls, text=text,
                font=("Segoe UI", 12),
                bg=bg, fg="white",
                bd=0, height=2,
                command=cmd
            ).pack(fill="x", padx=20, pady=6)

        ctrl_btn("▶ Camera ON", "#2ea043", self.start_camera)
        ctrl_btn("⏹ Camera OFF", "#da3633", self.stop_camera)
        ctrl_btn("🙂 Face Detection", "#21262d", self.toggle_face)
        ctrl_btn("👁 Eye Detection", "#21262d", self.toggle_eye)
        ctrl_btn("😄 Smile Detection", "#21262d", self.toggle_smile)
        ctrl_btn("💾 Save Frame", "#f1c40f", self.save_frame)

        # ================= VIEWER =================
        viewer = tk.Frame(main, bg="#000000")
        viewer.pack(side="right", fill="both", expand=True, padx=20, pady=20)

        self.video_label = tk.Label(viewer, bg="black")
        self.video_label.pack(expand=True, fill="both")

        black_img = Image.new("RGB", (900, 600), (0, 0, 0))
        self.black_photo = ImageTk.PhotoImage(black_img)
        self.video_label.config(image=self.black_photo)

        # ================= CASCADES =================
        self.face_cascade = cv2.CascadeClassifier(
            cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
        )
        self.eye_cascade = cv2.CascadeClassifier(
            cv2.data.haarcascades + "haarcascade_eye.xml"
        )
        self.smile_cascade = cv2.CascadeClassifier(
            cv2.data.haarcascades + "haarcascade_smile.xml"
        )

    # ================= CAMERA =================
    def start_camera(self):
        if self.camera_on:
            return
        self.camera_on = True
        self.cap = cv2.VideoCapture(0)
        self.camera_loop()

    def stop_camera(self):
        self.camera_on = False
        if hasattr(self, "cap"):
            self.cap.release()
        self.current_frame = None
        self.video_label.config(image=self.black_photo)

    def toggle_face(self):
        self.detect_face = not self.detect_face

    def toggle_eye(self):
        self.detect_eye = not self.detect_eye

    def toggle_smile(self):
        self.detect_smile = not self.detect_smile

    # ================= SAVE =================
    def save_frame(self):
        if self.current_frame is None:
            return

        detections = []
        if self.detect_face: detections.append("face")
        if self.detect_eye: detections.append("eye")
        if self.detect_smile: detections.append("smile")

        # ✅ ONLY CHANGE (SAVE MOVED)
        save_face_detection_service(
            self.user_id,
            self.current_frame,
            detections
        )

    # ================= LOOP =================
    def camera_loop(self):
        if not self.camera_on or not hasattr(self, "cap"):
            return

        ret, frame = self.cap.read()
        if not ret:
            return

        frame = cv2.flip(frame, 1)
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        faces = []
        if self.detect_face or self.detect_eye or self.detect_smile:
            faces = detect_faces(frame, gray, self.face_cascade, self.detect_face)

        for (x, y, w, h) in faces:
            roi_gray = gray[y:y+h, x:x+w]
            roi_color = frame[y:y+h, x:x+w]

            if self.detect_eye:
                detect_eyes(frame, roi_gray, roi_color, self.eye_cascade)
            if self.detect_smile:
                detect_smiles(frame, roi_gray, roi_color, self.smile_cascade)

        self.current_frame = frame.copy()

        img = ImageTk.PhotoImage(
            Image.fromarray(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
        )
        self.video_label.imgtk = img
        self.video_label.config(image=img)

        self.window.after(10, self.camera_loop)

    def go_back(self):
        self.window.destroy()
        from ui.user_dashboard import UserDashboard
        root = tk.Tk()
        UserDashboard(root, self.user_id, self.email)
        root.mainloop()
