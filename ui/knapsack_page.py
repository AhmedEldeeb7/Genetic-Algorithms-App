import customtkinter as ctk

from algorithms.knapsack_ga import run_knapsack


class KnapsackPage(ctk.CTkFrame):

    def __init__(self, parent):
        super().__init__(parent)

        # Title
        title = ctk.CTkLabel(
            self,
            text="Knapsack Problem",
            font=("Arial", 30, "bold")
        )

        title.pack(pady=20)

        # Description
        description = ctk.CTkLabel(
            self,
            text="Genetic Algorithm Solution For Knapsack Problem",
            font=("Arial", 16)
        )

        description.pack(pady=10)

        # Run Button
        run_button = ctk.CTkButton(
            self,
            text="Run Knapsack",
            width=200,
            height=40,
            command=self.run_algorithm
        )

        run_button.pack(pady=20)

        # Output Box
        self.output_box = ctk.CTkTextbox(
            self,
            width=900,
            height=450
        )

        self.output_box.pack(pady=20)

    def run_algorithm(self):

        result = run_knapsack()

        self.output_box.delete(
            "1.0",
            "end"
        )

        self.output_box.insert(
            "end",
            result
        )