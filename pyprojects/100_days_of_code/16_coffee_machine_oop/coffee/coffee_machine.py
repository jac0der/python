import logging
from menu import Menu
import coffee_machine_error as cme

logger = logging.getLogger("coffeeoop.coffee_machine")


class CoffeeMachine:

    def __init__(self):
        """ Initialize coffee machine. """
        logger.info("Initializing coffee machine.")

        # initialize coffee machine resources
        self.__resources: dict[str, int] = {
            "water": 300,
            "milk": 200,
            "coffee": 100
        }

        self.__money = 0.0

        self.__coins: dict[str, float] ={
            'quarters': 0.25,
            'dimes': 0.10,
            'nickles': 0.05,
            'pennies':0.01
        }

        # initialize coffee machine menu
        self.menu = Menu()

        logger.info("Coffee machine initialized successfully.")


    def check_resources(self, ingredients:dict[str, int])->tuple[bool, list[str]]:
        """
            Check whether the coffee machine has sufficient resources
            to prepare the requested coffee.

            Args:
                ingredients: Ingredients required for the coffee.

            Returns:
                tuple[bool, list[str]]: Whether sufficient resources
                are available and any insufficient resource messages.
        """
        logger.info('Checking coffee machine resources.')

        insufficient_resources: list[str] = []

        for ingredient, amount in ingredients.items():

            if ingredient not in self.__resources:
                raise cme.CoffeeMachineError(f"Unknown ingredient: {ingredient}")

            if amount > self.__resources[ingredient]:
                insufficient_resources.append(f"Sorry, there is not enough {ingredient}.")

                logger.warning("Insufficient %s.", ingredient)

        has_sufficient_resource = not insufficient_resources

        return (has_sufficient_resource, insufficient_resources)


    def process_payment(self, coffee_cost:float)->True:
        """
            Accept the coins from customer used to pay for the selected coffee drink.

            Args:
                    coffee_cost (float): The cost to make the selected coffee.

            Returns:
                    True if enough coins were inserted for coffee purchase, otherwise, false.
        """
        logger.info('Processing order payment.')
        print("Please insert coins.\n")
        print(coffee_cost)


    def __str__(self):
        """ Generate a string representation (report) of the CoffeeMachine Object """
        logger.info('Generating CoffeeMachine report')

        return (f"Water: {self.__resources["water"]}ml\n"
                f"Milk: {self.__resources["milk"]}ml\n"
                f"Coffee: {self.__resources["coffee"]}g\n"
                f"Money: ${self.__money}\n")
