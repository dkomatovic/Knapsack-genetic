import Solution
import SolutionManager
import DataManager
import random

class PopulationManager:
    def __init__(self, solution_manager:SolutionManager, population_count=100, mutation_rate=0.05, elitism = 2):
        self.__solution_manager = solution_manager
        self.__population_count = population_count
        self.__mutation_rate = mutation_rate
        self.__population = []
        self.__elitism = elitism
        self.create_first_generation()

    @property
    def population(self):
        return self.__population
    
    """This method selects two parent solutions from the population using the roulette selection"""
    def select_parents(self):
        scores = []
        for individual in self.population:
            scores.append((individual.total_value * random.uniform(0,1), individual))
        
        scores.sort(reverse=True)
        first_parent = scores[0][1]
        second_parent = scores[1][1]
        return first_parent, second_parent


    def create_first_generation(self):
        for i in range(self.__population_count):
            solution = self.__solution_manager.create_random_solution()
            self.__population.append(solution)
        
    def sort_population(self, population):
        scores = []
        for individual in population:
            scores.append(individual)
        scores.sort(reverse=True)
        return scores

    def select_best_n(self, n, population):
       scores = self.sort_population(population)
       best_n = scores[:n]
       return best_n

    def crossover(self):
        new_population = []
        for i in range(int(self.__population_count/2)):
            first_parent, second_parent = self.select_parents()
            first_child_solution, second_child_solution = self.__solution_manager.crossover_solutions(first_parent, second_parent)
            new_population.append(first_child_solution)
            new_population.append(second_child_solution)
        return new_population

    def mutate_population(self, new_population):
        for i in range(self.__population_count):
            num = random.random()
            if num < self.__mutation_rate:
                new_population[i] = self.__solution_manager.mutate_solution(new_population[i])
            
        return new_population
    
    """This method implements elitism by deciding if and how many solutions from
    the previous generation will remain in the next"""
    def compare_best_n(self, new_population):
        best_new_solution = self.select_best_n(1, new_population)[0]
        best_old_solutions = self.select_best_n(self.__elitism, self.__population)
        acceptable_old_solutions = []
        for solution in best_old_solutions:
            if solution.total_value > best_new_solution.total_value:
                acceptable_old_solutions.append(solution)

        return acceptable_old_solutions
    
    def make_new_generation(self): 
        new_population = self.crossover()
        new_population = self.mutate_population(new_population)
        
        acceptable_old_solutions = self.compare_best_n(new_population)
        n = len(acceptable_old_solutions)
        new_population = new_population[:self.__population_count-n]

        if n > 0:
            new_population.extend(acceptable_old_solutions)
        
        self.__population = new_population
