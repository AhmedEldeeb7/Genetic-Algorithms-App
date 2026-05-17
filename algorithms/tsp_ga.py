import random

import matplotlib.pyplot as plt

cities = ["A", "B", "C", "D", "E"]

city_positions = {

    0: (1, 5),

    1: (5, 8),

    2: (8, 5),

    3: (6, 1),

    4: (2, 1)
}


distance_matrix = [

    [0, 10, 15, 20, 25],

    [10, 0, 35, 25, 17],

    [15, 35, 0, 30, 28],

    [20, 25, 30, 0, 22],

    [25, 17, 28, 22, 0]
]


def calculate_distance(route):

    total_distance = 0

    for i in range(len(route) - 1):

        from_city = route[i]

        to_city = route[i + 1]

        total_distance += distance_matrix[
            from_city
        ][
            to_city
        ]

    total_distance += distance_matrix[
        route[-1]
    ][
        route[0]
    ]

    return total_distance


def generate_population(size):

    population = []

    for _ in range(size):

        chromosome = list(
            range(len(cities))
        )

        random.shuffle(chromosome)

        population.append(chromosome)

    return population


def run_tsp():

    population = generate_population(10)

    result = ""

    for generation in range(10):

        scored_population = []

        for chromosome in population:

            distance = calculate_distance(
                chromosome
            )

            scored_population.append({
                "chromosome": chromosome,
                "fitness": distance
            })

        scored_population = sorted(
            scored_population,
            key=lambda x: x["fitness"]
        )

        best = scored_population[0]

        route_names = []

        for city_index in best["chromosome"]:

            route_names.append(
                cities[city_index]
            )

        result += f"\nGeneration {generation + 1}\n"

        result += f"Best Route: {route_names}\n"

        result += f"Distance: {best['fitness']}\n"

        result += "\n"

        population = generate_population(10)

    best_route = best["chromosome"]

    x = []

    y = []

    for city in best_route:

        x.append(
            city_positions[city][0]
        )

        y.append(
            city_positions[city][1]
        )

    first_city = best_route[0]

    x.append(
        city_positions[first_city][0]
    )

    y.append(
        city_positions[first_city][1]
    )

    plt.figure(figsize=(6, 6))

    plt.plot(
        x,
        y,
        marker="o"
    )

    for city in best_route:

        plt.text(
            city_positions[city][0],
            city_positions[city][1],
            cities[city],
            fontsize=12
        )

    plt.title("TSP Route Visualization")

    plt.grid(True)

    plt.show(block=False)

    return result