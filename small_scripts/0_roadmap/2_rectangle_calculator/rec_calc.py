"""
Ask for the length and width of a rectangle.
Calculate and display its area and perimeter.

Convert both measurements to numbers.
Display answers with two decimal places.

@datetime:: December 19, 2026 1:48 am (UTC-5)
@author:: jac0der
"""

import rec_calc_consts as const
from py_custom import jacexit, jaclog

logger = jaclog.configure("rec_calc", "./rec_calc.log")


def main() -> None:
    """Main function to start the Rectangle Calculator Program."""

    try:
        logger.info("Starting the rectangle calculator program.")

    except TypeError:
        logger.exception("TypeError: ")

    except (KeyboardInterrupt, EOFError):
        jacexit.exit_program(f"\n{const.EXIT_MESSAGE}", logger, 0)

    except Exception:
        logger.exception("Error occurred in main rectangle calculator function.")


if __name__ == "__main__":
    main()
