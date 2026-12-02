def get_choices(size, total_attempts):
    """Collect three valid and unique cell choices from player."""

    # Create a list player's guesses
    guesses = []
    # Calculate maximum valid cell number
    maximum = size ** 2
    # Continue until three valid guesses are entered
    while len(guesses) < total_attempts:

        try:
            value = int(
                input(
                    f"Type a cell location "
                    f"{len(guesses) + 1} "
                    f"of {total_attempts} : "
                )
            )

            # Check whether the cell number is within valid range
            if value < 1 or value > maximum:
                print(
                    f"Cell {value} is out of bounds. "
                    f"Choose a number from 1 to {maximum}."
                )
                continue
            # Check whether cell already selected
            if value in guesses:
                print(f"Cell {value} has already been selected")
                continue
            # Add valid cell number to guesses
            guesses.append(value)

        # Handle non numeric input
        except ValueError:
            print(f"Invalid input please enter a number "
                  f"from 1 to {maximum}."
                  )
    return guesses


def evaluate(guesses, bombs):
    """Evaluate the player's choices and return results."""

    results = []
    success = 0
    for guess in guesses:
        if guess in bombs:
            results.append(f"Cell {guess} - Boom !!!")
        else:
            results.append(f"Cell {guess} - Safe")
            success += 1
    return results, success
