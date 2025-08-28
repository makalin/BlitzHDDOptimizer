"""
Tests for the BackupManager class.
"""

import unittest
from unittest.mock import patch, MagicMock, mock_open
import os
import sys
import shutil

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from blitz import BackupManager


class TestBackupManager(unittest.TestCase):
    """Test cases for BackupManager class."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.backup_manager = BackupManager()
        self.test_backup_dir = "test_backup"
    
    def tearDown(self):
        """Clean up test fixtures."""
        # Clean up any test backup directories
        if os.path.exists(self.test_backup_dir):
            shutil.rmtree(self.test_backup_dir)
    
    @patch('blitz.os.path.exists')
    @patch('blitz.os.makedirs')
    @patch('blitz.shutil.copytree')
    def test_backup_critical_data_success(self, mock_copytree, mock_makedirs, mock_exists):
        """Test successful backup of critical data."""
        # Mock backup directory doesn't exist initially
        mock_exists.side_effect = [False, True, True, True, True]
        
        # Mock successful copy operations
        mock_copytree.return_value = None
        
        result = self.backup_manager.backup_critical_data("C:")
        
        self.assertTrue(result)
        mock_makedirs.assert_called_once_with(self.backup_manager.backup_dir)
        # Should attempt to copy Windows and Users directories
        self.assertEqual(mock_copytree.call_count, 2)
    
    @patch('blitz.os.path.exists')
    @patch('blitz.os.makedirs')
    def test_backup_critical_data_backup_dir_exists(self, mock_makedirs, mock_exists):
        """Test backup when backup directory already exists."""
        # Mock backup directory already exists
        mock_exists.side_effect = [True, True, True, True, True]
        
        with patch('blitz.shutil.copytree') as mock_copytree:
            mock_copytree.return_value = None
            
            result = self.backup_manager.backup_critical_data("C:")
            
            self.assertTrue(result)
            mock_makedirs.assert_not_called()
    
    @patch('blitz.os.path.exists')
    @patch('blitz.os.makedirs')
    @patch('blitz.shutil.copytree')
    def test_backup_critical_data_no_critical_paths(self, mock_copytree, mock_makedirs, mock_exists):
        """Test backup when no critical paths exist."""
        # Mock backup directory doesn't exist initially
        mock_exists.side_effect = [False, False, False, False, False]
        
        result = self.backup_manager.backup_critical_data("C:")
        
        self.assertFalse(result)
        mock_makedirs.assert_called_once_with(self.backup_manager.backup_dir)
        mock_copytree.assert_not_called()
    
    @patch('blitz.os.path.exists')
    @patch('blitz.os.makedirs')
    @patch('blitz.shutil.copytree')
    def test_backup_critical_data_partial_success(self, mock_copytree, mock_makedirs, mock_exists):
        """Test backup with partial success (some paths exist, some don't)."""
        # Mock backup directory doesn't exist initially
        # Windows exists, Users doesn't, Program Files exists, Program Files (x86) doesn't
        mock_exists.side_effect = [False, True, False, True, False]
        
        # Mock successful copy for existing paths
        mock_copytree.return_value = None
        
        result = self.backup_manager.backup_critical_data("C:")
        
        self.assertTrue(result)
        mock_makedirs.assert_called_once_with(self.backup_manager.backup_dir)
        # Should attempt to copy 2 existing paths
        self.assertEqual(mock_copytree.call_count, 2)
    
    @patch('blitz.os.path.exists')
    @patch('blitz.os.makedirs')
    @patch('blitz.shutil.copytree')
    def test_backup_critical_data_copy_failure(self, mock_copytree, mock_makedirs, mock_exists):
        """Test backup when copy operations fail."""
        # Mock backup directory doesn't exist initially
        mock_exists.side_effect = [False, True, True, False, False]
        
        # Mock copy failure
        mock_copytree.side_effect = Exception("Copy failed")
        
        result = self.backup_manager.backup_manager.backup_critical_data("C:")
        
        self.assertFalse(result)
        mock_makedirs.assert_called_once_with(self.backup_manager.backup_dir)
        mock_copytree.assert_called_once()
    
    @patch('blitz.os.path.exists')
    @patch('blitz.os.makedirs')
    def test_backup_critical_data_makedirs_failure(self, mock_makedirs, mock_exists):
        """Test backup when creating backup directory fails."""
        # Mock backup directory doesn't exist initially
        mock_exists.return_value = False
        
        # Mock makedirs failure
        mock_makedirs.side_effect = Exception("Permission denied")
        
        result = self.backup_manager.backup_critical_data("C:")
        
        self.assertFalse(result)
        mock_makedirs.assert_called_once_with(self.backup_manager.backup_dir)
    
    def test_backup_critical_data_custom_backup_dir(self):
        """Test backup with custom backup directory."""
        custom_backup_manager = BackupManager("custom_backup")
        
        with patch('blitz.os.path.exists') as mock_exists:
            mock_exists.side_effect = [False, True, True, False, False]
            
            with patch('blitz.os.makedirs') as mock_makedirs:
                with patch('blitz.shutil.copytree') as mock_copytree:
                    mock_copytree.return_value = None
                    
                    result = custom_backup_manager.backup_critical_data("C:")
                    
                    self.assertTrue(result)
                    mock_makedirs.assert_called_once_with("custom_backup")
    
    @patch('blitz.os.path.exists')
    @patch('blitz.os.makedirs')
    @patch('blitz.shutil.copytree')
    def test_backup_critical_data_backup_paths(self, mock_copytree, mock_makedirs, mock_exists):
        """Test that backup paths are constructed correctly."""
        # Mock backup directory doesn't exist initially
        mock_exists.side_effect = [False, True, True, False, False]
        
        # Mock successful copy
        mock_copytree.return_value = None
        
        self.backup_manager.backup_critical_data("C:")
        
        # Verify backup paths are constructed correctly
        expected_backup_paths = [
            os.path.join(self.backup_manager.backup_dir, "C_Windows"),
            os.path.join(self.backup_manager.backup_dir, "C_Users")
        ]
        
        actual_calls = [call[0][1] for call in mock_copytree.call_args_list]
        self.assertEqual(actual_calls, expected_backup_paths)
    
    @patch('blitz.os.path.exists')
    @patch('blitz.os.makedirs')
    @patch('blitz.shutil.copytree')
    def test_backup_critical_data_dirs_exist_ok(self, mock_copytree, mock_makedirs, mock_exists):
        """Test that copytree is called with dirs_exist_ok=True."""
        # Mock backup directory doesn't exist initially
        mock_exists.side_effect = [False, True, True, False, False]
        
        # Mock successful copy
        mock_copytree.return_value = None
        
        self.backup_manager.backup_critical_data("C:")
        
        # Verify copytree is called with dirs_exist_ok=True
        for call in mock_copytree.call_args_list:
            self.assertIn('dirs_exist_ok', call[1])
            self.assertTrue(call[1]['dirs_exist_ok'])
    
    def test_backup_manager_initialization(self):
        """Test BackupManager initialization."""
        # Test default backup directory
        default_manager = BackupManager()
        self.assertEqual(default_manager.backup_dir, "backup")
        
        # Test custom backup directory
        custom_manager = BackupManager("custom_dir")
        self.assertEqual(custom_manager.backup_dir, "custom_dir")
    
    @patch('blitz.os.path.exists')
    @patch('blitz.os.makedirs')
    @patch('blitz.shutil.copytree')
    def test_backup_critical_data_empty_drive(self, mock_copytree, mock_makedirs, mock_exists):
        """Test backup with empty drive (no critical paths)."""
        # Mock backup directory doesn't exist initially
        mock_exists.side_effect = [False, False, False, False, False]
        
        result = self.backup_manager.backup_critical_data("D:")
        
        self.assertFalse(result)
        mock_makedirs.assert_called_once_with(self.backup_manager.backup_dir)
        mock_copytree.assert_not_called()
    
    @patch('blitz.os.path.exists')
    @patch('blitz.os.makedirs')
    @patch('blitz.shutil.copytree')
    def test_backup_critical_data_mixed_success_failure(self, mock_copytree, mock_makedirs, mock_exists):
        """Test backup with mixed success and failure scenarios."""
        # Mock backup directory doesn't exist initially
        # Windows exists and copies successfully, Users exists but copy fails
        mock_exists.side_effect = [False, True, True, False, False]
        
        # Mock mixed copy results
        def mock_copytree_side_effect(src, dst, **kwargs):
            if "Windows" in src:
                return None  # Success
            else:
                raise Exception("Copy failed")
        
        mock_copytree.side_effect = mock_copytree_side_effect
        
        result = self.backup_manager.backup_critical_data("C:")
        
        # Should still return True because at least one backup succeeded
        self.assertTrue(result)
        mock_makedirs.assert_called_once_with(self.backup_manager.backup_dir)
        self.assertEqual(mock_copytree.call_count, 2)


if __name__ == '__main__':
    unittest.main()
