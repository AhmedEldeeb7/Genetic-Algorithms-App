import random


weights = [10, 20, 30, 40, 50]

values = [60, 100, 120, 140, 200]

capacity = 100


def fitness(chromosome):

    total_weight = 0

    total_value = 0

    for i in range(len(chromosome)):

        if chromosome[i] == 1:

            total_weight += weights[i]

            total_value += values[i]

    if total_weight > capacity:

        return 0

    return total_value


def generate_population(size):

    population = []

    for _ in range(size):

        chromosome = []

        for _ in range(len(weights)):

            chromosome.append(
                random.randint(0, 1)
            )

        population.append(chromosome)

    return population


def run_knapsack():

    population = generate_population(10)

    result = ""

    for generation in range(10):

        scored_population = []

        for chromosome in population:

            scored_population.append({
                "chromosome": chromosome,
                "fitness": fitness(chromosome)
            })

        scored_population = sorted(
            scored_population,
            key=lambda x: x["fitness"],
            reverse=True
        )

        best = scored_population[0]

        result += f"\nGeneration {generation + 1}\n"

        result += f"Best Chromosome: {best['chromosome']}\n"

        result += f"Fitness: {best['fitness']}\n"

        result += "\n"

        population = generate_population(10)

    return result