import gradio as gr
from itertools import permutations

INF = float("inf")


def tsp_brute_force(cost, n):
    cities = list(range(1, n))
    best_cost = INF
    best_path = None

    for perm in permutations(cities):
        path = [0] + list(perm) + [0]
        total = sum(cost[path[i]][path[i + 1]] for i in range(n))

        if total < best_cost:
            best_cost = total
            best_path = path

    return best_path, best_cost


def solve():
    cost = [
        [INF, 10, 8, 9, 7],
        [10, INF, 10, 5, 6],
        [8, 10, INF, 8, 9],
        [9, 5, 8, INF, 6],
        [7, 6, 9, 6, INF],
    ]

    cities = ["A", "B", "C", "D", "E"]
    n = 5

    best_path, best_cost = tsp_brute_force(cost, n)

    output = "5-City Travelling Salesman Problem\n\n"

    output += "Cost Matrix:\n"
    output += "\t" + "\t".join(cities) + "\n"

    for i in range(n):
        row = []
        for value in cost[i]:
            row.append("INF" if value == INF else str(value))
        output += cities[i] + "\t" + "\t".join(row) + "\n"

    output += "\nOptimal Tour:\n"
    output += " -> ".join(cities[i] for i in best_path)

    output += f"\n\nMinimum Cost: {best_cost}\n"

    output += "\nPath Verification:\n"

    for i in range(n):
        u = best_path[i]
        v = best_path[i + 1]
        output += f"{cities[u]} -> {cities[v]} : Cost = {cost[u][v]}\n"

    return output


demo = gr.Interface(
    fn=solve,
    inputs=[],
    outputs=gr.Textbox(lines=25, label="Output"),
    title="Travelling Salesman Problem (TSP)",
    description="Brute Force solution for a 5-City Travelling Salesman Problem."
)

demo.launch()