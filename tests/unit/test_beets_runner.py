import subprocess
from unittest.mock import patch, MagicMock
from services.beets_runner import run_beets_import


@patch('subprocess.run')
def test_run_beets_import_success(mock_run):
    """Test successful beets import execution."""
    file_path = "/path/to/music.mp3"
    mock_run.return_value = MagicMock(returncode=0)
    
    run_beets_import(file_path)
    
    mock_run.assert_called_once_with(["beet", "import", file_path], check=True)


@patch('subprocess.run')
def test_run_beets_import_with_different_file_types(mock_run):
    """Test beets import with different file types."""
    test_cases = [
        "/path/to/song.flac",
        "/path/to/track.ogg", 
        "/path/to/album.m4a",
        "/path/to/collection.wav"
    ]
    
    for file_path in test_cases:
        run_beets_import(file_path)
        mock_run.assert_called_with(["beet", "import", file_path], check=True)


@patch('subprocess.run')
def test_run_beets_import_with_spaces_in_path(mock_run):
    """Test beets import with file paths containing spaces."""
    file_path = "/path/to/my music/song with spaces.mp3"
    
    run_beets_import(file_path)
    
    mock_run.assert_called_once_with(["beet", "import", file_path], check=True)


@patch('subprocess.run')
def test_run_beets_import_subprocess_error(mock_run):
    """Test that subprocess.CalledProcessError is raised when beets fails."""
    file_path = "/path/to/corrupted.mp3"
    mock_run.side_effect = subprocess.CalledProcessError(1, "beet")
    
    try:
        run_beets_import(file_path)
        assert False, "Expected subprocess.CalledProcessError to be raised"
    except subprocess.CalledProcessError:
        pass  # Expected behavior
    
    mock_run.assert_called_once_with(["beet", "import", file_path], check=True)


@patch('subprocess.run')
def test_run_beets_import_with_unicode_path(mock_run):
    """Test beets import with unicode characters in file path."""
    file_path = "/path/to/música/canción.mp3"
    
    run_beets_import(file_path)
    
    mock_run.assert_called_once_with(["beet", "import", file_path], check=True)
