import random

import networkx as nx

import matplotlib.pyplot as plt

nodes = 5


edges = [

    (0, 1),

    (0, 2),

    (1, 2),

    (1, 3),

    (2, 4),

    (3, 4)
]


colors = [0, 1, 2]


def generate_chromosome():

    chromosome = []

    for _ in range(nodes):

        chromosome.append(
            random.choice(colors)
        )

    return chromosome


def calculate_fitness(chromosome):

    conflicts = 0

    for edge in edges:

        node1 = edge[0]

        node2 = edge[1]

        if chromosome[node1] == chromosome[node2]:

            conflicts += 1

    return conflicts


def run_graph_coloring():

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

        result += f"Color Assignment: {best['chromosome']}\n"

        result += f"Conflicts: {best['fitness']}\n"

        result += "\n"

        population = []

        for _ in range(10):

            population.append(
                generate_chromosome()
            )

    best_colors = best["chromosome"]

    G = nx.Graph()

    for node in range(nodes):

        G.add_node(node)

    for edge in edges:

        G.add_edge(edge[0], edge[1])

    color_map = []

    colors_names = [
        "red",
        "green",
        "blue"
    ]

    for color_index in best_colors:

        color_map.append(
            colors_names[color_index]
        )

    plt.figure(figsize=(6, 6))

    nx.draw(
        G,
        with_labels=True,
        node_color=color_map,
        node_size=1000,
        font_size=14
    )

    plt.title("Graph Coloring Visualization")

    plt.show(block=False)          

    return result