from Item import Item 

"""This class manages the data given in the file"""
class DataManager:
    def __init__(self, filepath):
        self.__items = {}
        self.__max_capacity = 0
        self.load_knapsack_data(filepath)

    @property
    def items(self):
        return self.__items
    
    @property
    def max_capacity(self):
        return self.__max_capacity
    
    def add_item(self, key, item):
        self.__items[key] = item

    def get_item(self, key):
        return self.__items.get(key, 0)

    def load_knapsack_data(self, filepath):
        with open(filepath, 'r', encoding='utf-8') as file:
            lines = file.readlines()
        
        # Extract capacity
        capacity_line = lines[0]
        capacity = int(capacity_line.split(':')[1].strip())
        self.__max_capacity = capacity

        # Extract (weight, value) pairs
        i = 0
        for line in lines[1:]: 
            weight_str, value_str = line.split(',')
            item = Item(i, int(weight_str), int(value_str))
            self.add_item(i, item)
            i += 1
