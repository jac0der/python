import logging
from menu import Menu

logger = logging.getLogger("coffeeoop.coffee_machine")


class CoffeeMachine:

    def __init__(self):
        """ Initialize coffee machine. """
        logger.info("Initializing coffee machine.")

        # initialize coffee machine resources
        self.water = 300
        self.milk = 200
        self.coffee = 100
        self.money = 0.0

        # initialize coffee machine menu
        self.menu = Menu()

        logger.info("Coffee machine initialized successfully.")


    def __str__(self):
        """ Generate a string representation (report) of the CoffeeMachine Object """
        logger.info('Generating CoffeeMachine report')

        return (f"Water: {self.water}ml\n"
                f"Milk: {self.milk}ml\n"
                f"Coffee: {self.coffee}g\n"
                f"Money: ${self.money}")
