import logging
import operator

import coffee_machine_error as cme
from coffee import Coffee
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

    def collect_coins(self) -> dict[str, int]:
        """
        Ask the customer for the coins to pay for the coffee.

        Returns:
                dict[str, int]: A dictionary mapping coin denominations
                                        to their inserted quantities.
        """
        logger.info("Collecting coins from customer.")

        customer_coins: dict[str, int] = {}

        print("Please insert coins.")

        for coin in self.__coins:
            while True:
                try:
                    logger.debug("Getting coin amount for %s.", coin)

                    inserted_coin = int(input(f"How many {coin}?: ").strip())
                    logger.info(f"{coin} amount inserted: {inserted_coin}")

                    if inserted_coin < 0:
                        logger.warning(
                            "Negative coin quantity entered for %s: %d",
                            coin,
                            inserted_coin,
                        )
                        print("Coin quantity cannot be negative.")
                        continue

                    customer_coins[coin] = inserted_coin

                    logger.debug(
                        "%s amount inserted: %d",
                        coin,
                        inserted_coin,
                    )

                    break

                except ValueError as ex:
                    logger.warning(
                        "Invalid coin quantity for %s: %s",
                        coin,
                        ex,
                    )

                    print("Please enter a valid whole number.")

        logger.info("Coin collection completed.")
        return customer_coins

    def calculate_payment(self, inserted_coins: dict[str, int]) -> float:
        """
        Calculate the total monetary value of the customer's
            inserted coins.

            Args:
                inserted_coins (dict[str, int]): A dictionary mapping
                    coin denominations to their inserted quantities.

            Returns:
                float: The total monetary value of the inserted coins.

            Raises:
                TypeError: If an invalid argument type is provided.
                CoffeeMachineError: If an unsupported coin or negative
                    coin quantity is provided.
        """
        logger.info("Calculating payment from inserted coins.")

        if not isinstance(inserted_coins, dict):
            raise TypeError(
                "Invalid Type for 'inserted_coins': Expected a dictionary value."
            )

        payment: float = 0.0
        for coin, amount in inserted_coins.items():
            if coin not in self.__coins:
                raise cme.CoffeeMachineError(f"Unsupported coin denomination: {coin}.")

            if not isinstance(amount, int) or isinstance(amount, bool):
                raise TypeError(
                    f"Invalid quantity type for {coin}: Expected an integer."
                )

            if amount < 0:
                raise cme.CoffeeMachineError(
                    f"Coin quantity for {coin} cannot be negative."
                )

            payment += amount * self.__coins[coin]

        payment = round(payment, 2)

        logger.info("Total payment calculated: $%.2f", payment)

        return payment

    def _validate_payment(self, coffee_cost: float, total_payment: float) -> bool:
        """
        Evaluate whether or not payment entered by customer is sufficient to purchase coffee.

        Args:
                coffee_cost (float): The cost to make the selected coffee.
                total_payment (float): Total monetary amount from coins inserted
                                       by customer.

        Returns:
                True if total payment covers cost of coffee, otherwise, false.

        Raises:
                TypeError: If an invalid argument type is provided.
                CoffeeMachineError: If a negative coffee_cost or total_payment is provided.
        """
        logger.info("Validating order payment.")

        if not isinstance(coffee_cost, float):
            raise TypeError("Invalid Type for 'coffee_cost': Expected a float value.")

        if coffee_cost < 0:
            raise cme.CoffeeMachineError(
                f"Invalid coffee cost of: {coffee_cost}. Coffee cost cannot be negative."
            )

        if not isinstance(total_payment, float):
            raise TypeError("Invalid Type for 'total_payment': Expected a float value.")

        if total_payment < 0:
            raise cme.CoffeeMachineError(
                f"Invalid total payment of: {total_payment}. Total payment cannot be negative."
            )

        return total_payment >= coffee_cost

    def process_payment(
        self, coffee_cost: float, total_payment: float
    ) -> tuple[bool, float]:
        """
        Process the payment for coffee.

        Args:
                coffee_cost (float): The cost to make the selected coffee.
                total_payment (float): Total monetary amount from coins inserted
                                       by customer.

        Returns:
                tuple[bool, float]: A tuple containing the payment status
                and the change owed to the customer. If the payment
                is unsuccessful, returns (False, 0.0).

        Raises:
                TypeError: If an invalid argument type is provided.
                CoffeeMachineError: If a negative coffee_cost or total_payment is provided.
        """
        logger.info("Processing order payment.")

        if not self._validate_payment(coffee_cost, total_payment):
            print("Insufficient payment. Payment rejected.")
            logger.info("Insufficient payment. Payment rejected.")

            return False, 0.0

        logger.info(
            "Payment of $%.2f successfully validated.",
            total_payment,
        )

        change = round(total_payment - coffee_cost, 2)
        self.__money = round(self.__money + coffee_cost, 2)

        logger.info("Payment successfully processed.")
        logger.debug("Change owed: $%.2f", change)

        return (True, change)

    def make_coffee(self, coffee: Coffee) -> None:
        """
        Prepare the selected coffee and deduct its ingredients
            from the coffee machine's available resources.

        Args:
            coffee (Coffee): The coffee to prepare.

        Raises:
            TypeError: If an invalid argument type is provided.
            CoffeeMachineError: If the required resources cannot
                be deducted.
        """
        if not isinstance(coffee, Coffee):
            raise TypeError("Invalid Type for 'coffee': Expected a Coffee object.")

        logger.info("Preparing %s.", coffee.name)

        self.__manage_resources(coffee.ingredients, unstock=True)

        logger.info("%s successfully prepared.", coffee.name)
        print(f"Here is your {coffee.name}. Enjoy!")

    # * makes every parameter following it a keyword-only parameter.
    def __manage_resources(
        self, ingredients: dict[str, int], *, unstock: bool = True
    ) -> None:
        """
        Add or deduct ingredients from the coffee machine's resources.

        Args:
            ingredients (dict[str, int]): Ingredient names and quantities
                to add or deduct.
            unstock (bool): True to deduct resources, False to add them.

        Raises:
            TypeError: If an invalid argument type is provided.
            CoffeeMachineError: If an unsupported ingredient, negative
                quantity or insufficient resource is encountered.
        """
        logger.info("Managing coffee machine resources.")

        if not isinstance(ingredients, dict):
            raise TypeError("Invalid Type for 'ingredients': Expected a dictionary.")

        if not isinstance(unstock, bool):
            raise TypeError(
                "Invalid Type for 'unstock': Expected a dictionary Boolean."
            )

        # Phase 1: Validate all ingredients.
        # print(int(True))   # 1
        # print(int(False))  # 0
        """
            Suppose someone passes the following ingredients to _manage_resources():
            ingredients = {
                "water": True,
                "milk": False,
                "coffee": 20,
            }
        """
        for ingredient, amount in ingredients.items():
            if ingredient not in self.__resources:
                raise cme.CoffeeMachineError(f"Unknown ingredient: {ingredient}")

            # in Python, bool is a subclass of int.
            if not isinstance(amount, int) or isinstance(amount, bool):
                raise TypeError(
                    f"Invalid quantity type for '{ingredient}': Expected an integer."
                )

            if amount < 0:
                raise cme.CoffeeMachineError(
                    f"Quantity for '{ingredient}' cannot be negative."
                )

            if unstock and amount > self.__resources[ingredient]:
                raise cme.CoffeeMachineError(f"Insufficient resource: {ingredient}.")

        # Phase 2: Modify resources after successful validation.
        resource_operation = operator.sub if unstock else operator.add

        for ingredient, amount in ingredients.items():
            self.__resources[ingredient] = resource_operation(
                self.__resources[ingredient], amount
            )

            logger.debug(
                "Updated %s resource quantity: %d",
                ingredient,
                self.__resources[ingredient],
            )

        logger.info("Coffee machine resources successfully updated.")

    def restock(self, ingredients: dict[str, int]) -> None:
        """
        Replenish the coffee machine's ingredients.

        Args:
            ingredients (dict[str, int]): Ingredient names and quantities
                to add.
        """
        logger.info("Restocking coffee machine.")

        self.__manage_resources(ingredients, unstock=False)

    def __str__(self):
        """Generate a string representation (report) of the CoffeeMachine Object"""
        logger.info("Generating CoffeeMachine report")

        return (
            f"Water: {self.__resources['water']}ml\n"
            f"Milk: {self.__resources['milk']}ml\n"
            f"Coffee: {self.__resources['coffee']}g\n"
            f"Money: ${self.__money}\n"
        )
