"""
Ask for the length and width of a rectangle.
Calculate and display its area and perimeter.

Convert both measurements to numbers.
Display answers with two decimal places.

@datetime:: December 19, 2026 1:48 am (UTC-5)
@author:: jac0der
"""

import rec_calc_consts as const
import rec_calc_error as cus_error
from py_custom import jacexit, jaclog

logger = jaclog.configure("rec_calc", "./rec_calc.log")


def get_value(prompt: str) -> int:
    """
    Get the value for either lenght or width.
    """
    if not isinstance(prompt, str):
        raise TypeError("Invalid Type for 'prompt': Expected a string value.")

    # if prompt is empty - invalid prompt
    if not prompt.strip():
        raise cus_error.RectangleCalculatorError("Invalid prompt.")

    logger.info("Getting %s from user.", prompt)

    while True:
        try:
            user_input: int = int(input(const.PROMPT_MESSAGE.format(prompt)))

            logger.info(const.USER_SUCCESSFUL_ENTRY_MESSAGE.format(user_input, prompt))
            return user_input

        except ValueError:
            logger.warning(const.INVALID_TYPE_WARNING.format(prompt))
            print(const.INVALID_TYPE_WARNING.format(prompt))


def main() -> None:
    """Main function to start the Rectangle Calculator Program."""

    try:
        logger.info("Starting the rectangle calculator program.")

        length: int = get_value("length")
        width: int = get_value("width")

    except TypeError:
        logger.exception("TypeError: ")

    except cus_error.RectangleCalculatorError:
        logger.exception("RectangleCalculatorError: ")

    except (KeyboardInterrupt, EOFError):
        jacexit.exit_program(f"\n{const.EXIT_MESSAGE}", logger, 0)

    except Exception:
        logger.exception("Error occurred in main rectangle calculator function.")


if __name__ == "__main__":
    main()
