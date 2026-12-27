# test_ledgervaultplay.py
"""
Tests for LedgerVaultPlay module.
"""

import unittest
from ledgervaultplay import LedgerVaultPlay

class TestLedgerVaultPlay(unittest.TestCase):
    """Test cases for LedgerVaultPlay class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = LedgerVaultPlay()
        self.assertIsInstance(instance, LedgerVaultPlay)
        
    def test_run_method(self):
        """Test the run method."""
        instance = LedgerVaultPlay()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
