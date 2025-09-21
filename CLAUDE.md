# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a minimal Python project called `imagec` that demonstrates:
- Modern Python packaging with pyproject.toml and setuptools-scm for automatic versioning
- CLI interface using Click with version and environment inspection
- JSON-based logging configuration
- Modular architecture with separate modules for different concerns

## Development Commands

### Installation and Setup
```bash
# Development installation with dev dependencies
pip install -e ".[dev]"

# Basic installation
pip install -e .
```

### Testing
```bash
# Run all tests
python -m unittest discover -s tests -p "test_*.py" -v

# Run tests with coverage
coverage run -m unittest discover -s tests -p "test_*.py" -v
coverage report

# Generate coverage HTML report
coverage html
```

### Code Quality
```bash
# Format code
black src/ tests/

# Type checking
mypy src/

# Linting
flake8 src/ tests/
```

### Running the CLI
```bash
# Show version (uses setuptools-scm for automatic versioning)
imagec --version

# Show environment information
imagec --environment

# Enable verbose logging
imagec --verbose
```

## Architecture

### Package Structure
- **src/imagec/**: Main package following src layout
- **cli.py**: Click-based command line interface with logging setup
- **products.py**: Core business logic module (currently minimal)
- **logging_config.py**: Utilities for JSON-based logging configuration
- **logging.json**: JSON logging configuration file
- **tests/**: Test package using unittest

### Key Patterns
- Uses setuptools-scm for automatic version management from git tags
- JSON-based logging configuration for flexibility
- Click for CLI with proper option handling
- Source layout (src/) for better packaging practices
- Built-in unittest framework instead of pytest
- Coverage.py for test coverage reporting
- Development dependencies separated in pyproject.toml