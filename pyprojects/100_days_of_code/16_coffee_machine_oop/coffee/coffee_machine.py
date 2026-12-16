import logging
from cmath import log

import coffee_machine_error as cme
from menu import Menu

logger = logging.getLogger("coffeeoop.coffee_machine")


class CoffeeMachine:
    def __init__(self):
        """Initialize coffee machine."""
        logger.info("Initializing coffee machine.")

        # initialize coffee machine resources
        self.__resources: dict[str, int] = {"water": 300, "milk": 200, "coffee": 100}

        self.__money = 0.0

        self.__coins: dict[str, float] = {
            "quarters": 0.25,
            "dimes": 0.10,
            "nickles": 0.05,
            "pennies": 0.01,
        }

        # initialize coffee machine menu
        self.menu = Menu()

        logger.info("Coffee machine initialized successfully.")

    def check_resources(self, ingredients: dict[str, int]) -> tuple[bool, list[str]]:
        """
        Check whether the coffee machine has sufficient resources
        to prepare the requested coffee.

        Args:
            ingredients: Ingredients required for the coffee.

        Returns:
            tuple[bool, list[str]]: Whether sufficient resources
            are available and any insufficient resource messages.
        """
        logger.info("Checking coffee machine resources.")

        insufficient_resources: list[str] = []

        for ingredient, amount in ingredients.items():
            if ingredient not in self.__resources:
                raise cme.CoffeeMachineError(f"Unknown ingredient: {ingredient}")

            if amount > self.__resources[ingredient]:
                insufficient_resources.append(
                    f"Sorry, there is not enough {ingredient}."
                )

                logger.warning("Insufficient %s.", ingredient)

        has_sufficient_resource = not insufficient_resources

        return (has_sufficient_resource, insufficient_resources)

    def process_payment(self, coffee_cost: float) -> True:
        """
        Accept the coins from customer used to pay for the selected coffee drink.

        Args:
                coffee_cost (float): The cost to make the selected coffee.

        Returns:
                True if enough coins were inserted for coffee purchase, otherwise, false.
        """
        logger.info("Processing order payment.")

        if not isinstance(coffee_cost, float):
            raise TypeError("Invalid Type for 'coffee_cost': Expected a float value.")

        if coffee_cost <= 0:
            raise cme.CoffeeMachineError(
                f"Invalid coffee cost of: {coffee_cost}. Cost must be more than $0."
            )

        return True

    def collect_coins(self) -> dict[str, int]:
        """
        Ask the customer for the coins to pay for the coffee.

        Returns:
                dict[str, int]: dictionary storing each coin entered and the amount.
        """
        logger.info("Collecting coins from customer.")
        customer_coins = {}

        print("Please insert coins.")

        for coin in self.__coins:
            while True:
                try:
                    logger.info(f"Getting coin amount for {coin}.")

                    inserted_coin = int(input(f"How many {coin}?: ").strip())
                    logger.info(f"{coin} amount inserted: {inserted_coin}")

                    if inserted_coin <= 0:
                        logger.warning(
                            f"Invalid entry for {coin}. Please enter a positive interger value. \n"
                        )
                        print(
                            f"Invalid entry for {coin}. Please enter a positive interger value. \n"
                        )
                        continue

                    customer_coins[coin] = inserted_coin
                    break

                except ValueError as ex:
                    logger.warning(
                        f"Invalid entry for {coin}. Please enter an interger value. \n {ex}"
                    )
                    print(
                        f"Invalid entry for {coin}. Please enter an interger value. \n {ex}"
                    )

        return customer_coins

    def calculate_payment(self, inserted_coins: dict[str, int]) -> float:
        """
        Calculate the total value amount from the customer's inserted coins.

        Args:
            inserted_coins (dict[str, int]): The dictionary mapping the inserted coins and
                                             amount entered.

        Returns:
                int: the total value amount from the coins entered.
        """
        logger.info("Calculating payment from inserted coins.")

        if not isinstance(inserted_coins, dict):
            raise TypeError(
                "Invalid Type for 'inserted_coins': Expected a dictionary value."
            )

        payment: float = 0.0
        for coin, amount in inserted_coins.items():
            payment = payment + (amount * self.__coins[coin])

        return payment

    def __str__(self):
        """Generate a string representation (report) of the CoffeeMachine Object"""
        logger.info("Generating CoffeeMachine report")

        return (
            f"Water: {self.__resources['water']}ml\n"
            f"Milk: {self.__resources['milk']}ml\n"
            f"Coffee: {self.__resources['coffee']}g\n"
            f"Money: ${self.__money}\n"
        )
