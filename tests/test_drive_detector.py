"""
Tests for the DriveDetector class.
"""

import unittest
from unittest.mock import patch, MagicMock, mock_open
import os
import sys
import platform

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from blitz import DriveDetector


class TestDriveDetector(unittest.TestCase):
    """Test cases for DriveDetector class."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.detector = DriveDetector()
    
    @patch('blitz.psutil.disk_partitions')
    @patch('blitz.os.path.exists')
    @patch('blitz.psutil.disk_usage')
    @patch.object(DriveDetector, 'is_ssd')
    @patch.object(DriveDetector, '_get_drive_letter')
    def test_detect_hdds_success(self, mock_get_letter, mock_is_ssd, mock_usage, mock_exists, mock_partitions):
        """Test successful HDD detection."""
        # Mock partition data
        mock_partition = MagicMock()
        mock_partition.mountpoint = "C:\\"
        mock_partition.device = "\\Device\\Harddisk0\\Partition0"
        mock_partitions.return_value = [mock_partition]
        
        # Mock path existence
        mock_exists.return_value = True
        
        # Mock disk usage
        mock_usage_obj = MagicMock()
        mock_usage_obj.total = 1000000000  # 1GB
        mock_usage.return_value = mock_usage_obj
        
        # Mock SSD check
        mock_is_ssd.return_value = False
        
        # Mock drive letter extraction
        mock_get_letter.return_value = "C:"
        
        drives = DriveDetector.detect_hdds()
        
        self.assertEqual(drives, ["C:"])
        mock_partitions.assert_called_once()
        mock_exists.assert_called_once_with("C:\\")
        mock_usage.assert_called_once_with("C:\\")
        mock_is_ssd.assert_called_once_with("\\Device\\Harddisk0\\Partition0")
        mock_get_letter.assert_called_once_with("C:\\")
    
    @patch('blitz.psutil.disk_partitions')
    def test_detect_hdds_no_partitions(self, mock_partitions):
        """Test HDD detection with no partitions."""
        mock_partitions.return_value = []
        
        drives = DriveDetector.detect_hdds()
        
        self.assertEqual(drives, [])
    
    @patch('blitz.psutil.disk_partitions')
    @patch('blitz.os.path.exists')
    def test_detect_hdds_partition_not_exists(self, mock_exists, mock_partitions):
        """Test HDD detection with non-existent partition."""
        mock_partition = MagicMock()
        mock_partition.mountpoint = "C:\\"
        mock_partitions.return_value = [mock_partition]
        mock_exists.return_value = False
        
        drives = DriveDetector.detect_hdds()
        
        self.assertEqual(drives, [])
    
    @patch('blitz.psutil.disk_partitions')
    @patch('blitz.os.path.exists')
    @patch('blitz.psutil.disk_usage')
    def test_detect_hdds_zero_size(self, mock_usage, mock_exists, mock_partitions):
        """Test HDD detection with zero-size partition."""
        mock_partition = MagicMock()
        mock_partition.mountpoint = "C:\\"
        mock_partitions.return_value = [mock_partition]
        mock_exists.return_value = True
        
        mock_usage_obj = MagicMock()
        mock_usage_obj.total = 0
        mock_usage.return_value = mock_usage_obj
        
        drives = DriveDetector.detect_hdds()
        
        self.assertEqual(drives, [])
    
    @patch('blitz.psutil.disk_partitions')
    @patch('blitz.os.path.exists')
    @patch('blitz.psutil.disk_usage')
    @patch.object(DriveDetector, 'is_ssd')
    def test_detect_hdds_ssd_filtered(self, mock_is_ssd, mock_usage, mock_exists, mock_partitions):
        """Test that SSD drives are filtered out."""
        mock_partition = MagicMock()
        mock_partition.mountpoint = "C:\\"
        mock_partitions.return_value = [mock_partition]
        mock_exists.return_value = True
        
        mock_usage_obj = MagicMock()
        mock_usage_obj.total = 1000000000
        mock_usage.return_value = mock_usage_obj
        
        mock_is_ssd.return_value = True  # This is an SSD
        
        drives = DriveDetector.detect_hdds()
        
        self.assertEqual(drives, [])
    
    @patch('blitz.psutil.disk_partitions')
    @patch('blitz.os.path.exists')
    @patch('blitz.psutil.disk_usage')
    @patch.object(DriveDetector, 'is_ssd')
    @patch.object(DriveDetector, '_get_drive_letter')
    def test_detect_hdds_no_drive_letter(self, mock_get_letter, mock_is_ssd, mock_usage, mock_exists, mock_partitions):
        """Test HDD detection when no drive letter can be extracted."""
        mock_partition = MagicMock()
        mock_partition.mountpoint = "C:\\"
        mock_partitions.return_value = [mock_partition]
        mock_exists.return_value = True
        
        mock_usage_obj = MagicMock()
        mock_usage_obj.total = 1000000000
        mock_usage.return_value = mock_usage_obj
        
        mock_is_ssd.return_value = False
        mock_get_letter.return_value = None  # No drive letter
        
        drives = DriveDetector.detect_hdds()
        
        self.assertEqual(drives, [])
    
    @patch('blitz.psutil.disk_partitions')
    def test_detect_hdds_exception_handling(self, mock_partitions):
        """Test HDD detection with exception handling."""
        mock_partitions.side_effect = Exception("Test exception")
        
        drives = DriveDetector.detect_hdds()
        
        self.assertEqual(drives, [])
    
    @patch('blitz.psutil.disk_usage')
    def test_detect_hdds_os_error_handling(self, mock_usage):
        """Test HDD detection with OS error handling."""
        with patch('blitz.psutil.disk_partitions') as mock_partitions:
            mock_partition = MagicMock()
            mock_partition.mountpoint = "C:\\"
            mock_partitions.return_value = [mock_partition]
            
            with patch('blitz.os.path.exists') as mock_exists:
                mock_exists.return_value = True
                
                mock_usage.side_effect = OSError("Permission denied")
                
                drives = DriveDetector.detect_hdds()
                
                self.assertEqual(drives, [])
    
    @patch('platform.system')
    @patch('subprocess.check_output')
    def test_is_ssd_windows_ssd(self, mock_check_output, mock_system):
        """Test SSD detection on Windows with SSD drive."""
        mock_system.return_value = "Windows"
        mock_check_output.return_value = b"Model=SSD Drive"
        
        result = DriveDetector.is_ssd("\\Device\\Harddisk0")
        
        self.assertTrue(result)
        mock_check_output.assert_called_once_with(
            ['wmic', 'diskdrive', 'get', 'model', '/value'], 
            stderr=-3
        )
    
    @patch('platform.system')
    @patch('subprocess.check_output')
    def test_is_ssd_windows_hdd(self, mock_check_output, mock_system):
        """Test SSD detection on Windows with HDD drive."""
        mock_system.return_value = "Windows"
        mock_check_output.return_value = b"Model=Hard Disk Drive"
        
        result = DriveDetector.is_ssd("\\Device\\Harddisk0")
        
        self.assertFalse(result)
    
    @patch('platform.system')
    @patch('subprocess.check_output')
    def test_is_ssd_windows_wmic_error(self, mock_check_output, mock_system):
        """Test SSD detection on Windows with WMIC error."""
        mock_system.return_value = "Windows"
        mock_check_output.side_effect = FileNotFoundError("WMIC not found")
        
        result = DriveDetector.is_ssd("\\Device\\Harddisk0")
        
        self.assertFalse(result)
    
    @patch('platform.system')
    def test_is_ssd_linux_rotational(self, mock_system):
        """Test SSD detection on Linux with rotational drive."""
        mock_system.return_value = "Linux"
        
        with patch('builtins.open', mock_open(read_data="1")) as mock_file:
            with patch('os.path.exists') as mock_exists:
                mock_exists.return_value = True
                
                result = DriveDetector.is_ssd("/dev/sda")
                
                self.assertFalse(result)
                mock_file.assert_called_once()
    
    @patch('platform.system')
    def test_is_ssd_linux_non_rotational(self, mock_system):
        """Test SSD detection on Linux with non-rotational drive."""
        mock_system.return_value = "Linux"
        
        with patch('builtins.open', mock_open(read_data="0")) as mock_file:
            with patch('os.path.exists') as mock_exists:
                mock_exists.return_value = True
                
                result = DriveDetector.is_ssd("/dev/sda")
                
                self.assertTrue(result)
    
    @patch('platform.system')
    def test_is_ssd_linux_no_rotational_file(self, mock_system):
        """Test SSD detection on Linux without rotational file."""
        mock_system.return_value = "Linux"
        
        with patch('os.path.exists') as mock_exists:
            mock_exists.return_value = False
            
            result = DriveDetector.is_ssd("/dev/sda")
            
            self.assertFalse(result)
    
    def test_get_drive_letter_windows_valid(self):
        """Test drive letter extraction on Windows with valid path."""
        with patch('platform.system') as mock_system:
            mock_system.return_value = "Windows"
            
            result = DriveDetector._get_drive_letter("C:\\Windows\\System32")
            
            self.assertEqual(result, "C:")
    
    def test_get_drive_letter_windows_invalid(self):
        """Test drive letter extraction on Windows with invalid path."""
        with patch('platform.system') as mock_system:
            mock_system.return_value = "Windows"
            
            result = DriveDetector._get_drive_letter("/usr/local")
            
            self.assertIsNone(result)
    
    def test_get_drive_letter_non_windows(self):
        """Test drive letter extraction on non-Windows systems."""
        with patch('platform.system') as mock_system:
            mock_system.return_value = "Linux"
            
            result = DriveDetector._get_drive_letter("C:\\Windows")
            
            self.assertIsNone(result)
    
    def test_detect_hdds_duplicate_removal(self):
        """Test that duplicate drives are removed."""
        with patch('blitz.psutil.disk_partitions') as mock_partitions:
            mock_partition1 = MagicMock()
            mock_partition1.mountpoint = "C:\\"
            mock_partition1.device = "\\Device\\Harddisk0\\Partition0"
            
            mock_partition2 = MagicMock()
            mock_partition2.mountpoint = "C:\\"
            mock_partition2.device = "\\Device\\Harddisk0\\Partition0"
            
            mock_partitions.return_value = [mock_partition1, mock_partition2]
            
            with patch('blitz.os.path.exists') as mock_exists:
                mock_exists.return_value = True
                
                with patch('blitz.psutil.disk_usage') as mock_usage:
                    mock_usage_obj = MagicMock()
                    mock_usage_obj.total = 1000000000
                    mock_usage.return_value = mock_usage_obj
                    
                    with patch.object(DriveDetector, 'is_ssd') as mock_is_ssd:
                        mock_is_ssd.return_value = False
                        
                        with patch.object(DriveDetector, '_get_drive_letter') as mock_get_letter:
                            mock_get_letter.return_value = "C:"
                            
                            drives = DriveDetector.detect_hdds()
                            
                            self.assertEqual(drives, ["C:"])
                            self.assertEqual(len(drives), 1)


if __name__ == '__main__':
    unittest.main()
