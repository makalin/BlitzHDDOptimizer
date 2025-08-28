"""
Tests for the DiskChecker class.
"""

import unittest
from unittest.mock import patch, MagicMock
import os
import sys
import platform

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from blitz import DiskChecker, CommandRunner


class TestDiskChecker(unittest.TestCase):
    """Test cases for DiskChecker class."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.command_runner = MagicMock(spec=CommandRunner)
        self.disk_checker = DiskChecker(self.command_runner)
    
    @patch('platform.system')
    def test_check_disk_windows_success(self, mock_system):
        """Test successful disk check on Windows."""
        mock_system.return_value = "Windows"
        
        # Mock successful command execution
        self.command_runner.run_command.return_value = "Check completed successfully"
        
        result = self.disk_checker.check_disk("C:", fix=False, verbose=False)
        
        self.assertTrue(result)
        self.command_runner.run_command.assert_called_once_with(
            "chkdsk C: /scan", 
            desc="Checking disk"
        )
    
    @patch('platform.system')
    def test_check_disk_windows_with_fix(self, mock_system):
        """Test disk check on Windows with fix option."""
        mock_system.return_value = "Windows"
        
        self.command_runner.run_command.return_value = "Check and fix completed"
        
        result = self.disk_checker.check_disk("C:", fix=True, verbose=False)
        
        self.assertTrue(result)
        self.command_runner.run_command.assert_called_once_with(
            "chkdsk C: /scan /f /r", 
            desc="Checking disk"
        )
    
    @patch('platform.system')
    def test_check_disk_windows_with_verbose(self, mock_system):
        """Test disk check on Windows with verbose option."""
        mock_system.return_value = "Windows"
        
        self.command_runner.run_command.return_value = "Detailed check completed"
        
        result = self.disk_checker.check_disk("C:", fix=False, verbose=True)
        
        self.assertTrue(result)
        self.command_runner.run_command.assert_called_once_with(
            "chkdsk C: /scan /v", 
            desc="Checking disk"
        )
    
    @patch('platform.system')
    def test_check_disk_windows_with_fix_and_verbose(self, mock_system):
        """Test disk check on Windows with both fix and verbose options."""
        mock_system.return_value = "Windows"
        
        self.command_runner.run_command.return_value = "Full check completed"
        
        result = self.disk_checker.check_disk("C:", fix=True, verbose=True)
        
        self.assertTrue(result)
        self.command_runner.run_command.assert_called_once_with(
            "chkdsk C: /scan /f /r /v", 
            desc="Checking disk"
        )
    
    @patch('platform.system')
    def test_check_disk_linux_success(self, mock_system):
        """Test successful disk check on Linux."""
        mock_system.return_value = "Linux"
        
        self.command_runner.run_command.return_value = "fsck completed"
        
        result = self.disk_checker.check_disk("/dev/sda", fix=False, verbose=False)
        
        self.assertTrue(result)
        self.command_runner.run_command.assert_called_once_with(
            "fsck -N /dev/sda", 
            desc="Checking disk"
        )
    
    @patch('platform.system')
    def test_check_disk_linux_with_fix(self, mock_system):
        """Test disk check on Linux with fix option."""
        mock_system.return_value = "Linux"
        
        self.command_runner.run_command.return_value = "fsck with fix completed"
        
        result = self.disk_checker.check_disk("/dev/sda", fix=True, verbose=False)
        
        self.assertTrue(result)
        self.command_runner.run_command.assert_called_once_with(
            "fsck -y /dev/sda", 
            desc="Checking disk"
        )
    
    @patch('platform.system')
    def test_check_disk_macos_success(self, mock_system):
        """Test successful disk check on macOS."""
        mock_system.return_value = "Darwin"
        
        self.command_runner.run_command.return_value = "fsck completed"
        
        result = self.disk_checker.check_disk("/dev/disk0", fix=False, verbose=False)
        
        self.assertTrue(result)
        self.command_runner.run_command.assert_called_once_with(
            "fsck -N /dev/disk0", 
            desc="Checking disk"
        )
    
    def test_check_disk_command_runner_failure(self):
        """Test disk check when command runner fails."""
        # Mock command runner failure
        self.command_runner.run_command.side_effect = Exception("Command failed")
        
        result = self.disk_checker.check_disk("C:")
        
        self.assertFalse(result)
        self.command_runner.run_command.assert_called_once()
    
    def test_check_disk_different_drive_letters(self):
        """Test disk check with different drive letters."""
        with patch('platform.system') as mock_system:
            mock_system.return_value = "Windows"
            
            self.command_runner.run_command.return_value = "Check completed"
            
            # Test different drive letters
            drives = ["C:", "D:", "E:", "F:"]
            for drive in drives:
                result = self.disk_checker.check_disk(drive)
                self.assertTrue(result)
                
                # Verify command was constructed correctly
                expected_cmd = f"chkdsk {drive} /scan"
                self.command_runner.run_command.assert_called_with(
                    expected_cmd, 
                    desc="Checking disk"
                )
    
    def test_check_disk_linux_device_paths(self):
        """Test disk check with different Linux device paths."""
        with patch('platform.system') as mock_system:
            mock_system.return_value = "Linux"
            
            self.command_runner.run_command.return_value = "fsck completed"
            
            # Test different device paths
            devices = ["/dev/sda", "/dev/sdb", "/dev/nvme0n1", "/dev/hda"]
            for device in devices:
                result = self.disk_checker.check_disk(device)
                self.assertTrue(result)
                
                # Verify command was constructed correctly
                expected_cmd = f"fsck -N {device}"
                self.command_runner.run_command.assert_called_with(
                    expected_cmd, 
                    desc="Checking disk"
                )
    
    def test_check_disk_initialization(self):
        """Test DiskChecker initialization."""
        # Verify command runner is properly set
        self.assertIs(self.disk_checker.command_runner, self.command_runner)
    
    def test_check_disk_logging(self):
        """Test that disk check operations are logged."""
        with patch('platform.system') as mock_system:
            mock_system.return_value = "Windows"
            
            self.command_runner.run_command.return_value = "Check completed"
            
            # Mock logger to capture log calls
            with patch('blitz.logger') as mock_logger:
                result = self.disk_checker.check_disk("C:")
                
                self.assertTrue(result)
                # Verify logging calls
                mock_logger.info.assert_called()
    
    def test_check_disk_error_handling(self):
        """Test error handling in disk check operations."""
        with patch('platform.system') as mock_system:
            mock_system.return_value = "Windows"
            
            # Mock command runner to raise different types of exceptions
            exceptions = [
                Exception("Generic error"),
                RuntimeError("Runtime error"),
                OSError("OS error")
            ]
            
            for exception in exceptions:
                self.command_runner.run_command.side_effect = exception
                
                result = self.disk_checker.check_disk("C:")
                
                self.assertFalse(result)
                
                # Reset for next iteration
                self.command_runner.run_command.side_effect = None
    
    def test_check_disk_platform_detection_edge_cases(self):
        """Test disk check with edge case platform detection."""
        edge_case_platforms = ["", "windows", "WINDOWS", "Linux", "LINUX", "darwin", "DARWIN"]
        
        for platform_name in edge_case_platforms:
            with patch('platform.system') as mock_system:
                mock_system.return_value = platform_name
                
                # Mock command runner
                self.command_runner.run_command.return_value = "Check completed"
                
                result = self.disk_checker.check_disk("C:")
                
                # Should handle all platform names gracefully
                self.assertTrue(result)
                self.command_runner.run_command.assert_called()


if __name__ == '__main__':
    unittest.main()
