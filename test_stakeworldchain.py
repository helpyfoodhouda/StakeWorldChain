# test_stakeworldchain.py
"""
Tests for StakeWorldChain module.
"""

import unittest
from stakeworldchain import StakeWorldChain

class TestStakeWorldChain(unittest.TestCase):
    """Test cases for StakeWorldChain class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = StakeWorldChain()
        self.assertIsInstance(instance, StakeWorldChain)
        
    def test_run_method(self):
        """Test the run method."""
        instance = StakeWorldChain()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
