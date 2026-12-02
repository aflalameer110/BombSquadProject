import sys
from bombs import generate_bombs
from display import create_grid, display_grid
from logger import save_log
from player import evaluate, get_choices
from validator import parse_arguments


TOTAL_ATTEMPTS = 3

def main():
    """Run Bomb Squad game."""

    size, cheat = parse_arguments()

    # Generate bomb locations
    bombs = generate_bombs(size)

    # Create and display game grid
    grid = create_grid(size, bombs, cheat)
    display_grid(grid)

    # Get player's guesses
    guesses = get_choices(size, TOTAL_ATTEMPTS)

    # Evaluate player's guesses
    results, success = evaluate(guesses, bombs)

    # Display results
    print("\n--- Results ---")
    for item in results:
        print(item)

    print(f"\nSuccessful Attempts: {success} of {TOTAL_ATTEMPTS}")

    # Save game results to log file
    save_log(size, bombs, results, success, TOTAL_ATTEMPTS, cheat)
if __name__ == "__main__":
    main()