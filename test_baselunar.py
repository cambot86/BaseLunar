# test_baselunar.py
"""
Tests for BaseLunar module.
"""

import unittest
from baselunar import BaseLunar

class TestBaseLunar(unittest.TestCase):
    """Test cases for BaseLunar class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = BaseLunar()
        self.assertIsInstance(instance, BaseLunar)
        
    def test_run_method(self):
        """Test the run method."""
        instance = BaseLunar()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
