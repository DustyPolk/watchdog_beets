from unittest.mock import patch
from services.beets_runner import run_beets_import

@patch("subprocess.run")
def test_run_beets_import(mock_run):
    file_path = "/path/to/music.mp3"
    run_beets_import(file_path)
    mock_run.assert_called_once_with(["beet", "import", file_path], check=True)
