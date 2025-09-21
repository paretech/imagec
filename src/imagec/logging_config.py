"""Logging configuration for imagec."""

import json
import logging.config
import os
from pathlib import Path
from typing import Optional


def setup_logging(config_file: Optional[str] = None) -> None:
    """
    Set up logging configuration using a JSON config file.
    
    Args:
        config_file: Path to JSON logging configuration file.
                    If None, uses default config from package.
    """
    if config_file is None:
        # Use default config file in package directory
        package_dir = Path(__file__).parent
        config_file = package_dir / "logging.json"
    
    config_path = Path(config_file)
    
    if config_path.exists():
        with open(config_path, 'r') as f:
            config = json.load(f)
        logging.config.dictConfig(config)
    else:
        # Fallback to basic configuration
        logging.basicConfig(
            level=logging.INFO,
            format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
        )
        logging.getLogger(__name__).warning(
            f"Logging config file not found: {config_path}. Using basic configuration."
        )


def get_logger(name: str) -> logging.Logger:
    """Get a logger instance with the specified name."""
    return logging.getLogger(name)