import customtkinter as ctk


class DashboardPage(ctk.CTkFrame):

    def __init__(self, parent):
        super().__init__(parent)

        # Title
        title = ctk.CTkLabel(
            self,
            text="Genetic Algorithms Dashboard",
            font=("Arial", 32, "bold")
        )

        title.pack(pady=30)

        # Statistics Frame
        stats_frame = ctk.CTkFrame(self)

        stats_frame.pack(pady=30)

        # Algorithms Card
        algorithms_card = ctk.CTkFrame(
            stats_frame,
            width=220,
            height=150
        )

        algorithms_card.grid(
            row=0,
            column=0,
            padx=20
        )

        algorithms_title = ctk.CTkLabel(
            algorithms_card,
            text="Algorithms",
            font=("Arial", 22, "bold")
        )

        algorithms_title.pack(pady=20)

        algorithms_count = ctk.CTkLabel(
            algorithms_card,
            text="9",
            font=("Arial", 40)
        )

        algorithms_count.pack()

        # Problems Card
        problems_card = ctk.CTkFrame(
            stats_frame,
            width=220,
            height=150
        )

        problems_card.grid(
            row=0,
            column=1,
            padx=20
        )

        problems_title = ctk.CTkLabel(
            problems_card,
            text="Optimization Problems",
            font=("Arial", 20, "bold")
        )

        problems_title.pack(pady=20)

        problems_count = ctk.CTkLabel(
            problems_card,
            text="8",
            font=("Arial", 40)
        )

        problems_count.pack()

        # AI Card
        ai_card = ctk.CTkFrame(
            stats_frame,
            width=220,
            height=150
        )

        ai_card.grid(
            row=0,
            column=2,
            padx=20
        )

        ai_title = ctk.CTkLabel(
            ai_card,
            text="AI Modules",
            font=("Arial", 22, "bold")
        )

        ai_title.pack(pady=20)

        ai_count = ctk.CTkLabel(
            ai_card,
            text="3",
            font=("Arial", 40)
        )

        ai_count.pack()

        # Footer
        footer = ctk.CTkLabel(
            self,
            text="Genetic Algorithms Desktop Application",
            font=("Arial", 18)
        )

        footer.pack(pady=40)