import random


customers = [1, 2, 3, 4, 5, 6]

vehicles = 2


distance_matrix = [

    [0, 10, 15, 20, 25, 18, 22],

    [10, 0, 35, 25, 17, 28, 19],

    [15, 35, 0, 30, 28, 16, 14],

    [20, 25, 30, 0, 22, 26, 24],

    [25, 17, 28, 22, 0, 12, 15],

    [18, 28, 16, 26, 12, 0, 20],

    [22, 19, 14, 24, 15, 20, 0]
]


def calculate_distance(route):

    total_distance = 0

    current = 0

    for customer in route:

        total_distance += distance_matrix[
            current
        ][
            customer
        ]

        current = customer

    total_distance += distance_matrix[
        current
    ][
        0
    ]

    return total_distance


def generate_population(size):

    population = []

    for _ in range(size):

        chromosome = customers.copy()

        random.shuffle(chromosome)

        population.append(chromosome)

    return population


def split_routes(chromosome):

    routes = []

    size = len(chromosome) // vehicles

    start = 0

    for _ in range(vehicles):

        end = start + size

        routes.append(
            chromosome[start:end]
        )

        start = end

    return routes


def run_vrp():

    population = generate_population(10)

    result = ""

    for generation in range(10):

        scored_population = []

        for chromosome in population:

            routes = split_routes(chromosome)

            total_distance = 0

            for route in routes:

                total_distance += calculate_distance(route)

            scored_population.append({
                "chromosome": chromosome,
                "fitness": total_distance,
                "routes": routes
            })

        scored_population = sorted(
            scored_population,
            key=lambda x: x["fitness"]
        )

        best = scored_population[0]

        result += f"\nGeneration {generation + 1}\n"

        result += f"Routes: {best['routes']}\n"

        result += f"Total Distance: {best['fitness']}\n"

        result += "\n"

        population = generate_population(10)

    return result