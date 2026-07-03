import tkinter as tk
from tkinter import filedialog, messagebox
import cv2
from PIL import Image, ImageTk
from services.save_img import save_processed_image_service


from user_module.image_processing import (
    to_gray,
    resize_image,
    draw_rectangle,
    put_text,
    gaussian_blur,
    median_blur,
    edge_detection
)


class ImageProcessingDashboard:
    def __init__(self, window, user_id, email):
        self.window = window
        self.user_id = user_id
        self.email = email

        self.window.title("Image Processing")
        self.window.state("zoomed")
        self.window.configure(bg="#0b0f1a")

        self.image_path = None              # ✅ SAME AS PREVIOUS
        self.preview_img = None
        self.current_image = None
        self.original_cv_image = None
        self.operations = []

        # ================= HEADER =================
        header = tk.Frame(self.window, bg="#020617", height=60)
        header.pack(side="top", fill="x")

        tk.Button(
            header, text="⬅ Back",
            bg="#2563eb", fg="white",
            font=("Segoe UI", 10, "bold"),
            bd=0, padx=15, pady=6,
            command=self.go_back
        ).pack(side="left", padx=15)

        tk.Label(
            header,
            text="Image Processing Dashboard",
            font=("Segoe UI", 16, "bold"),
            bg="#020617",
            fg="white"
        ).pack(side="left", padx=20)

        # ================= MAIN =================
        main = tk.Frame(self.window, bg="#0b0f1a")
        main.pack(fill="both", expand=True)

        # ================= SIDEBAR =================
        sidebar = tk.Frame(main, bg="#020617", width=260)
        sidebar.pack(side="left", fill="y")
        sidebar.pack_propagate(False)

        tk.Label(
            sidebar, text="TOOLS",
            font=("Segoe UI", 14, "bold"),
            bg="#020617", fg="#e5e7eb"
        ).pack(pady=(25, 15))

        btn_style = {
            "width": 22,
            "font": ("Segoe UI", 11),
            "bg": "#1f2937",
            "fg": "white",
            "bd": 0,
            "pady": 10
        }

        def add_btn(text, cmd):
            tk.Button(sidebar, text=text, command=cmd, **btn_style).pack(pady=6)

        add_btn("📂 Upload Image", self.upload_image)
        add_btn("🎨 Grayscale", self.gray_image)
        add_btn("📐 Resize", self.resize_image)
        add_btn("🟥 Draw Rectangle", self.rectangle_image)
        add_btn("🌫 Gaussian Blur", self.gaussian_blur)
        add_btn("🧂 Median Blur", self.median_blur)
        add_btn("📉 Edge Detection", self.edge_detection)

        tk.Label(
            sidebar, text="ADD TEXT",
            bg="#020617", fg="#9ca3af",
            font=("Segoe UI", 10, "bold")
        ).pack(pady=(20, 5))

        self.text_entry = tk.Entry(sidebar, font=("Segoe UI", 11), width=20)
        self.text_entry.pack(pady=6)

        add_btn("✍ Put Text", self.text_image)

        tk.Button(
            sidebar, text="🔄 Reset Image",
            bg="#dc2626", fg="white",
            font=("Segoe UI", 11, "bold"),
            bd=0, pady=10,
            command=self.reset_image
        ).pack(pady=(25, 6))

        tk.Button(
            sidebar, text="💾 Save Image",
            bg="#16a34a", fg="white",
            font=("Segoe UI", 11, "bold"),
            bd=0, pady=10,
            command=self.save_image
        ).pack(pady=6)

        # ================= IMAGE VIEW =================
        viewer = tk.Frame(main, bg="#000000")
        viewer.pack(side="right", fill="both", expand=True)

        self.image_label = tk.Label(
            viewer,
            text="Upload an image to begin",
            font=("Segoe UI", 16),
            fg="#9ca3af",
            bg="#000000"
        )
        self.image_label.pack(expand=True)

    # ================= UTIL =================
    def display_cv_image(self, cv_img):
        if len(cv_img.shape) == 2:
            img = Image.fromarray(cv_img)
        else:
            img = Image.fromarray(cv2.cvtColor(cv_img, cv2.COLOR_BGR2RGB))

        img.thumbnail((900, 700))
        self.preview_img = ImageTk.PhotoImage(img)
        self.image_label.config(image=self.preview_img, text="")

    def check_image(self):
        if self.current_image is None:
            messagebox.showwarning("No Image", "Upload image first")
            return False
        return True

    # ================= ACTIONS =================
    def upload_image(self):
        path = filedialog.askopenfilename(
            filetypes=[("Images", "*.jpg *.png *.jpeg")]
        )
        if path:
            self.image_path = path                     # ✅ SAME AS PREVIOUS
            self.original_cv_image = cv2.imread(path)
            self.current_image = self.original_cv_image.copy()
            self.operations = ["original"]
            self.display_cv_image(self.current_image)

    def gray_image(self):
        if not self.check_image(): return
        self.current_image = to_gray(self.current_image)
        self.operations.append("grayscale")
        self.display_cv_image(self.current_image)

    def resize_image(self):
        if not self.check_image(): return
        self.current_image = resize_image(self.current_image)
        self.operations.append("resize")
        self.display_cv_image(self.current_image)

    def rectangle_image(self):
        if not self.check_image(): return
        self.current_image = draw_rectangle(self.current_image)
        self.operations.append("rectangle")
        self.display_cv_image(self.current_image)

    def text_image(self):
        if not self.check_image(): return
        text = self.text_entry.get().strip()
        if not text:
            messagebox.showwarning("Empty", "Enter text")
            return
        self.current_image = put_text(self.current_image, text)
        self.operations.append("text")
        self.display_cv_image(self.current_image)

    def gaussian_blur(self):
        if not self.check_image(): return
        self.current_image = gaussian_blur(self.current_image)
        self.operations.append("gaussian_blur")
        self.display_cv_image(self.current_image)

    def median_blur(self):
        if not self.check_image(): return
        self.current_image = median_blur(self.current_image)
        self.operations.append("median_blur")
        self.display_cv_image(self.current_image)

    def edge_detection(self):
        if not self.check_image(): return
        self.current_image = edge_detection(self.current_image)
        self.operations.append("edge_detection")
        self.display_cv_image(self.current_image)

    def reset_image(self):
        if self.original_cv_image is None: return
        self.current_image = self.original_cv_image.copy()
        self.operations = ["original"]
        self.display_cv_image(self.current_image)

    # ================= SAVE (INDUSTRY STANDARD) =================
    def save_image(self):
        if self.current_image is None:
            messagebox.showwarning("No Image", "Nothing to save")
            return

        try:
            save_processed_image_service(
            user_id=self.user_id,
            image=self.current_image,
            operations=self.operations
            )

            messagebox.showinfo("Saved", "Image saved successfully")

        except Exception as e:
            messagebox.showerror("Error", str(e))


    def go_back(self):
        self.window.destroy()
        from ui.user_dashboard import UserDashboard
        root = tk.Tk()
        UserDashboard(root, self.user_id, self.email)
        root.mainloop()
