from coffee import Coffee

class Menu:

    def __init__(self):
        # initialize menu with coffee flavours
        self.__menu = [
            Coffee("espresso", {"water": 50, "milk": 0, "coffee": 18}, 1.5),
            Coffee("latte", {"water": 200, "milk": 150, "coffee": 24}, 2.5),
            Coffee("cappuccino", {"water": 250, "milk": 100, "coffee": 24}, 3.0)
        ]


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
        return tuple(self.__menu)


    def find_drink(self, order_name: str)->Coffee:
        """
            Get a coffee flavour from the menu.

            Args:
                    order_name (str): The name of the coffee to retrieve.
            Returns:
                    Coffee: The actual Coffee object which match the coffe name
                            being searched for, otherwise, None.
        """
        for coffee in self.__menu:
            if coffee.name == order_name.strip():
                return coffee

        return None
