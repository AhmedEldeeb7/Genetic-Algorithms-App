import customtkinter as ctk


class AboutPage(ctk.CTkFrame):

    def __init__(self, parent):
        super().__init__(parent)

        # Title
        title = ctk.CTkLabel(
            self,
            text="About Project",
            font=("Arial", 32, "bold")
        )

        title.pack(pady=30)

        # Project Name
        project_name = ctk.CTkLabel(
            self,
            text="Genetic Algorithms Desktop Application",
            font=("Arial", 24)
        )

        project_name.pack(pady=10)

        # Student Name
        student = ctk.CTkLabel(
            self,
            text="Students: Ahmed Mohamed && Ahmed Elsayed",
            font=("Arial", 20)
        )

        student.pack(pady=10)

        # Course
        course = ctk.CTkLabel(
            self,
            text="Course: Genetic Algorithms",
            font=("Arial", 20)
        )

        course.pack(pady=10)

        # Description
        description = ctk.CTkTextbox(
            self,
            width=900,
            height=350
        )

        description.pack(pady=20)

        text = """

This project is a desktop application for Genetic Algorithms
and Optimization Problems.

Implemented Algorithms:

- Basic Genetic Algorithm
- Knapsack Problem
- Traveling Salesman Problem (TSP)
- Vehicle Routing Problem (VRP)
- N Queen Problem
- Graph Coloring Problem
- Nurse Scheduling
- Feature Selection
- Particle Swarm Optimization (PSO)

Technologies Used:

- Python
- CustomTkinter
- Matplotlib
- NetworkX

        """

        description.insert(
            "1.0",
            text
        )

        description.configure(
            state="disabled"
        )