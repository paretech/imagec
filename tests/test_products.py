"""Tests for the products module."""

import unittest
from imagec.products import logger


class TestProducts(unittest.TestCase):
    """Test cases for the products module."""
    
    def test_logger_exists(self):
        """Test that the logger is properly configured."""
        self.assertIsNotNone(logger)
        self.assertEqual(logger.name, "imagec.products")


if __name__ == "__main__":
    unittest.main()