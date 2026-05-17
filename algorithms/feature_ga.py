import random


features = [

    "Age",

    "Salary",

    "Height",

    "Weight",

    "Education",

    "Experience"
]


def generate_chromosome():

    chromosome = []

    for _ in range(len(features)):

        chromosome.append(
            random.randint(0, 1)
        )

    return chromosome


def calculate_fitness(chromosome):

    selected_features = sum(chromosome)

    accuracy = random.randint(70, 100)

    fitness = accuracy + selected_features

    return fitness


def run_feature_selection():

    population = []

    for _ in range(10):

        population.append(
            generate_chromosome()
        )

    result = ""

    for generation in range(10):

        scored_population = []

        for chromosome in population:

            fitness = calculate_fitness(
                chromosome
            )

            scored_population.append({
                "chromosome": chromosome,
                "fitness": fitness
            })

        scored_population = sorted(
            scored_population,
            key=lambda x: x["fitness"],
            reverse=True
        )

        best = scored_population[0]

        selected = []

        for i in range(len(best["chromosome"])):

            if best["chromosome"][i] == 1:

                selected.append(
                    features[i]
                )

        result += f"\nGeneration {generation + 1}\n"

        result += f"Selected Features: {selected}\n"

        result += f"Fitness: {best['fitness']}\n"

        result += "\n"

        population = []

        for _ in range(10):

            population.append(
                generate_chromosome()
            )

    return result