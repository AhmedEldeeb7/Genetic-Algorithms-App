import random


N = 8


def generate_chromosome():

    chromosome = []

    for _ in range(N):

        chromosome.append(
            random.randint(0, N - 1)
        )

    return chromosome


def calculate_fitness(chromosome):

    conflicts = 0

    for i in range(N):

        for j in range(i + 1, N):

            # Same Row
            if chromosome[i] == chromosome[j]:

                conflicts += 1

            # Diagonal Conflict
            if abs(chromosome[i] - chromosome[j]) == abs(i - j):

                conflicts += 1

    return conflicts


def run_nqueen():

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
            key=lambda x: x["fitness"]
        )

        best = scored_population[0]

        result += f"\nGeneration {generation + 1}\n"

        result += f"Board: {best['chromosome']}\n"

        result += f"Conflicts: {best['fitness']}\n"

        result += "\n"

        population = []

        for _ in range(10):

            population.append(
                generate_chromosome()
            )

    return result