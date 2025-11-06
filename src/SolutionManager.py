import random
from DataManager import DataManager
from Solution import Solution 

"""This class manages all operations done on a single solution"""
class SolutionManager:
    def __init__(self, data_manager:DataManager):
        self.__data_manager = data_manager
        self.__solution_len = len(data_manager.items)

    @property
    def data_manager(self):
        return self.__data_manager   

    def evaluate(self, solution:Solution):
        total_value = 0
        total_weight = 0
        for i, gene in enumerate(solution.genes):
            if gene == 1:
                item = self.data_manager.get_item(i)
                total_value += item.value
                total_weight += item.weight
        
        if total_weight > self.data_manager.max_capacity:
            total_value = float('-inf')
        solution.total_value = total_value 
        solution.total_weight = total_weight

    def create_random_solution(self):
        genes = [random.randint(0, 1) for _ in range(self.__solution_len)]
        solution = Solution(genes)
        self.evaluate(solution)
        return solution

    def mutate_solution(self, solution:Solution):
        for i in range(self.__solution_len):
            num = random.random()
            if num < 0.05:
                solution.change_gene(i)
                
        self.evaluate(solution)
        return solution 

    """This method does a single point crossover on two parent solutions, producing two child solutions"""
    def crossover_solutions(self, first_solution:Solution, second_solution:Solution):
        position = random.randint(1, self.__solution_len - 1)
        first_child_genes = first_solution.genes[:position] + second_solution.genes[position:] 
        second_child_genes = second_solution.genes[:position] + first_solution.genes[position:]
        
        first_child_solution = Solution(first_child_genes)
        self.evaluate(first_child_solution)
        second_child_solution = Solution(second_child_genes)
        self.evaluate(second_child_solution)
        
        return first_child_solution, second_child_solution