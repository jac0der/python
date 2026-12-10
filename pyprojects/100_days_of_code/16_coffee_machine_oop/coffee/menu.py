import logging
from coffee import Coffee
import coffee_machine_error as cme

logger = logging.getLogger("coffeeoop.menu")


class Menu:

    def __init__(self):
        logger.info("Initializing coffee menu.")

        # initialize menu with coffee flavours
        self.__menu = [
            Coffee("espresso", {"water": 50, "milk": 0, "coffee": 18}, 1.5),
            Coffee("latte", {"water": 200, "milk": 150, "coffee": 24}, 2.5),
            Coffee("cappuccino", {"water": 250, "milk": 100, "coffee": 24}, 3.0)
        ]

        logger.info("Coffee menu initialized with %d items.", len(self.__menu))


    # @property decorator allows you to access a
    # method as though it were an attribute, without
    # having to call it using parentheses.
    @property
    def menuitems(self)->tuple:
        """
            Return the menu items.

            Returns:
                    tuple: Tuple view of the list of menu items.
        """
        logger.info('Getting coffee menu items.')
        return tuple(self.__menu)


    def find_drink(self, order_name: str) -> Coffee | None:
        """
            Get a coffee flavour from the menu.

            Args:
                    order_name (str): The name of the coffee to retrieve.
            Returns:
                    Coffee | None: The matching Coffee object, or None
                                    if no matching coffee is found.
            Raises:
                TypeError: If order_name is not a string.
                CoffeeMachineError: If order_name is empty.
        """
        if not isinstance(order_name, str):
            raise TypeError("Invalid Type for 'order_name': Expected a string value.")

        order_name = order_name.strip()

        if not order_name:
            raise cme.CoffeeMachineError("Invalid Input: 'order_name' cannot be empty.")

        logger.info("Searching for coffee flavour '%s'.", order_name)

        for coffee in self.__menu:

            if coffee.name.casefold() == order_name.casefold():
                logger.info("Found coffee '%s' on the menu.", coffee.name)
                return coffee

        logger.warning("Coffee flavour '%s' was not found.", order_name)
        return None
