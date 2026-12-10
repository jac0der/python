class Coffee:

    def __init__(self, name:str, ingredients:dict[str, int], cost:float):
        self.name = name
        self.ingredients = ingredients
        self.cost = cost


    def __str__(self):
        """ Generate a string representation of the Coffee Object """
        return f"{self.name}: ${self.cost}"
