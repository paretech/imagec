# imagec

A minimal Python project with CLI interface, logging, and modular structure.

## Installation

```bash
pip install -e .
```

## Development Installation

```bash
pip install -e ".[dev]"
```

## Usage

```bash
# Show version
imagec --version

# Show environment information
imagec --environment

# Enable verbose logging
imagec --verbose
```

## Development

### Running Tests

```bash
pytest
```

### Code Formatting

```bash
black src/ tests/
```

### Type Checking

```bash
mypy src/
```

### Linting

```bash
flake8 src/ tests/
```

## Project Structure

```
src/imagec/
├── __init__.py          # Package initialization with version
├── cli.py               # Command line interface
├── products.py          # Product management module
├── logging_config.py    # Logging configuration utilities
└── logging.json         # JSON logging configuration

tests/
├── __init__.py
└── test_products.py     # Tests for products module
```