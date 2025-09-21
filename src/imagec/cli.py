"""Command line interface for imagec."""

import logging
import os
import platform
import sys
from typing import Optional

import click

try:
    from . import __version__
except ImportError:
    # Handle case when running directly (not as installed package)
    try:
        from _version import version as __version__
    except ImportError:
        __version__ = "development"


def setup_logging(verbose: bool = False) -> None:
    """Set up logging configuration."""
    level = logging.DEBUG if verbose else logging.INFO
    logging.basicConfig(
        level=level,
        format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
        handlers=[
            logging.StreamHandler(sys.stdout)
        ]
    )


@click.command()
@click.option(
    "--version",
    is_flag=True,
    help="Show version information and exit."
)
@click.option(
    "--environment",
    is_flag=True,
    help="Show environment information and exit."
)
@click.option(
    "--verbose", "-v",
    is_flag=True,
    help="Enable verbose logging."
)
def main(version: bool, environment: bool, verbose: bool) -> None:
    """imagec - A minimal Python project."""
    setup_logging(verbose)
    logger = logging.getLogger(__name__)
    
    if version:
        click.echo(f"imagec version {__version__}")
        return
    
    if environment:
        click.echo("Environment Information:")
        click.echo(f"  Python version: {sys.version}")
        click.echo(f"  Platform: {platform.platform()}")
        click.echo(f"  Architecture: {platform.architecture()[0]}")
        click.echo(f"  Machine: {platform.machine()}")
        click.echo(f"  Processor: {platform.processor()}")
        click.echo(f"  Python executable: {sys.executable}")
        click.echo(f"  Working directory: {os.getcwd()}")
        click.echo(f"  PATH: {os.environ.get('PATH', 'Not set')}")
        return
    
    logger.info("imagec CLI started")
    click.echo("Welcome to imagec! Use --help for available options.")


if __name__ == "__main__":
    main()