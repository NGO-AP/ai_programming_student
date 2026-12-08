import random
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

def secretary_problem_poging(n=100, stopping_point=1):
    candidates = list(range(1, n+1))
    random.shuffle(candidates)

    #explorefase
    best_so_far = min(candidates[:stopping_point])

    chosen = None

    for candidate in candidates[stopping_point:]:
        if candidate < best_so_far:
            chosen = candidate
            break

    if chosen is None:
        chosen = candidates[-1]

    return (chosen == 1)

def estimate_success_rate(stopping_point, simulations=1000, n=100):
    successes = 0

    for i in range(simulations):
        if secretary_problem_poging(n, stopping_point):
            successes += 1
    return successes / simulations

N = 100
simulations = 1000

success_rates = []

for stop in range(1, N+1):
    rate = estimate_success_rate(stop, simulations, N)
    success_rates.append(rate)

best_stopping_point = np.argmax(success_rates)
best_rate = max(success_rates)

# Seaborn styling
sns.set_theme(style="whitegrid")

plt.figure(figsize=(10, 6))

ax = sns.lineplot(
    x=range(1, N + 1),
    y=success_rates,
    linewidth=2
)

ax.axvline(
    best_stopping_point,
    color="red",
    linestyle="--",
    label=f"Beste stop = {best_stopping_point}"
)
plt.xlabel("Aantal kandidaten observeren")
plt.ylabel("Kans om nummer 1 te selecteren")
plt.title("Secretary Problem - Monte Carlo simulatie")
plt.show()