from DataManager import DataManager
from SolutionManager import SolutionManager
from Solution import Solution 
from PopulationManager import PopulationManager


def main():
    # Managers
    dm = DataManager("data/data_knapsack01.txt")
    sm = SolutionManager(dm)
    pm = PopulationManager(sm)

    # Configuration
    max_iter = 500
    best_solution = pm.select_best_n(1, pm.population)[0]
    best_solution_count = 0
    unchanged_limit = 20

    # Main algorithm loop
    for i in range(max_iter):
        pm.make_new_generation()
        new_best_solution = pm.select_best_n(1, pm.population)[0]
        if best_solution.total_value == new_best_solution.total_value and best_solution.total_weight == new_best_solution.total_weight:
            best_solution_count += 1
        else:
            best_solution_count = 0
            best_solution = new_best_solution

        if best_solution_count >= unchanged_limit:
            break

    print(f"Best solution: {best_solution}")

if __name__ == "__main__":
    main()