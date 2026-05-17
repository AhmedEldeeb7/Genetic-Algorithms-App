import customtkinter as ctk

from ui.basic_ga_page import BasicGAPage
from ui.knapsack_page import KnapsackPage
from ui.tsp_page import TSPPage
from ui.vrp_page import VRPPage
from ui.nqueen_page import NQueenPage
from ui.graph_page import GraphPage
from ui.nurse_page import NursePage
from ui.feature_page import FeaturePage
from ui.pso_page import PSOPage
from ui.dashboard_page import DashboardPage

from ui.compare_page import ComparePage

from ui.about_page import AboutPage

from ui.splash_screen import SplashScreen


class GeneticApp(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.withdraw()

        self.title("Genetic Algorithms Desktop App")

        self.state("zoomed")

        ctk.set_appearance_mode("dark")

        ctk.set_default_color_theme("blue")
        self.current_mode = "dark"

        self.create_layout()

        self.show_splash()

        self.show_dashboard_page()

    def show_splash(self):

        splash = SplashScreen(self)

        self.after(
            2500,
            lambda: self.close_splash(splash)
        )

    def close_splash(self, splash):

        splash.destroy()

        self.deiconify()

    def create_layout(self):

        self.sidebar = ctk.CTkScrollableFrame(
          self,
          width=250,
          corner_radius=0,
          fg_color="#1A1A1A"
        )

        self.sidebar.pack(
            side="left",
            fill="y"
        )

        # Main Area
        self.main_frame = ctk.CTkFrame(
          self,
          corner_radius=20
        )

        self.main_frame.pack(
            side="right",
            fill="both",
            expand=True
        )

        # Title
        title = ctk.CTkLabel(
            self.sidebar,
           text="🧬 Genetic Algorithms",
            font=("Arial", 24, "bold")
        )

        title.pack(pady=20)

        mode_button = ctk.CTkButton(
        self.sidebar,
    text="🌙 Toggle Mode",
    width=200,
    height=40,
    corner_radius=12,
    command=self.toggle_mode
    
        )

        mode_button.pack(pady=10)

        # Dashboard Button
        dashboard_button = ctk.CTkButton(
            self.sidebar,
           text="🏠 Dashboard",
            width=200,
            height=40,
             corner_radius=12,
            command=self.show_dashboard_page
        )

        dashboard_button.pack(pady=10)

        # Basic GA Button
        basic_button = ctk.CTkButton(
            self.sidebar,
            text="🧬 Basic GA",
            width=200,
            height=40,
             corner_radius=12,
            command=self.show_basic_page
        )

        basic_button.pack(pady=10)

        # Knapsack Button
        knapsack_button = ctk.CTkButton(
            self.sidebar,
            text="🎒 Knapsack",
            width=200,
            height=40,
             corner_radius=12,
            command=self.show_knapsack_page
        )

        knapsack_button.pack(pady=10)

        # TSP Button
        tsp_button = ctk.CTkButton(
            self.sidebar,
            text="🗺️ TSP",
            width=200,
            height=40,
             corner_radius=12,
            command=self.show_tsp_page
        )

        tsp_button.pack(pady=10)

        # VRP Button
        vrp_button = ctk.CTkButton(
            self.sidebar,
            text="🚚 VRP",
            width=200,
            height=40,
             corner_radius=12,
            command=self.show_vrp_page
        )

        vrp_button.pack(pady=10)

        # N Queen Button
        nqueen_button = ctk.CTkButton(
            self.sidebar,
            text="♟️ N Queen",
            width=200,
            height=40,
             corner_radius=12,
            command=self.show_nqueen_page
        )

        nqueen_button.pack(pady=10)

        # Graph Coloring Button
        graph_button = ctk.CTkButton(
            self.sidebar,
            text="🎨 Graph Coloring",
            width=200,
            height=40,
             corner_radius=12,
            command=self.show_graph_page
        )

        graph_button.pack(pady=10)

        # Nurse Scheduling Button
        nurse_button = ctk.CTkButton(
            self.sidebar,
            text="🏥 Nurse Scheduling",
            width=200,
            height=40,
             corner_radius=12,
            command=self.show_nurse_page
        )

        nurse_button.pack(pady=10)

        # Feature Selection Button
        feature_button = ctk.CTkButton(
            self.sidebar,
            text="🤖 Feature Selection",
            width=200,
            height=40,
             corner_radius=12,
            command=self.show_feature_page
        )

        feature_button.pack(pady=10)

        # PSO Button
        pso_button = ctk.CTkButton(
            self.sidebar,
            text="🐦 PSO",
            width=200,
            height=40,
             corner_radius=12,
            command=self.show_pso_page
        )

        pso_button.pack(pady=10)


        compare_button = ctk.CTkButton(
        self.sidebar,
    text="📊 GA vs PSO",
    width=200,
    height=40,
     corner_radius=12,
    command=self.show_compare_page
        )

        compare_button.pack(pady=10)


        about_button = ctk.CTkButton(
        self.sidebar,
    text="ℹ️ About",
    width=200,
    height=40,
     corner_radius=12,
    command=self.show_about_page
    )

        about_button.pack(pady=10)


    def clear_main_frame(self):

        for widget in self.main_frame.winfo_children():
            widget.destroy()

    def show_dashboard_page(self):

        self.clear_main_frame()

        page = DashboardPage(self.main_frame)

        page.pack(
            fill="both",
            expand=True
        )

    def show_basic_page(self):

        self.clear_main_frame()

        page = BasicGAPage(self.main_frame)

        page.pack(
            fill="both",
            expand=True
        )

    def show_knapsack_page(self):

        self.clear_main_frame()

        page = KnapsackPage(self.main_frame)

        page.pack(
            fill="both",
            expand=True
        )

    def show_tsp_page(self):

        self.clear_main_frame()

        page = TSPPage(self.main_frame)

        page.pack(
            fill="both",
            expand=True
        )

    def show_vrp_page(self):

        self.clear_main_frame()

        page = VRPPage(self.main_frame)

        page.pack(
            fill="both",
            expand=True
        )

    def show_nqueen_page(self):

        self.clear_main_frame()

        page = NQueenPage(self.main_frame)

        page.pack(
            fill="both",
            expand=True
        )

    def show_graph_page(self):

        self.clear_main_frame()

        page = GraphPage(self.main_frame)

        page.pack(
            fill="both",
            expand=True
        )

    def show_nurse_page(self):

        self.clear_main_frame()

        page = NursePage(self.main_frame)

        page.pack(
            fill="both",
            expand=True
        )

    def show_feature_page(self):

        self.clear_main_frame()

        page = FeaturePage(self.main_frame)

        page.pack(
            fill="both",
            expand=True
        )

    def show_pso_page(self):

        self.clear_main_frame()

        page = PSOPage(self.main_frame)

        page.pack(
            fill="both",
            expand=True
        )


    def show_compare_page(self):

        self.clear_main_frame()

        page = ComparePage(self.main_frame)

        page.pack(
            fill="both",
            expand=True
        )

    def toggle_mode(self):

        if self.current_mode == "dark":

            ctk.set_appearance_mode("light")

            self.current_mode = "light"

        else:

            ctk.set_appearance_mode("dark")

            self.current_mode = "dark"


    def show_about_page(self):

        self.clear_main_frame()

        page = AboutPage(self.main_frame)

        page.pack(
            fill="both",
            expand=True
        )


if __name__ == "__main__":

    app = GeneticApp()

    app.mainloop()