"""
    OOP implementation of the coffee machine program.

    @datetime:: December 09, 2026 2:05 am (UTC-5)
    @author:: jac0der
"""
import coffee_oop_constants as const
from py_custom import jaclog, jacexit

logger = jaclog.configure('coffeeoop', './coffeeoop.log')


def main()->None:
    """ Main function to start the Coffee Machine Program. """
    try:
        logger.info("Starting the coffee machine program.")


    except (KeyboardInterrupt, EOFError):
        jacexit.exit_program(f"\n{const.EXIT_MESSAGE}", logger, 0)

    except Exception:
        logger.exception("Error occurred in main Coffee Machine function.")


if __name__ == "__main__":
    main()
