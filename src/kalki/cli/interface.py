"""
Interactive command-line interface.
"""

from kalki.cli.commands import help_command, status_command


def start_cli() -> None:
    """Start the interactive CLI."""

    print("Type 'help' to see available commands.\n")

    while True:

        command = input("Kalki > ").strip().lower()

        if command == "help":
            help_command()

        elif command == "status":
            status_command()

        elif command == "exit":
            print("\nGoodbye!\n")
            break

        elif command == "":
            continue

        else:
            print(f"Unknown command: {command}")