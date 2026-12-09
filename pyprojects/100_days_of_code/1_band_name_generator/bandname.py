'''
    Create a simple program to generate the possible name of
    a band based on user inputs to questions.

    @datetime:: September 17, 2024 9:00 am (UTC-5)
    @author:: jacoder
'''
import bandname_art
from py_custom import jaclog, jacexit

logger = jaclog.configure('bandname', './bandname.log')


def generate_band_name()->str:
    '''
        Function to get two user inputs then concatenate
        inputs to form possible name of band.

        Args:
                none

        Returns:
                str: formulated name of band.
    '''
    logger.info('Generating the band name from user inputs.')

    city = input("What's the name of the city you grew up in?\n")
    logger.info(f'city entered: {city}')

    pet = input("What's your pets's name?\n")
    logger.info(f'pet name entered: {pet}')

    band_name = f"Your band name could be {city + ' ' + pet}"
    logger.info(f'The band name is: {band_name}')

    return band_name


def greeting()->str:
    """
        Generate the welcome header art for the band name generator program.

        Args:
                none

        Returns:
                str: the art for the band name title.
    """
    logger.info('printing band name header art')
    print(bandname_art.band_name)
    print('Welcome to the Band Name Generator.')


def main()->None:
    """ Main function to start the Band Name Generator program. """
    try:
        logger.info('Starting Band Name Generator Program.')
        greeting()
        print(generate_band_name())

    except (KeyboardInterrupt, EOFError):
        jacexit.exit_program("\n"+ 'Goodbye! User terminated program.', logger, 0)
        logger.info("\n"+ 'Goodbye! User terminated program.', logger, 0)

    except Exception as ex:
        print(f"Error occurred in main bandname function.\n{ex}")
        logger.exception(f"Error occurred in main bandname function.\n{ex}")


if __name__ == "__main__":
    main()
