import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk, ImageFilter, ImageEnhance
import os

from db.db_utils import save_user, get_user_by_email


class RegisterForm:
    def __init__(self, window):
        self.window = window
        self.window.state("zoomed")
        self.window.title("User Registration")
        self.window.configure(bg="#0a0e27")

        # ================= SCREEN SIZE =================
        screen_w = self.window.winfo_screenwidth()
        screen_h = self.window.winfo_screenheight()

        # ================= ABSOLUTE IMAGE PATH =================
        BASE_DIR = os.path.dirname(os.path.abspath(__file__))
        IMAGE_PATH = os.path.join(BASE_DIR, "..", "images", "userreg.png")

        # ================= BACKGROUND IMAGE WITH ENHANCED BLUR =================
        try:
            bg_img = Image.open(IMAGE_PATH)
            bg_img = bg_img.resize((screen_w, screen_h), Image.LANCZOS)
            bg_img = bg_img.filter(ImageFilter.GaussianBlur(radius=8))
            enhancer = ImageEnhance.Brightness(bg_img)
            bg_img = enhancer.enhance(0.4)
            self.bg_photo = ImageTk.PhotoImage(bg_img)

            bg_label = tk.Label(self.window, image=self.bg_photo)
            bg_label.place(x=0, y=0, relwidth=1, relheight=1)
        except Exception as e:
            print("Background image failed:", e)

        # ================= HEADER WITH GRADIENT EFFECT =================
        header = tk.Frame(self.window, bg="#0f1629", height=80)
        header.pack(side="top", fill="x")
        header.pack_propagate(False)
        
        back_btn = tk.Button(
            header,
            text="←",
            font=("Segoe UI", 20),
            bg="#1a2332",
            fg="#00d4ff",
            relief="flat",
            padx=15,
            pady=5,
            cursor="hand2",
            activebackground="#243447",
            activeforeground="#00d4ff",
            command=self.go_back
        )
        back_btn.pack(side="left", padx=30, pady=20)
        
        tk.Label(
            header,
            text="FaceAuth System",
            font=("Segoe UI", 22, "bold"),
            bg="#0f1629",
            fg="#ffffff"
        ).pack(side="left", padx=20, pady=20)
        
        dot_frame = tk.Frame(header, bg="#0f1629")
        dot_frame.pack(side="right", padx=40)
        for color in ["#00d4ff", "#0088ff", "#6366f1"]:
            tk.Label(dot_frame, bg=color, width=1, height=0).pack(side="left", padx=2)

        # ================= GLASSMORPHIC CENTER CARD =================
        card_container = tk.Frame(
            self.window,
            bg="#1a2740",
            width=520,
            height=580
        )
        card_container.place(relx=0.5, rely=0.52, anchor="center")
        card_container.pack_propagate(False)
        
        # Inner card for glassmorphism effect
        card = tk.Frame(
            card_container,
            bg="#0f1a2e",
            width=516,
            height=576
        )
        card.place(relx=0.5, rely=0.5, anchor="center")
        card.pack_propagate(False)

        # ================= CARD CONTENT =================
        header_accent = tk.Frame(card, bg="#00d4ff", height=4, width=80)
        header_accent.pack(pady=(50, 0))
        
        tk.Label(
            card,
            text="Create Account",
            font=("Segoe UI", 32, "bold"),
            bg="#0f1a2e",
            fg="#ffffff"
        ).pack(pady=(20, 5))

        tk.Label(
            card,
            text="Join the face recognition system",
            font=("Segoe UI", 12),
            bg="#0f1a2e",
            fg="#8b93a7"
        ).pack(pady=(0, 40))

        # Email Field
        email_container = tk.Frame(card, bg="#0f1a2e")
        email_container.pack(pady=(0, 25))
        
        tk.Label(
            email_container,
            text="EMAIL ADDRESS",
            font=("Segoe UI", 9, "bold"),
            bg="#0f1a2e",
            fg="#6b7a96"
        ).pack(anchor="w", padx=2, pady=(0, 8))
        
        email_frame = tk.Frame(email_container, bg="#1a2741", highlightbackground="#2a3b5a", highlightthickness=1)
        email_frame.pack()
        
        self.email = tk.Entry(
            email_frame,
            font=("Segoe UI", 13),
            width=35,
            relief="flat",
            bg="#1a2741",
            fg="#ffffff",
            insertbackground="#00d4ff"
        )
        self.email.pack(pady=15, padx=20, ipady=5)

        # Password Field
        password_container = tk.Frame(card, bg="#0f1a2e")
        password_container.pack(pady=(0, 40))
        
        tk.Label(
            password_container,
            text="PASSWORD",
            font=("Segoe UI", 9, "bold"),
            bg="#0f1a2e",
            fg="#6b7a96"
        ).pack(anchor="w", padx=2, pady=(0, 8))
        
        password_frame = tk.Frame(password_container, bg="#1a2741", highlightbackground="#2a3b5a", highlightthickness=1)
        password_frame.pack()
        
        self.password = tk.Entry(
            password_frame,
            font=("Segoe UI", 13),
            width=35,
            relief="flat",
            bg="#1a2741",
            fg="#ffffff",
            insertbackground="#00d4ff",
            show="●"
        )
        self.password.pack(pady=15, padx=20, ipady=5)

        register_btn_container = tk.Frame(card, bg="#0f1a2e")
        register_btn_container.pack(fill="x", padx=60)
        
        register_btn = tk.Button(
            register_btn_container,
            text="Create Account",
            font=("Segoe UI", 14, "bold"),
            bg="#0066ff",
            fg="white",
            relief="flat",
            cursor="hand2",
            activebackground="#0052cc",
            activeforeground="white",
            padx=20,
            pady=15,
            command=self.register
        )
        register_btn.pack(fill="x")

        tk.Label(
            card,
            text="Already have an account? Sign in",
            font=("Segoe UI", 10),
            bg="#0f1a2e",
            fg="#6b7a96",
            cursor="hand2"
        ).pack(pady=(25, 0))

        # ================= FOOTER WITH GRADIENT =================
        footer = tk.Frame(self.window, bg="#0a0e1f", height=50)
        footer.pack(side="bottom", fill="x")

        tk.Label(
            footer,
            text="© 2025 FaceAuth Desktop App • Developed by Albin Sunny",
            font=("Segoe UI", 9),
            bg="#0a0e1f",
            fg="#5a6a85"
        ).pack(pady=15)

    # ================= REGISTER LOGIC (UNCHANGED) =================
    def register(self):
        email = self.email.get().strip()
        password = self.password.get().strip()

        if not email or not password:
            messagebox.showerror("Error", "All fields required")
            return

        if get_user_by_email(email):
            messagebox.showerror("Error", "User already exists")
            return

        save_user(email, password)
        messagebox.showinfo("Success", "Registered successfully")

        self.window.destroy()

    def go_back(self):
        self.window.destroy()
        from ui.login import LoginForm

        login_window = tk.Toplevel()
        LoginForm(login_window)