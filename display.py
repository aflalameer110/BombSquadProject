# Import tabulate for formatted table output
from tabulate import tabulate


def create_grid(size, bombs, cheat):
    """Create a number grid and show bombs in cheat mode."""

    # Create an empty list the grid rows
    grid = []
    # Start numbering the cells from 1
    cell_number = 1
    # Create each row of grid
    for _ in range(size):
        row = []
        for _ in range(size):
            cell = " " if cheat and cell_number in bombs else str(cell_number)
            row.append(cell)
            cell_number += 1
        grid.append(row)
    return grid


def display_grid(grid):
    """Display  game grid in a format table."""

    # Display grid using grid table format
    print(tabulate(grid, tablefmt="grid"))
