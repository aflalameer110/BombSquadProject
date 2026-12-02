# Imports random module
import random

BOMB_PERCENTAGE = 0.30


def generate_bombs(size):
    """Generate a random set of bomb locations for game grid"""

    # Calculate total number of cells in the grid
    total_cells = size ** 2

    # Calculate number of bombs
    bomb_count = int(total_cells * BOMB_PERCENTAGE)

    # Generate unique random bomb locations
    bombs = set(random.sample(range(1, total_cells + 1), bomb_count))

    return bombs
