"""
    OOP implementation of the coffee machine program.

    @datetime:: December 09, 2026 2:05 am (UTC-5)
    @author:: jac0der
"""
from coffee_machine import CoffeeMachine
import coffee_constants as const
from py_custom import jaclog, jacexit
import coffee_machine_error as cme
import art

logger = jaclog.configure('coffeeoop', './coffeeoop.log')


def header()->None:
    """
        Prints the program's header art.
    """
    logger.info('Printing header art.')
    print(art.header_art)


def get_user_input()->str:
    """
        Get the order request from user.

        Returns:
                str: the request from user which may be either:
                    - a coffee request
                    - coffee machine report
                    - turn off machine
    """
    logger.info('Getting user order input.')
    user_input:str = input('What would you like? (espresso/latte/cappuccino) (off to quit): ').strip().lower()

    logger.info("user order request is '%s'", user_input)

    return user_input


def main()->None:
    """ Main function to start the Coffee Machine Program. """
    try:
        logger.info("Starting the coffee machine program.")

        header()

        # initialize coffee machine and get menu items
        coffeemachine: CoffeeMachine = CoffeeMachine()
        menu = coffeemachine.menu.menuitems

        while True:
            order_request = get_user_input()

            if order_request == const.EXIT_TRIGGER:
                jacexit.exit_program(const.EXIT_MESSAGE, logger, 0)
        # for coffee in menu:
        #     print(vars(coffee))

        # print(coffeemachine.menu.find_drink('latte'))
    except TypeError as ex:
        logger.exception(f"TypeError: {ex}")

    except cme.CoffeeMachineError as ex:
        logger.exception(f"CoffeeMachineError: {ex}")

    except (KeyboardInterrupt, EOFError):
        jacexit.exit_program(f"\n{const.EXIT_MESSAGE}", logger, 0)

    except Exception as ex:
        logger.exception("Error occurred in main Coffee Machine function.")


if __name__ == "__main__":
    main()
