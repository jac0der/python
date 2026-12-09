class CoffeeMachine:

    def __init__(self):
        """
            Initialize coffee machine.
        """
        self.water = 300
        self.milk = 200
        self.coffee = 100
        self.money = 0.0


    def __str__(self):
        """
            Print report of coffee machine.
        """
        return (f"Water: {self.water}ml\n"
                f"Milk: {self.milk}ml\n"
                f"Coffee: {self.coffee}g\n"
                f"Money: ${self.money}")
