from unittest.mock import patch, MagicMock
from cli import main
import configparser

# Test that main() sets up and starts the watching
@patch("cli.main.setup_observer")
@patch("cli.main.start_watching")
@patch("cli.main.setup_logging")
def test_main(mock_setup_logging, mock_start_watching, mock_setup_observer):
    main.main()
    mock_setup_logging.assert_called_once()
    mock_setup_observer.assert_called_once()
    mock_start_watching.assert_called_once()

# Test the setup of the observer separately
def test_setup_observer(tmp_path):
    config = configparser.ConfigParser()
    config.add_section("watcher")
    config.set("watcher", "directory", str(tmp_path))
    config.set("watcher", "extensions", ".mp3")
    config.set("watcher", "stability_threshold", "1")

    observer = main.setup_observer(config)
    assert observer is not None
    # Check that the observer is configured correctly
    assert len(observer._handlers) == 1