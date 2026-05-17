import random

import time


TARGET = "HELLO"


def generate_chromosome():

    letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ "

    chromosome = ""

    for _ in range(len(TARGET)):

        chromosome += random.choice(letters)

    return chromosome


def calculate_fitness(chromosome):

    fitness = 0

    for i in range(len(TARGET)):

        if chromosome[i] == TARGET[i]:

            fitness += 1

    return fitness


def selection(population):

    population = sorted(
        population,
        key=lambda x: x["fitness"],
        reverse=True
    )

    return population[:2]


def crossover(parent1, parent2):

    point = random.randint(
        1,
        len(parent1) - 2
    )

    child = (
        parent1[:point]
        +
        parent2[point:]
    )

    crossover_info = (
        f"\nParent 1: {parent1}"
        f"\nParent 2: {parent2}"
        f"\nCrossover Point: {point}"
        f"\nChild: {child}\n"
    )

    return child, crossover_info
def mutation(chromosome, mutation_rate):

    letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ "

    chromosome = list(chromosome)

    for i in range(len(chromosome)):

        if random.random() < mutation_rate:

            chromosome[i] = random.choice(letters)

    return "".join(chromosome)


def run_basic_ga(population_size, mutation_rate):

    population = []

    for _ in range(population_size):

        chromosome = generate_chromosome()

        fitness = calculate_fitness(chromosome)

        population.append({
            "chromosome": chromosome,
            "fitness": fitness
        })

    result = ""

    generation = 1

    fitness_history = []

    while generation <= 100:

        population = sorted(
            population,
            key=lambda x: x["fitness"],
            reverse=True
        )

        best = population[0]

        fitness_history.append(
          best["fitness"]
        )

        result += f"\nGeneration {generation}\n"
        result += f"Best Chromosome: {best['chromosome']}\n"
        result += f"Fitness: {best['fitness']}\n"

        if best["chromosome"] == TARGET:

            result += "\nTarget Reached Successfully!"

            break

        parents = selection(population)

        new_population = []

        while len(new_population) < population_size:

            child, crossover_info = crossover(
                parents[0]["chromosome"],
                parents[1]["chromosome"]
            )

            result += crossover_info

            child = mutation(
                child,
                mutation_rate
            )

            fitness = calculate_fitness(child)

            new_population.append({
                "chromosome": child,
                "fitness": fitness
            })

        population = new_population

        time.sleep(0.2)

        generation += 1

    return result, fitness_history