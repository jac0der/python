"""
Ask a user for: full name, age, country and occupation.
Store each answer in a suitably named variable and
print a neatly formatted profile.

Example / expected behaviour:
Example: Name: Jordan Brown | Age: 27 | Country: Jamaica | Occupation: Technician.

@datetime:: December 18, 2026 4:54 am (UTC-5)
@author:: jac0der
"""

import pip_constants as const
from py_custom import jacexit, jaclog

logger = jaclog.configure("profile", "./profile.log")


def main() -> None:
    """Main function to start the Personal Information Profile Program."""
    try:
        logger.info("Starting the personal information profile program.")

    except (KeyboardInterrupt, EOFError):
        jacexit.exit_program(f"\n{const.EXIT_MESSAGE}", logger, 0)

    except Exception:
        logger.exception("Error occurred in main Coffee Machine function.")


if __name__ == "__main__":
    main()
