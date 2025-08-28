"""
Tests for the CommandRunner class.
"""

import unittest
from unittest.mock import patch, MagicMock, mock_open
import os
import sys
import subprocess
import time

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from blitz import CommandRunner


class TestCommandRunner(unittest.TestCase):
    """Test cases for CommandRunner class."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.command_runner = CommandRunner()
    
    @patch('blitz.subprocess.Popen')
    @patch('blitz.time.sleep')
    def test_run_command_success(self, mock_sleep, mock_popen):
        """Test successful command execution."""
        # Mock subprocess
        mock_proc = MagicMock()
        mock_proc.poll.side_effect = [None, None, 0]  # Still running, still running, finished
        mock_proc.communicate.return_value = ("stdout output", "stderr output")
        mock_popen.return_value = mock_proc
        
        # Mock sleep to speed up test
        mock_sleep.return_value = None
        
        result = CommandRunner.run_command("test command", "Test Description", monitor=True)
        
        self.assertEqual(result, "stdout output")
        mock_popen.assert_called_once_with(
            "test command", 
            stdout=subprocess.PIPE, 
            stderr=subprocess.PIPE, 
            shell=True,
            text=True
        )
        self.assertEqual(mock_sleep.call_count, 2)  # Called twice before process finishes
    
    @patch('blitz.subprocess.Popen')
    def test_run_command_no_monitor(self, mock_popen):
        """Test command execution without progress monitoring."""
        # Mock subprocess
        mock_proc = MagicMock()
        mock_proc.poll.return_value = 0  # Finished immediately
        mock_proc.communicate.return_value = ("stdout output", "stderr output")
        mock_popen.return_value = mock_proc
        
        result = CommandRunner.run_command("test command", "Test Description", monitor=False)
        
        self.assertEqual(result, "stdout output")
        mock_popen.assert_called_once()
    
    @patch('blitz.subprocess.Popen')
    def test_run_command_failure(self, mock_popen):
        """Test command execution failure."""
        # Mock subprocess with non-zero return code
        mock_proc = MagicMock()
        mock_proc.poll.return_value = 1  # Failed
        mock_proc.communicate.return_value = ("stdout output", "stderr output")
        mock_popen.return_value = mock_proc
        
        with self.assertRaises(Exception) as context:
            CommandRunner.run_command("test command", "Test Description")
        
        self.assertIn("Command failed", str(context.exception))
    
    @patch('blitz.subprocess.Popen')
    def test_run_command_subprocess_error(self, mock_popen):
        """Test command execution with subprocess error."""
        # Mock subprocess that raises an exception
        mock_popen.side_effect = subprocess.SubprocessError("Subprocess failed")
        
        with self.assertRaises(Exception) as context:
            CommandRunner.run_command("test command", "Test Description")
        
        self.assertIn("Command failed", str(context.exception))
    
    @patch('blitz.subprocess.Popen')
    @patch('blitz.time.sleep')
    def test_run_command_long_running(self, mock_sleep, mock_popen):
        """Test command execution with long-running process."""
        # Mock subprocess that takes time to complete
        mock_proc = MagicMock()
        mock_proc.poll.side_effect = [None] * 10 + [0]  # Running for 10 iterations then finishes
        mock_proc.communicate.return_value = ("stdout output", "stderr output")
        mock_popen.return_value = mock_proc
        
        # Mock sleep to speed up test
        mock_sleep.return_value = None
        
        result = CommandRunner.run_command("long running command", "Long Running", monitor=True)
        
        self.assertEqual(result, "stdout output")
        self.assertEqual(mock_sleep.call_count, 10)  # Called 10 times before process finishes
    
    @patch('blitz.subprocess.Popen')
    def test_run_command_empty_output(self, mock_popen):
        """Test command execution with empty output."""
        # Mock subprocess with empty output
        mock_proc = MagicMock()
        mock_proc.poll.return_value = 0
        mock_proc.communicate.return_value = ("", "")
        mock_popen.return_value = mock_proc
        
        result = CommandRunner.run_command("test command", "Test Description")
        
        self.assertEqual(result, "")
    
    @patch('blitz.subprocess.Popen')
    def test_run_command_special_characters(self, mock_popen):
        """Test command execution with special characters in command."""
        # Mock subprocess
        mock_proc = MagicMock()
        mock_proc.poll.return_value = 0
        mock_proc.communicate.return_value = ("output", "")
        mock_popen.return_value = mock_proc
        
        special_command = 'echo "Hello World" && ls -la /tmp'
        
        result = CommandRunner.run_command(special_command, "Special Characters")
        
        self.assertEqual(result, "output")
        mock_popen.assert_called_once_with(
            special_command, 
            stdout=subprocess.PIPE, 
            stderr=subprocess.PIPE, 
            shell=True,
            text=True
        )
    
    @patch('blitz.subprocess.Popen')
    def test_run_command_unicode_output(self, mock_popen):
        """Test command execution with unicode output."""
        # Mock subprocess with unicode output
        mock_proc = MagicMock()
        mock_proc.poll.return_value = 0
        unicode_output = "Hello 世界 🌍"
        mock_proc.communicate.return_value = (unicode_output, "")
        mock_popen.return_value = mock_proc
        
        result = CommandRunner.run_command("test command", "Unicode Test")
        
        self.assertEqual(result, unicode_output)
    
    @patch('blitz.subprocess.Popen')
    def test_run_command_stderr_only(self, mock_popen):
        """Test command execution with stderr output only."""
        # Mock subprocess with stderr output
        mock_proc = MagicMock()
        mock_proc.poll.return_value = 0
        mock_proc.communicate.return_value = ("", "error message")
        mock_popen.return_value = mock_proc
        
        result = CommandRunner.run_command("test command", "Stderr Test")
        
        self.assertEqual(result, "")
    
    @patch('blitz.subprocess.Popen')
    def test_run_command_immediate_finish(self, mock_popen):
        """Test command execution that finishes immediately."""
        # Mock subprocess that finishes immediately
        mock_proc = MagicMock()
        mock_proc.poll.return_value = 0  # Already finished
        mock_proc.communicate.return_value = ("output", "")
        mock_popen.return_value = mock_proc
        
        result = CommandRunner.run_command("test command", "Immediate Finish")
        
        self.assertEqual(result, "output")
    
    def test_run_command_static_method(self):
        """Test that run_command is a static method."""
        # Verify it can be called on the class without instantiation
        with patch('blitz.subprocess.Popen') as mock_popen:
            mock_proc = MagicMock()
            mock_proc.poll.return_value = 0
            mock_proc.communicate.return_value = ("output", "")
            mock_popen.return_value = mock_proc
            
            result = CommandRunner.run_command("test command", "Static Method Test")
            
            self.assertEqual(result, "output")


if __name__ == '__main__':
    unittest.main()
