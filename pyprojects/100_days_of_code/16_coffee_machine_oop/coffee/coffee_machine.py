from menu import Menu

class CoffeeMachine:

    def __init__(self):
        """ Initialize coffee machine. """

        # initialize coffee machine resources
        self.water = 300
        self.milk = 200
        self.coffee = 100
        self.money = 0.0

        # initialize coffee machine menu
        self.menu = Menu()


    def __str__(self):
        """ Generate a string representation (report) of the CoffeeMachine Object """

        return (f"Water: {self.water}ml\n"
                f"Milk: {self.milk}ml\n"
                f"Coffee: {self.coffee}g\n"
                f"Money: ${self.money}")
