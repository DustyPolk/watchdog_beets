import time
import os
import tempfile
from pathlib import Path
from unittest.mock import patch
from services.stability import is_file_stable


def test_is_file_stable_with_stable_file():
    """Test that a file that hasn't been modified recently is considered stable."""
    with tempfile.NamedTemporaryFile(delete=False) as tmp_file:
        tmp_path = tmp_file.name
    
    try:
        # File was just created, so it should be unstable with threshold of 1 second
        assert not is_file_stable(tmp_path, 1)
        
        # Wait for the file to become stable
        time.sleep(1.1)
        assert is_file_stable(tmp_path, 1)
    finally:
        os.unlink(tmp_path)


def test_is_file_stable_with_recently_modified_file():
    """Test that a recently modified file is considered unstable."""
    with tempfile.NamedTemporaryFile(delete=False) as tmp_file:
        tmp_path = tmp_file.name
        tmp_file.write(b"test content")
    
    try:
        # File was just modified, so it should be unstable
        assert not is_file_stable(tmp_path, 1)
    finally:
        os.unlink(tmp_path)


def test_is_file_stable_with_nonexistent_file():
    """Test that a non-existent file returns False."""
    assert not is_file_stable("/nonexistent/file/path", 1)


@patch('time.time')
@patch('os.path.getmtime')
def test_is_file_stable_with_zero_threshold(mock_getmtime, mock_time):
    """Test that a file is immediately stable with zero threshold."""
    # Mock the file modification time to be 1 second ago
    mock_getmtime.return_value = 1000.0
    mock_time.return_value = 1000.0  # Current time is same as file time
    
    # With zero threshold, file should be stable immediately
    assert is_file_stable("/some/file", 0)


@patch('os.path.getmtime')
def test_is_file_stable_with_mock_time(mock_getmtime):
    """Test file stability with mocked time to avoid actual file system delays."""
    mock_getmtime.return_value = 1000.0  # Fixed modification time
    
    with patch('time.time') as mock_time:
        # Current time is 1001.0, so file is 1 second old
        mock_time.return_value = 1001.0
        assert is_file_stable("/some/file", 0.5)  # Should be stable (1 > 0.5)
        
        # Current time is 1000.5, so file is 0.5 seconds old
        mock_time.return_value = 1000.5
        assert not is_file_stable("/some/file", 1.0)  # Should be unstable (0.5 < 1.0)
