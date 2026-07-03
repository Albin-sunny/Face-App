import tkinter as tk
from PIL import Image, ImageTk, ImageFilter, ImageEnhance
from ui.camera_dahboard import open_user_camera
from ui.image_dashboard import ImageProcessingDashboard
from ui.face_recognition_dashboard import FaceRecognitionDashboard
from ui.facedata_colldashboard import FaceDataCollectionDashboard
from ui.motiondection_dashboard import MotionDetectionApp    




class UserDashboard:
    def __init__(self, window, user_id, email):
        self.window = window
        self.user_id = user_id
        self.email = email

        # ================= WINDOW =================
        self.window.state("zoomed")
        self.window.title("Face Recognition System")
        self.window.configure(bg="#0a0e1a")

        # ================= ANIMATED BACKGROUND IMAGE =================
        try:
            bg_img = Image.open("images/rrrrr.png")
            bg_img = bg_img.filter(ImageFilter.GaussianBlur(radius=12))
            enhancer = ImageEnhance.Brightness(bg_img)
            bg_img = enhancer.enhance(0.4)
            bg_img = bg_img.resize(
                (self.window.winfo_screenwidth(), self.window.winfo_screenheight()),
                Image.LANCZOS
            )
            self.bg_photo = ImageTk.PhotoImage(bg_img)

            bg_label = tk.Label(self.window, image=self.bg_photo)
            bg_label.place(x=0, y=0, relwidth=1, relheight=1)
        except Exception as e:
            print("Background load error:", e)

        # ================= GLASSMORPHISM OVERLAY =================
        overlay = tk.Frame(self.window, bg="#0a0e1a")
        overlay.place(x=0, y=0, relwidth=1, relheight=1)

        # ================= HEADER =================
        header = tk.Frame(overlay, bg="#0d1421", height=85)
        header.pack(side="top", fill="x")
        header.pack_propagate(False)

        title_frame = tk.Frame(header, bg="#0d1421")
        title_frame.pack(side="left", padx=50, pady=20)

        tk.Label(title_frame, text="⚡", font=("Segoe UI", 28), bg="#0d1421", fg="#00d9ff").pack(side="left", padx=(0, 12))
        tk.Label(title_frame, text="Face Recognition System", font=("Segoe UI", 20, "bold"), bg="#0d1421", fg="#ffffff").pack(side="left")

        user_frame = tk.Frame(header, bg="#0d1421")
        user_frame.pack(side="right", padx=50)

        tk.Label(user_frame, text="●", font=("Segoe UI", 12), bg="#0d1421", fg="#00ff88").pack(side="left", padx=(0, 8))
        tk.Label(user_frame, text=self.email, font=("Segoe UI", 11), bg="#0d1421", fg="#a0b3cc").pack(side="left")

        # ================= MAIN CONTENT CARD =================
        center = tk.Frame(overlay, bg="#101828", width=1200, height=860) # Increased height
        center.place(relx=0.5, rely=0.53, anchor="center")
        center.pack_propagate(False)
        center.configure(highlightbackground="#1e3a5f", highlightthickness=1)

        # ================= WELCOME SECTION =================
        tk.Label(center, text="Welcome Back", font=("Segoe UI", 42, "bold"), bg="#101828", fg="#ffffff").pack(pady=(65, 8))
        tk.Label(center, text="Access your AI-powered face recognition tools", font=("Segoe UI", 14), bg="#101828", fg="#7a8fa8").pack(pady=(0, 40))

        # ================= ACTION CARDS GRID =================
        cards_container = tk.Frame(center, bg="#101828")
        cards_container.pack(pady=(0, 60))  # Extra bottom padding for logout space

        card_configs = [
            {"icon": "📷", "title": "Open Camera", "desc": "Real-time camera access", "accent": "#00d9ff", "command": self.open_camera_dashboard},
            {"icon": "🎨", "title": "Image Processing", "desc": "Advanced image tools", "accent": "#7c3aed", "command": self.open_image_processing},
            {"icon": "🤖", "title": "Face Recognition", "desc": "AI-powered detection", "accent": "#10b981", "command": self.open_face_recognition},
            {"icon": "📊", "title": "Data Collection", "desc": "Manage training data", "accent": "#f59e0b", "command": self.open_face_data_collection},
            {"icon": "🎥", "title": "Motion Detection", "desc": "Live motion detection", "accent": "#ef4444", "command": self.open_motion_detection},]


        # 2x2 Grid
        for idx, config in enumerate(card_configs):
            card_frame = tk.Frame(cards_container, bg="#101828")
            card_frame.grid(row=idx // 2, column=idx % 2, padx=30, pady=15)
            self._create_action_card(card_frame, config)

        # ================= LOGOUT SECTION =================
        logout_btn = tk.Button(
            center,
            text="← Sign Out",
            font=("Segoe UI", 14, "bold"),
            bg="#1a2332",
            fg="#ff6b6b",
            activebackground="#ff4757",
            activeforeground="#ffffff",
            relief="flat",
            padx=60,
            pady=16,
            cursor="hand2",
            borderwidth=0,
            command=self.logout
        )
        logout_btn.pack(pady=(20, 40))  # More visible padding

        logout_btn.bind("<Enter>", lambda e: logout_btn.config(bg="#2d3748"))
        logout_btn.bind("<Leave>", lambda e: logout_btn.config(bg="#1a2332"))

        # ================= FOOTER =================
        footer = tk.Frame(overlay, bg="#0d1421", height=55)
        footer.pack(side="bottom", fill="x")
        footer.pack_propagate(False)

        tk.Label(footer, text="© 2025 Face Recognition System • Developed by Albin Sunny", font=("Segoe UI", 9), bg="#0d1421", fg="#4a5f7a").pack(pady=18)

    def _create_action_card(self, parent, config):
        card = tk.Frame(parent, bg="#1a2942", width=520, height=110)
        card.pack_propagate(False)
        card.grid(row=0, column=0)  # Only one child in this sub-frame
        card.configure(highlightbackground="#2d4563", highlightthickness=1)

        btn = tk.Button(card, bg="#1a2942", activebackground="#243854", relief="flat", cursor="hand2", borderwidth=0, command=config["command"])
        btn.place(x=0, y=0, relwidth=1, relheight=1)

        tk.Label(card, text=config["icon"], font=("Segoe UI", 32), bg="#1a2942", fg=config["accent"]).place(x=40, y=30)
        tk.Label(card, text=config["title"], font=("Segoe UI", 18, "bold"), bg="#1a2942", fg="#ffffff", anchor="w").place(x=110, y=25)
        tk.Label(card, text=config["desc"], font=("Segoe UI", 12), bg="#1a2942", fg="#7a8fa8", anchor="w").place(x=110, y=60)
        tk.Label(card, text="→", font=("Segoe UI", 28), bg="#1a2942", fg=config["accent"]).place(x=460, y=35)

        def on_enter(e):
            card.config(bg="#243854", highlightbackground=config["accent"])
            btn.config(bg="#243854")

        def on_leave(e):
            card.config(bg="#1a2942", highlightbackground="#2d4563")
            btn.config(bg="#1a2942")

        card.bind("<Enter>", on_enter)
        card.bind("<Leave>", on_leave)
        btn.bind("<Enter>", on_enter)
        btn.bind("<Leave>", on_leave)

    # ================= ACTIONS =================
    def open_camera_dashboard(self):
        self.window.withdraw()
        open_user_camera(self.window, self.user_id)

    def open_image_processing(self):
        self.window.withdraw()
        new_window = tk.Toplevel(self.window)
        ImageProcessingDashboard(new_window, self.user_id, self.email)
        new_window.mainloop()

    def open_face_recognition(self):
        self.window.destroy()
        new_window = tk.Tk()
        FaceRecognitionDashboard(new_window, self.user_id, self.email)
        new_window.mainloop()

    def open_face_data_collection(self):
        self.window.destroy()
        new_window = tk.Tk()
        FaceDataCollectionDashboard(new_window, self.user_id, self.email)
        new_window.mainloop()
    def open_motion_detection(self):
        self.window.destroy()
        new_window = tk.Tk()
        MotionDetectionApp(new_window, self.user_id, self.email)
        new_window.mainloop()

  

    def logout(self):
        self.window.destroy()
        from ui.login import LoginForm
        login_window = tk.Tk()
        LoginForm(login_window)
        login_window.mainloop()