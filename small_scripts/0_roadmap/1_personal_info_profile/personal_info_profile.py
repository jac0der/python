"""
Ask a user for: full name, age, country and occupation.
Store each answer in a suitably named variable and
print a neatly formatted profile.

Example / expected behaviour:
Example: Name: Jordan Brown | Age: 27 | Country: Jamaica | Occupation: Technician.

@datetime:: December 18, 2026 4:54 am (UTC-5)
@author:: jac0der
"""

import personal_info_profile_error as cus_error
import pip_constants as const
from py_custom import jacexit, jaclog

logger = jaclog.configure("profile", "./profile.log")


def get_age() -> int:
    """
    Get the age of user.

    Args:
            prompt_age (str): The age string to ask user for age.
    Returns:
            int: The age of the user.
    Raises:
            TypeError: If an invalid argument type is provided.
            PersonalInformationProfileError:If an invalid prompt value is passed.
            ValuError: If an invalid type was entered for age value.
    """
    """
    if not isinstance(prompt_age, str):
        raise TypeError("Invalid Type for 'prompt': Expected a string value.")

    # if prompt is empty - invalid prompt
    if not prompt_age:
        raise cus_error.PersonalInformationProfileError("Invalid age prompt.")
    """
    logger.info("Getting age.")

    age_text = "age"

    while True:
        age_str: str = get_user_input(age_text)

        try:
            age: int = int(age_str)

            logger.info(const.USER_ENTRY_MESSAGE.format(age, age_text))

            if age <= 0:
                logger.warning(const.AGE_NON_NEGATIVE_WARNING)
                print(const.AGE_NON_NEGATIVE_WARNING)
                continue

            logger.info(f"Users age is: {age}")
            return age
        except ValueError:
            logger.warning(const.AGE_INVALID_TYPE_WARNING)
            print(const.AGE_INVALID_TYPE_WARNING)


def get_user_input(prompt_value: str) -> str:
    """
    Get the user's input.

    Args:
            prompt (str): The specific thing user is being asked for.

    Returns:
            str: User's answer to all prompts.

    Raises:
            TypeError: If an invalid argument type is provided.
            PersonalInformationProfileError:If an invalid prompt value is passed.
            ValuError: If an invalid type was entered for age.
    """
    if not isinstance(prompt_value, str):
        raise TypeError("Invalid Type for 'prompt': Expected a string value.")

    # if prompt is empty - invalid prompt
    if not prompt_value.strip():
        raise cus_error.PersonalInformationProfileError("Invalid prompt.")

    logger.info(f"Getting user input for {prompt_value}")

    user_input: str = input(const.PROMPT_QUESTION.format(prompt_value)).strip()
    logger.info(const.USER_ENTRY_MESSAGE.format(user_input, prompt_value))

    return user_input


def main() -> None:
    """Main function to start the Personal Information Profile Program."""
    try:
        logger.info("Starting the personal information profile program.")

        name: str = get_user_input("name")
        age: int = get_age("age")
        country: str = get_user_input("country")
        occupation: str = get_user_input("occupation")

        print(
            f"\nName: {name}",
            f"Age: {age}",
            f"Country: {country}",
            f"Occupation: {occupation}",
            sep=" | ",
        )
        print()

    except TypeError:
        logger.exception("TypeError: ")

    except cus_error.PersonalInformationProfileError:
        logger.exception("PersonalInformationProfileError: ")

    except (KeyboardInterrupt, EOFError):
        jacexit.exit_program(f"\n{const.EXIT_MESSAGE}", logger, 0)

    except Exception:
        logger.exception(
            "Error occurred in main Personal Information Profile function."
        )


if __name__ == "__main__":
    main()
