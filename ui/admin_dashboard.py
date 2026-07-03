import tkinter as tk
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
from db.db_connection import db

# ================= THEME =================
BG = "#09090b"
CARD = "#18181b"
BORDER = "#27272a"
BORDER_HOVER = "#3f3f46"

TEXT = "#fafafa"
MUTED = "#a1a1aa"

ACCENT = "#3b82f6"
SUCCESS = "#10b981"
DANGER = "#ef4444"

PURPLE = "#8b5cf6"
CYAN = "#22d3ee"
PINK = "#ec4899"
ORANGE = "#f59e0b"


class AdminDashboard:
    def __init__(self, window, user_id, email):
        self.window = window
        self.user_id = user_id
        self.email = email

        self.window.title("Admin Intelligence")
        self.window.state("zoomed")
        self.window.configure(bg=BG)

        self.build_ui()

    # ================= UI =================
    def build_ui(self):
        root = tk.Frame(self.window, bg=BG)
        root.pack(fill="both", expand=True)

        # ================= SIDEBAR =================
        sidebar = tk.Frame(root, bg="#0b1220", width=220)
        sidebar.pack(side="left", fill="y")
        sidebar.pack_propagate(False)

        tk.Label(
            sidebar, text="Darken",
            fg=TEXT, bg="#0b1220",
            font=("Inter", 18, "bold")
        ).pack(anchor="w", padx=20, pady=20)

        for item in ["Dashboard", "Analytics", "Widgets", "Apps", "Components"]:
            lbl = tk.Label(
                sidebar, text=item,
                fg=MUTED, bg="#0b1220",
                font=("Inter", 10)
            )
            lbl.pack(anchor="w", padx=20, pady=10)

            lbl.bind("<Enter>", lambda e, l=lbl: l.config(fg=TEXT))
            lbl.bind("<Leave>", lambda e, l=lbl: l.config(fg=MUTED))

        # ================= CONTENT =================
        content = tk.Frame(root, bg=BG)
        content.pack(side="left", fill="both", expand=True)

        # ================= HEADER =================
        header = tk.Frame(
            content, bg=CARD, height=64,
            highlightbackground=BORDER, highlightthickness=1
        )
        header.pack(fill="x")
        header.pack_propagate(False)

        header_inner = tk.Frame(header, bg=CARD)
        header_inner.pack(fill="both", expand=True, padx=30)

        tk.Label(
            header_inner, text="INTELLIGENCE OS",
            fg=ACCENT, bg=CARD,
            font=("Inter", 10, "bold")
        ).pack(side="left")

        profile = tk.Frame(header_inner, bg=CARD)
        profile.pack(side="right")

        tk.Label(
            profile, text=self.email,
            fg=MUTED, bg=CARD,
            font=("Inter", 9)
        ).pack(side="left", padx=16)

        logout_btn = tk.Label(
            profile,
            text="LOGOUT",
            bg=DANGER,
            fg=TEXT,
            padx=14,
            pady=6,
            font=("Inter", 9, "bold"),
            cursor="hand2"
        )
        logout_btn.pack(side="left")

        logout_btn.bind("<Button-1>", lambda e: self.logout())
        logout_btn.bind("<Enter>", lambda e: logout_btn.config(bg="#dc2626"))
        logout_btn.bind("<Leave>", lambda e: logout_btn.config(bg=DANGER))

        # ================= PAGE =================
        page = tk.Frame(content, bg=BG)
        page.pack(fill="both", expand=True, padx=40, pady=30)

        tk.Label(
            page, text="Dashboard / Index",
            fg=MUTED, bg=BG,
            font=("Inter", 9)
        ).pack(anchor="w")

        tk.Label(
            page, text="Admin Intelligence",
            fg=TEXT, bg=BG,
            font=("Inter", 28, "bold")
        ).pack(anchor="w", pady=(8, 30))

        # ================= KPI =================
        kpi_frame = tk.Frame(page, bg=BG)
        kpi_frame.pack(fill="x")

        for i in range(4):
            kpi_frame.grid_columnconfigure(i, weight=1)

        self.kpi_card(kpi_frame, "Users", self.total_users(), 0)
        self.kpi_card(kpi_frame, "Images", self.total_images(), 1)
        self.kpi_card(kpi_frame, "Motion Events", self.total_motion(), 2)
        self.kpi_card(kpi_frame, "Face Samples", self.total_face_samples(), 3)

        # ================= CHART GRID =================
        charts = tk.Frame(page, bg=BG)
        charts.pack(fill="both", expand=True, pady=30)

        charts.grid_rowconfigure(0, weight=2)
        charts.grid_rowconfigure(1, weight=1)
        charts.grid_columnconfigure(0, weight=3)
        charts.grid_columnconfigure(1, weight=2)

        self.bar_chart(charts, 0, 0)
        self.donut_chart(charts, 0, 1)
        self.line_chart(charts, 1, 0, colspan=2)

    # ================= KPI CARD =================
    def kpi_card(self, parent, title, value, col):
        outer = tk.Frame(parent, bg=BORDER, padx=1, pady=1)
        outer.grid(row=0, column=col, padx=15, sticky="nsew")

        card = tk.Frame(outer, bg=CARD, height=120)
        card.pack(fill="both", expand=True)
        card.pack_propagate(False)

        outer.bind("<Enter>", lambda e: outer.config(bg=BORDER_HOVER))
        outer.bind("<Leave>", lambda e: outer.config(bg=BORDER))

        tk.Label(
            card, text=title.upper(),
            fg=MUTED, bg=CARD,
            font=("Inter", 9, "bold")
        ).pack(anchor="w", padx=20, pady=(20, 5))

        tk.Label(
            card, text=f"{value:,}",
            fg=TEXT, bg=CARD,
            font=("Inter", 26, "bold")
        ).pack(anchor="w", padx=20)

    # ================= DATABASE =================
    def total_users(self):
        return db.users.count_documents({})

    def total_images(self):
        return db.user_images.count_documents({})

    def total_motion(self):
        return db.motion_events.count_documents({})

    def total_face_samples(self):
        return db.face_samples.count_documents({})

    # ================= BAR CHART =================
    def bar_chart(self, parent, row, col):
        data = list(db.user_processed_images.aggregate([
            {"$group": {"_id": "$operation", "count": {"$sum": 1}}}
        ]))

        fig = Figure(figsize=(6, 4), dpi=100)
        ax = fig.add_subplot(111)
        fig.patch.set_facecolor(CARD)
        ax.set_facecolor(CARD)

        labels = [str(d["_id"]) for d in data]
        values = [d["count"] for d in data]
        colors = [PURPLE, CYAN, PINK, ORANGE][:len(labels)]

        ax.bar(labels, values, color=colors)
        ax.set_title("IMAGE PROCESSING USAGE", color=MUTED, loc="left", fontsize=10)

        ax.tick_params(axis="x", colors=MUTED, labelsize=8)
        ax.tick_params(axis="y", colors=MUTED, labelsize=8)

        self.clean_axes(ax)
        self.draw(fig, parent, row, col)

    # ================= DONUT CHART =================
    def donut_chart(self, parent, row, col):
        detected = db.face_detections.count_documents({"detections.face": True})
        total = db.face_detections.count_documents({})

        fig = Figure(figsize=(4, 4), dpi=100)
        ax = fig.add_subplot(111)
        fig.patch.set_facecolor(CARD)
        ax.set_facecolor(CARD)

        if total > 0:
            ax.pie(
                [detected, total - detected],
                colors=[SUCCESS, BORDER],
                startangle=90,
                wedgeprops=dict(width=0.35)
            )
            ax.text(
                0, 0,
                f"{int((detected / total) * 100)}%",
                color=TEXT,
                ha="center",
                va="center",
                fontsize=16,
                fontweight="bold"
            )

        ax.set_title("FACE DETECTION ACCURACY", color=MUTED, loc="left", fontsize=10)
        self.draw(fig, parent, row, col)

    # ================= LINE CHART =================
    def line_chart(self, parent, row, col, colspan=1):
        data = list(db.motion_events.aggregate([
            {"$group": {
                "_id": {"$dateToString": {"format": "%Y-%m-%d", "date": "$created_at"}},
                "count": {"$sum": 1}
            }},
            {"$sort": {"_id": 1}}
        ]))

        fig = Figure(figsize=(10, 4), dpi=100)
        ax = fig.add_subplot(111)
        fig.patch.set_facecolor(CARD)
        ax.set_facecolor(CARD)

        dates = [d["_id"] for d in data]
        counts = [d["count"] for d in data]

        ax.plot(dates, counts, color=CYAN, linewidth=2)
        ax.fill_between(dates, counts, color=CYAN, alpha=0.2)

        ax.set_title("MOTION ACTIVITY OVER TIME", color=MUTED, loc="left", fontsize=10)
        ax.tick_params(axis="x", colors=MUTED, labelsize=8)
        ax.tick_params(axis="y", colors=MUTED, labelsize=8)

        self.clean_axes(ax)
        self.draw(fig, parent, row, col, colspan)

    # ================= UTIL =================
    def clean_axes(self, ax):
        for spine in ax.spines.values():
            spine.set_visible(False)

    def draw(self, fig, parent, row, col, colspan=1):
        outer = tk.Frame(parent, bg=BORDER, padx=1, pady=1)
        outer.grid(row=row, column=col, columnspan=colspan,
                   padx=15, pady=15, sticky="nsew")

        inner = tk.Frame(outer, bg=CARD)
        inner.pack(fill="both", expand=True)

        canvas = FigureCanvasTkAgg(fig, master=inner)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True, padx=8, pady=8)

    def logout(self):
        self.window.destroy()
        from ui.login import LoginForm
        w = tk.Tk()
        LoginForm(w)
        w.mainloop()
