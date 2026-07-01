"""
Entry point for the Kalki application.
"""
from kalki.cli.interface import start_cli
from kalki.core.config import APP_NAME, APP_VERSION
from kalki.core.logging_config import setup_logger


def print_banner() -> None:
    """Display the Kalki startup banner."""

    banner = f"""
         _  __    _      _      _  _   ___ 
        | |/ /   /_\    | |    | |/ / |_ _|
        | ' <   / _ \   | |__  | ' <   | | 
        |_|\_\ /_/ \_\  |____| |_|\_\ |___|
==================================================
                {APP_NAME}
        Personal AGI Assistant
              v{APP_VERSION}
==================================================
"""

    print(banner)


def main() -> None:
    """Start the application."""

    logger = setup_logger()

    print_banner()

    logger.info("Application started successfully.")
    start_cli()
    logger.info("Application closed.")


if __name__ == "__main__":
    main()


