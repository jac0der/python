import logging

logger = logging.getLogger("coffeeoop.coffee")


class Coffee:
    def __init__(self, name: str, ingredients: dict[str, int], cost: float):
        logger.debug("Initializing coffee: %s", name)

        self.name = name
        self.ingredients = ingredients
        self.cost = cost

    def __str__(self):
        """Generate a string representation of the Coffee Object"""
        logger.info("Generate a string representation of the Coffee Object")
        return f"{self.name}: ${self.cost}"
