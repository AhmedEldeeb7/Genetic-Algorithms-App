import customtkinter as ctk

import matplotlib.pyplot as plt


class ComparePage(ctk.CTkFrame):

    def __init__(self, parent):
        super().__init__(parent)

        # Title
        title = ctk.CTkLabel(
            self,
            text="GA vs PSO Comparison",
            font=("Arial", 30, "bold")
        )

        title.pack(pady=20)

        # Description
        description = ctk.CTkLabel(
            self,
            text="Performance Comparison Between GA And PSO",
            font=("Arial", 16)
        )

        description.pack(pady=10)

        # Run Button
        run_button = ctk.CTkButton(
            self,
            text="Run Comparison",
            width=250,
            height=40,
            command=self.run_comparison
        )

        run_button.pack(pady=20)

        # Output Box
        self.output_box = ctk.CTkTextbox(
            self,
            width=900,
            height=400
        )

        self.output_box.pack(pady=20)

    def run_comparison(self):

        ga_fitness = [1, 2, 2, 3, 4, 5]

        pso_fitness = [9, 4, 4, 1, 0, 0]

        self.output_box.delete(
            "1.0",
            "end"
        )

        self.output_box.insert(
            "end",
            "GA Final Fitness: 5\n"
        )

        self.output_box.insert(
            "end",
            "PSO Final Fitness: 0\n"
        )

        plt.figure(figsize=(7, 5))

        plt.plot(
            ga_fitness,
            label="Genetic Algorithm",
            marker="o"
        )

        plt.plot(
            pso_fitness,
            label="PSO",
            marker="o"
        )

        plt.title("GA vs PSO Comparison")

        plt.xlabel("Iterations")

        plt.ylabel("Fitness")

        plt.legend()

        plt.grid(True)

        plt.show(block=False)