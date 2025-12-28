"""
A simple hello world script to get started with the repo.
"""

from rich import print as rprint
from rich.panel import Panel


def main():
    """Display a welcome message."""
    message = Panel(
        "[bold cyan]Welcome to Randomly Programming and Learning! 🚀[/bold cyan]\n"
        "[yellow]Let's build something awesome![/yellow]",
        border_style="green",
        padding=(1, 2),
    )
    rprint(message)
    print("\nYou're all set! Start experimenting and have fun learning. 🎉")
    print("Happy Coding! 💻")


if __name__ == "__main__":
    main()
