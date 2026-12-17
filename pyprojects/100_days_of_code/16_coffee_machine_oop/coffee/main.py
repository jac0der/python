"""
OOP implementation of the coffee machine program.

@datetime:: December 09, 2026 2:05 am (UTC-5)
@author:: jac0der
"""

import art
import coffee_constants as const
import coffee_machine_error as cme
from coffee_machine import CoffeeMachine
from py_custom import jacexit, jaclog

logger = jaclog.configure("coffeeoop", "./coffeeoop.log")


def header() -> None:
    """
    Prints the program's header art.
    """
    logger.info("Printing header art.")
    print(art.header_art)


def get_user_input() -> str:
    """
    Get the order request from user.

    Returns:
            str: the request from user which may be either:
                - a coffee request
                - coffee machine report
                - turn off machine
    """
    logger.info("Getting user order input.")
    user_input: str = (
        input("\nWhat would you like? (espresso/latte/cappuccino) (off to quit): ")
        .strip()
        .lower()
    )

    logger.info("user order request is '%s'", user_input)

    return user_input


def main() -> None:
    """Main function to start the Coffee Machine Program."""
    try:
        logger.info("Starting the coffee machine program.")

        header()

        # initialize coffee machine and get menu items
        coffeemachine: CoffeeMachine = CoffeeMachine()
        # menu = coffeemachine.menu.menuitems

        while True:
            order_request = get_user_input()

            if order_request == const.EXIT_TRIGGER:
                jacexit.exit_program(const.EXIT_MESSAGE, logger, 0)

            elif order_request == const.REPORT_TRIGGER:
                print(coffeemachine)

            else:
                coffee = coffeemachine.menu.find_drink(order_request)

                if coffee is None:
                    print(f"Sorry, coffee '{order_request}' is not available.\n")
                    continue

                # found coffee so check resources
                has_sufficient_resources, insufficient_resources = (
                    coffeemachine.check_resources(coffee.ingredients)
                )

                if has_sufficient_resources:
                    logger.info("Resources are sufficient. Please insert coins.")

                    inserted_coins: dict[str, int] = coffeemachine.collect_coins()
                    logger.info("Inserted coins: %s", inserted_coins)

                    payment_total: float = coffeemachine.calculate_payment(
                        inserted_coins
                    )

                    is_payment_valid: bool = coffeemachine.validate_payment(
                        coffee.cost, payment_total
                    )

                    if is_payment_valid:
                        logger.info(
                            "Payment of %s successfully validated.", payment_total
                        )

                    else:
                        print("Sorry that's not enough money. Money refunded.")

                else:
                    for message in insufficient_resources:
                        print(message)

        # for coffee in menu:
        #     print(vars(coffee))

        # print(coffeemachine.menu.find_drink('latte'))
    except TypeError:
        logger.exception("TypeError: ")

    except cme.CoffeeMachineError:
        logger.exception("CoffeeMachineError: ")

    except (KeyboardInterrupt, EOFError):
        jacexit.exit_program(f"\n{const.EXIT_MESSAGE}", logger, 0)

    except Exception:
        logger.exception("Error occurred in main Coffee Machine function.")


if __name__ == "__main__":
    main()
