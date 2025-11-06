from Item import Item

class Solution:
    def __init__(self, genes):
        self.__genes = genes
        self.__total_value = 0
        self.__total_weight = 0

    @property
    def genes(self):
        return self.__genes
    
    def change_gene(self, gene_index):
        if gene_index >= len(self.genes) or gene_index < 0:
            raise IndexError("Gene index out of bounds")
        
        if self.genes[gene_index] == 0:
            self.genes[gene_index] = 1
        else:
            self.genes[gene_index] = 0
    
    @property
    def total_value(self):
        return self.__total_value
    
    @total_value.setter
    def total_value(self, value):
        self.__total_value = value
    
    @property
    def total_weight(self):
        return self.__total_weight
    
    @total_weight.setter
    def total_weight(self, weight):
        self.__total_weight = weight
    
    def __lt__(self, other):
        return self.total_value < other.total_value
    
    def __gt__(self, other):
        return self.total_value > other.total_value
    
    def __eq__(self, other):
        return self.total_value == other.total_value
    def __str__(self):
        return f"Solution(value={self.total_value}, weight={self.total_weight}, genes={self.genes})"
