import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk, ImageFilter
from db.auth_db import get_account_by_email
from ui.user_dashboard import UserDashboard
from ui.admin_dashboard import AdminDashboard   # ✅ ADDED
from user_module.register import RegisterForm


class LoginForm:
    def __init__(self, window):
        self.window = window
        self.window.title("Login Page")
        self.window.state("zoomed")
        self.window.configure(bg="#040303")

        # ================= BACKGROUND IMAGE =================
        bg_img = Image.open("images/bag.png")
        bg_img = bg_img.filter(ImageFilter.GaussianBlur(radius=8))
        bg_img = bg_img.resize(
            (self.window.winfo_screenwidth(),
             self.window.winfo_screenheight())
        )
        self.bg_photo = ImageTk.PhotoImage(bg_img)

        tk.Label(self.window, image=self.bg_photo).place(
            x=0, y=0, relwidth=1, relheight=1
        )

        # ================= HEADER =================
        header = tk.Frame(self.window, bg="#000000", height=120)
        header.pack(side="top", fill="x")
        header.pack_propagate(False)

        tk.Label(
            header,
            text="Login",
            font=("Segoe UI", 18, "bold"),
            bg="#000000",
            fg="white"
        ).pack(side="left", padx=30)

        # ================= MAIN LOGIN CARD =================
        self.card = tk.Frame(
            self.window,
            bg="#050608",
            width=950,
            height=650
        )
        self.card.place(relx=0.5, rely=0.5, anchor="center")
        self.card.pack_propagate(False)

        # ================= LEFT IMAGE =================
        face_img = Image.open("images/inside.png").resize((460, 460))
        self.face_photo = ImageTk.PhotoImage(face_img)

        tk.Label(
            self.card,
            image=self.face_photo,
            bg="#000000"
        ).place(x=30, y=120)

        # ================= TEXT =================
        tk.Label(
            self.card,
            text="WELCOME",
            font=("Yu Gothic UI", 26, "bold"),
            bg="#000000",
            fg="white"
        ).place(x=80, y=40)

        # ================= SIGN ICON =================
        icon_img = Image.open("images/nsign.png").resize((120, 120))
        self.icon_photo = ImageTk.PhotoImage(icon_img)

        tk.Label(
            self.card,
            image=self.icon_photo,
            bg="#000000"
        ).place(x=650, y=100)

        tk.Label(
            self.card,
            text="Sign In",
            font=("Yu Gothic UI", 18, "bold"),
            bg="#000000",
            fg="white"
        ).place(x=665, y=230)

        # ================= EMAIL =================
        tk.Label(
            self.card,
            text="Email",
            font=("Yu Gothic UI", 13, "bold"),
            bg="#050608",
            fg="#c5c6c7"
        ).place(x=520, y=270)

        self.email_entry = tk.Entry(
            self.card,
            bg="#0b0c10",
            fg="white",
            font=("Yu Gothic UI", 12),
            relief=tk.FLAT,
            insertbackground="white"
        )
        self.email_entry.place(x=520, y=300, width=300, height=35)

        tk.Frame(self.card, bg="#66fcf1", width=300, height=2).place(x=520, y=338)

        # ================= PASSWORD =================
        tk.Label(
            self.card,
            text="Password",
            font=("Yu Gothic UI", 13, "bold"),
            bg="#050608",
            fg="#c5c6c7"
        ).place(x=520, y=360)

        self.show_password = False

        self.password_entry = tk.Entry(
            self.card,
            bg="#0b0c10",
            fg="white",
            font=("Yu Gothic UI", 12),
            relief=tk.FLAT,
            insertbackground="white",
            show="*"
        )
        self.password_entry.place(x=520, y=390, width=300, height=35)

        eye_open = Image.open("images/eyeopened.png").resize((25, 25))
        eye_closed = Image.open("images/closedeye.png").resize((25, 25))
        self.eye_open_img = ImageTk.PhotoImage(eye_open)
        self.eye_closed_img = ImageTk.PhotoImage(eye_closed)

        self.eye_btn = tk.Button(
            self.card,
            image=self.eye_closed_img,
            bg="#0b0c10",
            activebackground="#0b0c10",
            bd=0,
            cursor="hand2",
            command=self.toggle_password
        )
        self.eye_btn.place(x=785, y=396)

        tk.Frame(self.card, bg="#66fcf1", width=300, height=2).place(x=520, y=428)

        # ================= LOGIN BUTTON =================
        tk.Button(
            self.card,
            text="LOGIN",
            font=("Yu Gothic UI", 13, "bold"),
            bg="#66fcf1",
            fg="black",
            activebackground="#45a29e",
            cursor="hand2",
            bd=0,
            command=self.login
        ).place(x=580, y=455, width=180, height=42)

        # ================= REGISTER =================
        tk.Button(
            self.card,
            text="New User? Register",
            font=("Yu Gothic UI", 10),
            bg="#000000",
            fg="#66fcf1",
            bd=0,
            cursor="hand2",
            command=self.open_register
        ).place(x=605, y=505)

        # ================= FOOTER =================
        footer = tk.Frame(self.window, bg="#000000", height=60)
        footer.pack(side="bottom", fill="x")

        tk.Label(
            footer,
            text="© 2025 Face Desktop App • Developed by Albin Sunny",
            font=("Segoe UI", 9),
            bg="#000000",
            fg="#c5c6c7"
        ).pack(pady=17)

    def toggle_password(self):
        if self.show_password:
            self.password_entry.config(show="*")
            self.eye_btn.config(image=self.eye_closed_img)
        else:
            self.password_entry.config(show="")
            self.eye_btn.config(image=self.eye_open_img)

        self.show_password = not self.show_password    

    # ================= REGISTER =================
    def open_register(self):
        win = tk.Toplevel(self.window)
        RegisterForm(win)

    # ================= LOGIN LOGIC =================
    def login(self):
        email = self.email_entry.get().strip()
        password = self.password_entry.get().strip()

        if not email or not password:
            messagebox.showerror("Error", "Email and Password required")
            return

        user = get_account_by_email(email)

        if not user:
            messagebox.showerror("Error", "User not found")
            return

        if user["password"] != password:
            messagebox.showerror("Error", "Wrong password")
            return

        # CLEAR LOGIN UI
        for widget in self.window.winfo_children():
            widget.destroy()

        # ================= ROLE BASED DASHBOARD =================
        if user.get("role") == "admin":
            AdminDashboard(self.window, user["_id"], email)
        else:
            UserDashboard(self.window, user["_id"], email)
