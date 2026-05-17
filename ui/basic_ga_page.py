import customtkinter as ctk

import matplotlib.pyplot as plt

from matplotlib.animation import FuncAnimation

from algorithms.basic_ga import run_basic_ga

from tkinter import filedialog


class BasicGAPage(ctk.CTkFrame):

    def __init__(self, parent):
        super().__init__(parent)

        # Title
        title = ctk.CTkLabel(
            self,
            text="Basic Genetic Algorithm",
            font=("Arial", 30, "bold")
        )

        title.pack(pady=20)

        # Input Frame
        input_frame = ctk.CTkFrame(self)

        input_frame.pack(pady=20)

        # Population Size
        pop_label = ctk.CTkLabel(
            input_frame,
            text="Population Size"
        )

        pop_label.grid(
            row=0,
            column=0,
            padx=10,
            pady=10
        )

        self.population_entry = ctk.CTkEntry(
            input_frame,
            width=200
        )

        self.population_entry.grid(
            row=0,
            column=1,
            padx=10,
            pady=10
        )

        self.population_entry.insert(0, "20")

        # Mutation Rate
        mutation_label = ctk.CTkLabel(
            input_frame,
            text="Mutation Rate"
        )

        mutation_label.grid(
            row=1,
            column=0,
            padx=10,
            pady=10
        )

        self.mutation_entry = ctk.CTkEntry(
            input_frame,
            width=200
        )

        self.mutation_entry.grid(
            row=1,
            column=1,
            padx=10,
            pady=10
        )

        self.mutation_entry.insert(0, "0.1")

        # Run Button
        run_button = ctk.CTkButton(
            self,
            text="Run Algorithm",
            command=self.run_algorithm
        )

        run_button.pack(pady=20)

        # Progress Bar
        self.progress = ctk.CTkProgressBar(
            self,
            width=400
        )

        self.progress.pack(pady=10)

        self.progress.set(0)

        # Save Button
        save_button = ctk.CTkButton(
            self,
            text="Save Results",
            command=self.save_results
        )

        save_button.pack(pady=10)

        # Generation Label
        self.generation_label = ctk.CTkLabel(
            self,
            text="Current Generation: 0",
            font=("Arial", 18)
        )

        self.generation_label.pack(pady=10)

        # Output Box
        self.output_box = ctk.CTkTextbox(
            self,
            width=900,
            height=400
        )

        self.output_box.pack(pady=20)

    def save_results(self):

        file_path = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text Files", "*.txt")]
        )

        if file_path:

            with open(
                file_path,
                "w"
            ) as file:

                file.write(
                    self.last_result
                )

    def run_algorithm(self):

        self.progress.set(0)

        self.update_idletasks()

        population_size = int(
            self.population_entry.get()
        )

        mutation_rate = float(
            self.mutation_entry.get()
        )

        result, history = run_basic_ga(
            population_size,
            mutation_rate
        )

        for generation in range(len(history)):

            self.generation_label.configure(
                text=f"Current Generation: {generation + 1}"
            )

            self.progress.set(
                (generation + 1) / len(history)
            )

            self.update()

            self.after(100)

        self.progress.set(1)

        self.update_idletasks()

        self.output_box.delete(
            "1.0",
            "end"
        )

        self.output_box.insert(
            "end",
            result
        )

        self.last_result = result

        # Real Time Fitness Chart
        fig, ax = plt.subplots()

        x_data = []

        y_data = []

        line, = ax.plot(
            x_data,
            y_data,
            marker="o"
        )

        ax.set_title(
            "Real Time Fitness Chart"
        )

        ax.set_xlabel(
            "Generation"
        )

        ax.set_ylabel(
            "Fitness"
        )

        def update(frame):

            x_data.append(frame + 1)

            y_data.append(history[frame])

            line.set_data(
                x_data,
                y_data
            )

            ax.relim()

            ax.autoscale_view()

            return line,

        self.animation = FuncAnimation(
            fig,
            update,
            frames=len(history),
            interval=300,
            repeat=False
        )

        plt.tight_layout()

        plt.show(block=False)