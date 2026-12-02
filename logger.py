# Import random module
import random
from datetime import datetime
from tabulate import tabulate


def save_log(size, bombs, results, success, total_attempts, cheat):
    """Save the completed game details to a text log file."""

    # Get current date and time
    now = datetime.now()

    # Generate a unique filename for log file
    log_id = random.randint(1000, 9999)
    cheat_tag = "c" if cheat else ""

    filename = (
        f"bs{now:%Y%m%d}_{now:%H%M}_"
        f"{log_id}{cheat_tag}.txt"
    )

    # Create and write the game log file
    try:
        with open(filename, "w", encoding="utf-8") as file:
            file.write(f"Date: {now:%Y-%m-%d}\n")
            file.write(f"Time: {now:%I:%M %p}\n\n")

            # Create grid
            grid = []

            for number in range(1, size * size + 1):
                if number in bombs:
                    grid.append("B")
                else:
                    grid.append(number)

            # Convert grid into rows
            grid_rows = [grid[i:i + size] for i in range(0, len(grid), size)]

            # Write grid as a table
            file.write("Grid with bombs revealed\n\n")
            file.write(tabulate(grid_rows, tablefmt="grid"))
            file.write("\n")

            # Write each attempt result to log
            file.write("\n--- Results ---\n")

            for result in results:
                file.write(result + "\n")

            file.write(
                f"\nSuccessful Attempts: "
                f"{success} of {total_attempts}\n"
            )

    except OSError as error:
        print(f"ERROR: Unable to save log file: {error}")
        return

    # Confirm that the log file was saved
    print(f"\nLog Saved: {filename}")
