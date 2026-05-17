import random


nurses = ["N1", "N2", "N3", "N4"]

days = 7

shifts = ["Morning", "Evening"]


def generate_schedule():

    schedule = []

    for _ in range(days):

        day_schedule = []

        for _ in shifts:

            nurse = random.choice(nurses)

            day_schedule.append(nurse)

        schedule.append(day_schedule)

    return schedule


def calculate_fitness(schedule):

    conflicts = 0

    for day in schedule:

        if day[0] == day[1]:

            conflicts += 1

    return conflicts


def run_nurse_scheduling():

    population = []

    for _ in range(10):

        population.append(
            generate_schedule()
        )

    result = ""

    for generation in range(10):

        scored_population = []

        for schedule in population:

            fitness = calculate_fitness(
                schedule
            )

            scored_population.append({
                "schedule": schedule,
                "fitness": fitness
            })

        scored_population = sorted(
            scored_population,
            key=lambda x: x["fitness"]
        )

        best = scored_population[0]

        result += f"\nGeneration {generation + 1}\n"

        result += "Schedule:\n"

        for day_index in range(days):

            result += (
                f"Day {day_index + 1}: "
                f"{best['schedule'][day_index]}\n"
            )

        result += f"Conflicts: {best['fitness']}\n"

        result += "\n"

        population = []

        for _ in range(10):

            population.append(
                generate_schedule()
            )

    return result