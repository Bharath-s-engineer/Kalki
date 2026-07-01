"""
Command handlers for the Kalki CLI.
"""

from kalki.core.config import APP_NAME, APP_VERSION


def help_command() -> None:
    """Display available commands."""

    print("\nAvailable Commands")
    print("----------------------------")
    print("help    - Show available commands")
    print("status  - Show Kalki status")
    print("exit    - Exit Kalki")
    print()


def status_command() -> None:
    """Display application status."""

    print("\nStatus")
    print("----------------------------")
    print(f"Application : {APP_NAME}")
    print(f"Version     : {APP_VERSION}")
    print("State       : Running")
    print("LLM         : Not Loaded")
    print("Memory      : Disabled")
    print()