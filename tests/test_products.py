"""Tests for the products module."""

import pytest
from imagec.products import logger


def test_logger_exists():
    """Test that the logger is properly configured."""
    assert logger is not None
    assert logger.name == "imagec.products"