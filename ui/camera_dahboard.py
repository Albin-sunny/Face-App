import tkinter as tk
from PIL import Image, ImageTk
import cv2
import os

from user_module.camera import UserCameraLogic
from services.save_camera  import save_user_image_service


def open_user_camera(parent, user_id):
    # ================= SAVE DIRECTORY =================
    save_dir = os.path.join("data", "user_images", str(user_id))
    os.makedirs(save_dir, exist_ok=True)

    # ================= LOGIC =================
    logic = UserCameraLogic(user_id)

    # ================= WINDOW =================
    window = tk.Toplevel(parent)
    window.title("User Camera")
    window.state("zoomed")
    window.configure(bg="#121212")

    parent.withdraw()

    # ================= HEADER =================
    header = tk.Frame(window, bg="#161717", height=60)
    header.pack(side="top", fill="x")

    tk.Button(
        header, text="⬅ Back",
        font=("Segoe UI", 12, "bold"),
        bg="#3970e6", fg="white", bd=0,
        command=lambda: go_back()
    ).pack(side="left", padx=20)

    tk.Label(
        header,
        text="USER CAMERA – FACE DATA COLLECTION",
        font=("Segoe UI", 18, "bold"),
        fg="white", bg="#161717"
    ).pack(side="left", padx=30)

    # ================= MAIN =================
    main = tk.Frame(window, bg="#121212")
    main.pack(fill="both", expand=True)

    # ================= SIDEBAR =================
    sidebar = tk.Frame(main, bg="#1e1e1e", width=260)
    sidebar.pack(side="left", fill="y")
    sidebar.pack_propagate(False)

    def sidebar_btn(text, color, cmd):
        tk.Button(
            sidebar,
            text=text,
            font=("Segoe UI", 13, "bold"),
            bg=color, fg="white",
            bd=0, height=2,
            command=cmd
        ).pack(fill="x", padx=25, pady=10)

    sidebar_btn("▶ Camera ON", "#28a745", logic.start_camera)
    sidebar_btn("⏸ Camera OFF", "#6c757d", logic.stop_camera)
    sidebar_btn("💾 Save Image", "#0d6efd", lambda: save_image())
    sidebar_btn("❌ Quit", "#dc3545", lambda: quit_camera())

    # ================= CAMERA VIEW =================
    viewer = tk.Frame(main, bg="black")
    viewer.pack(side="right", fill="both", expand=True)

    video_label = tk.Label(viewer, bg="black")
    video_label.pack(fill="both", expand=True)

    # ================= BLACK SCREEN =================
    def show_black_screen():
        w, h = video_label.winfo_width(), video_label.winfo_height()
        if w < 2 or h < 2:
            return

        black_img = Image.new("RGB", (w, h), "black")
        imgtk = ImageTk.PhotoImage(black_img)
        video_label.imgtk = imgtk
        video_label.configure(image=imgtk)

    # ================= SAVE IMAGE (SEPARATED) =================
    def save_image():
        save_user_image_service(
            user_id=user_id,
            frame=logic.frame,
            save_dir=save_dir
        )

    # ================= CAMERA LOOP =================
    def update_frame():
        frame = logic.read_frame()

        if frame is None:
            show_black_screen()
        else:
            rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            img = Image.fromarray(rgb)

            w, h = video_label.winfo_width(), video_label.winfo_height()
            if w > 1 and h > 1:
                img = img.resize((w, h))

            imgtk = ImageTk.PhotoImage(img)
            video_label.imgtk = imgtk
            video_label.configure(image=imgtk)

        window.after(15, update_frame)

    # ================= NAVIGATION =================
    def go_back():
        logic.stop_camera()
        window.destroy()
        parent.deiconify()
        parent.state("zoomed")

    def quit_camera():
        logic.stop_camera()
        window.destroy()
        parent.deiconify()
        parent.state("zoomed")

    update_frame()
