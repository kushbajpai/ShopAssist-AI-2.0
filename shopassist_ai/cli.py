"""Command-line interface for ShopAssist AI."""

import sys
from pathlib import Path
from typing import Optional

import typer
from rich.console import Console
from rich.panel import Panel
from rich.text import Text

from .core.chatbot import ShopAssistAI

app = typer.Typer(
    name="shopassist",
    help="ShopAssist AI - Intelligent Laptop Recommendation Chatbot",
    add_completion=False,
)
console = Console()


@app.command()
def chat(
    data_file: Optional[Path] = typer.Option(
        None,
        "--data-file",
        "-d",
        help="Path to laptop data CSV file",
        exists=True,
        file_okay=True,
        dir_okay=False,
    ),
    api_key: Optional[str] = typer.Option(
        None, "--api-key", "-k", help="OpenAI API key (overrides .env file)"
    ),
) -> None:
    """Start an interactive chat session with ShopAssist AI."""
    try:
        # Create config override if API key provided
        config_override = {}
        if api_key:
            config_override["openai_api_key"] = api_key

        # Initialize chatbot
        chatbot = ShopAssistAI(
            data_file_path=data_file, config_override=config_override
        )

        # Show welcome panel
        welcome_text = Text("ShopAssist AI 2.0", style="bold blue")
        welcome_panel = Panel(
            welcome_text,
            subtitle="Your Intelligent Laptop Recommendation Assistant",
            border_style="blue",
        )
        console.print(welcome_panel)
        console.print()

        # Start interactive chat
        chatbot.interactive_chat()

    except Exception as e:
        console.print(f"[red]Error: {e}[/red]")
        sys.exit(1)


@app.command()
def version() -> None:
    """Show ShopAssist AI version."""
    from . import __version__

    console.print(f"ShopAssist AI version: {__version__}")


def main() -> None:
    """Main CLI entry point."""
    app()


if __name__ == "__main__":
    main()
