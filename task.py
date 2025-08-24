import random
import math


# Визначення функції Сфери
def sphere_function(x):
    return sum(xi**2 for xi in x)


# Генерація випадкової точки в межах
def random_solution(bounds):
    return [random.uniform(low, high) for (low, high) in bounds]


# Обмеження значень у межах bounds
def clip_bounds(x, bounds):
    return [max(min(xi, high), low) for xi, (low, high) in zip(x, bounds)]


# Hill Climbing
def hill_climbing(func, bounds, iterations=1000, epsilon=1e-6):
    current = random_solution(bounds)
    current_value = func(current)
    step_size = 0.01

    for _ in range(iterations):
        candidate = [xi + random.uniform(-step_size, step_size) for xi in current]
        candidate = clip_bounds(candidate, bounds)
        candidate_value = func(candidate)

        if abs(candidate_value - current_value) < epsilon:
            break

        if candidate_value < current_value:
            current, current_value = candidate, candidate_value

    return current, current_value


# Random Local Search
def random_local_search(func, bounds, iterations=1000, epsilon=1e-6):
    best = random_solution(bounds)
    best_value = func(best)

    for _ in range(iterations):
        candidate = random_solution(bounds)
        candidate_value = func(candidate)

        if abs(candidate_value - best_value) < epsilon:
            break

        if candidate_value < best_value:
            best, best_value = candidate, candidate_value

    return best, best_value


# Simulated Annealing
def simulated_annealing(
    func, bounds, iterations=1000, temp=1000, cooling_rate=0.95, epsilon=1e-6
):
    current = random_solution(bounds)
    current_value = func(current)

    for _ in range(iterations):
        if temp < epsilon:
            break

        candidate = [xi + random.uniform(-1, 1) for xi in current]
        candidate = clip_bounds(candidate, bounds)
        candidate_value = func(candidate)

        delta = candidate_value - current_value

        if delta < 0 or random.random() < math.exp(-delta / temp):
            current, current_value = candidate, candidate_value

        temp *= cooling_rate

    return current, current_value


if __name__ == "__main__":
    # Межі для функції
    bounds = [(-5, 5), (-5, 5)]

    # Виконання алгоритмів
    print("Hill Climbing:")
    hc_solution, hc_value = hill_climbing(sphere_function, bounds)
    print("Розв'язок:", hc_solution, "Значення:", hc_value)

    print("\nRandom Local Search:")
    rls_solution, rls_value = random_local_search(sphere_function, bounds)
    print("Розв'язок:", rls_solution, "Значення:", rls_value)

    print("\nSimulated Annealing:")
    sa_solution, sa_value = simulated_annealing(sphere_function, bounds)
    print("Розв'язок:", sa_solution, "Значення:", sa_value)