"""
    OOP implementation of the coffee machine program.

    @datetime:: December 09, 2026 2:05 am (UTC-5)
    @author:: jac0der
"""
from coffee_machine import CoffeeMachine
import coffee_constants as const
from py_custom import jaclog, jacexit

logger = jaclog.configure('coffeeoop', './coffeeoop.log')


def main()->None:
    """ Main function to start the Coffee Machine Program. """
    try:
        logger.info("Starting the coffee machine program.")

        # initialize coffee machine and get menu items
        coffeemachine: CoffeeMachine = CoffeeMachine()
        menu = coffeemachine.menu.menuitems


        # for coffee in menu:
        #      print(vars(coffee))

    except (KeyboardInterrupt, EOFError):
        jacexit.exit_program(f"\n{const.EXIT_MESSAGE}", logger, 0)

    except Exception as ex:
        logger.exception("Error occurred in main Coffee Machine function.")


if __name__ == "__main__":
    main()
