import customtkinter as ctk


class SplashScreen(ctk.CTkToplevel):

    def __init__(self, parent):
        super().__init__(parent)

        self.geometry("500x300")

        self.title("Loading")

        self.overrideredirect(True)

        self.configure(fg_color="#1E1E1E")

        # Center Window
        screen_width = self.winfo_screenwidth()

        screen_height = self.winfo_screenheight()

        x = (screen_width // 2) - (500 // 2)

        y = (screen_height // 2) - (300 // 2)

        self.geometry(f"500x300+{x}+{y}")

        # Title
        title = ctk.CTkLabel(
            self,
            text="🧬 Genetic Algorithms",
            font=("Arial", 32, "bold")
        )

        title.pack(pady=60)

        # Subtitle
        subtitle = ctk.CTkLabel(
            self,
            text="Desktop Application",
            font=("Arial", 20)
        )

        subtitle.pack(pady=10)

        # Loading
        loading = ctk.CTkLabel(
            self,
            text="Loading...",
            font=("Arial", 18)
        )

        loading.pack(pady=40)