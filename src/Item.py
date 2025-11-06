class Item:
    def __init__(self, index, weight, value):
        self.__index = index
        self.__value = value
        self.__weight = weight

    @property
    def index(self):
        return self.__index

    @property
    def value(self):
        return self.__value
    
    @property 
    def weight(self):
        return self.__weight
    
    def __str__(self):
        return f"index: {self.index}, weight: {self.weight}, value: {self.value}"