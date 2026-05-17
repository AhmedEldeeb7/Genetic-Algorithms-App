import random


particles_count = 5


def objective_function(x):

    return x ** 2


def generate_particles():

    particles = []

    for _ in range(particles_count):

        particle = {

            "position": random.randint(-10, 10),

            "velocity": random.randint(-2, 2),

            "best_position": 0,

            "best_fitness": float("inf")
        }

        particles.append(particle)

    return particles


def run_pso():

    particles = generate_particles()

    global_best_position = 0

    global_best_fitness = float("inf")

    result = ""

    for iteration in range(10):

        result += f"\nIteration {iteration + 1}\n"

        for particle in particles:

            position = particle["position"]

            fitness = objective_function(position)

            if fitness < particle["best_fitness"]:

                particle["best_fitness"] = fitness

                particle["best_position"] = position

            if fitness < global_best_fitness:

                global_best_fitness = fitness

                global_best_position = position

            particle["velocity"] = random.randint(-2, 2)

            particle["position"] += particle["velocity"]

            result += (
                f"Position: {particle['position']} | "
                f"Fitness: {fitness}\n"
            )

        result += (
            f"Global Best Position: "
            f"{global_best_position}\n"
        )

        result += (
            f"Global Best Fitness: "
            f"{global_best_fitness}\n"
        )

        result += "\n"

    return result