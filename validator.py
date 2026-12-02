# Import sys
import sys

# Define allowed grid sizes
MIN_GRID_SIZE = 3
MAX_GRID_SIZE = 9


def parse_arguments():
    """Get grid size and cheat mode from user."""

    try:
        grid_input = input(
            f"Enter grid size ({MIN_GRID_SIZE}x{MIN_GRID_SIZE} "
            f"to {MAX_GRID_SIZE}x{MAX_GRID_SIZE}): "
        ).lower().strip()

        if grid_input.count("x") != 1:
            print("ERROR: Invalid grid format. Use NxN.")
            sys.exit(1)

        rows, columns = map(int, grid_input.split("x"))

        if rows != columns:
            print("ERROR: Only square grids allowed.")
            sys.exit(1)

        if not MIN_GRID_SIZE <= rows <= MAX_GRID_SIZE:
            print(
                f"ERROR: Grid size must be between "
                f"{MIN_GRID_SIZE}x{MIN_GRID_SIZE} and "
                f"{MAX_GRID_SIZE}x{MAX_GRID_SIZE}."
            )
            sys.exit(1)

        cheat_input = input("Enable cheat mode? (y/n): ").lower().strip()
        cheat_mode = cheat_input == "y"

        return rows, cheat_mode

    except ValueError:
        print("ERROR: Invalid grid format. Use NxN.")
        sys.exit(1)