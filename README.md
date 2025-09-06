# Beets Watcher

A Python script that automatically watches a directory for new music files and imports them into your beets library once they're fully downloaded.

## Features

- **Automatic File Detection**: Monitors a specified directory for new music files
- **Stability Checking**: Waits for files to be completely downloaded before importing
- **Configurable**: Customizable directory paths, file extensions, and stability thresholds
- **Error Handling**: Robust error handling with failed import management
- **Structured Logging**: Comprehensive logging to both console and file
- **Cross-Platform**: Works on Windows, macOS, and Linux

## Requirements

- Python 3.11+
- [beets](https://beets.io/) music library manager
- `watchdog` Python package

## Installation

1. Clone or download this repository
2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Make sure beets is installed and configured on your system
4. Configure the script using `config.ini` (see Configuration section)

## Configuration

Edit the `config.ini` file to customize the behavior:

```ini
[watcher]
directory = ~/Music/downloads
extensions = .mp3, .flac, .ogg, .m4a
stability_threshold = 5
failed_imports_dir = ~/Music/failed_imports

[logging]
level = INFO
format = %(asctime)s - %(name)s - %(levelname)s - %(message)s
```

### Configuration Options

- **directory**: The directory to watch for new files (supports `~` for home directory)
- **extensions**: Comma-separated list of file extensions to monitor
- **stability_threshold**: Number of seconds to wait after a file stops changing before considering it stable
- **failed_imports_dir**: Directory to move files that fail to import (optional)
- **level**: Logging level (DEBUG, INFO, WARNING, ERROR, CRITICAL)
- **format**: Log message format string

## Usage

### Basic Usage

Run the script from the project directory:

```bash
python -m src.cli.main
```

Or if you've installed it as a package:

```bash
python -m beets_watcher
```

### Running in the Background

On Unix-like systems, you can run it in the background:

```bash
nohup python -m src.cli.main > beets_watcher.out 2>&1 &
```

### Stopping the Script

Press `Ctrl+C` to gracefully stop the watcher.

## How It Works

1. **File Monitoring**: The script uses the `watchdog` library to monitor the specified directory for new files
2. **Extension Filtering**: Only files with configured extensions are processed
3. **Stability Check**: The script waits for a file to remain unchanged for the specified threshold period
4. **Beets Import**: Once stable, the file is imported using the `beet import` command
5. **Error Handling**: Failed imports are logged and optionally moved to a failed imports directory

## File Types Supported

The script supports all file types that beets can handle, including:
- MP3 (.mp3)
- FLAC (.flac)
- OGG (.ogg)
- M4A (.m4a)
- WAV (.wav)
- And more (configurable via extensions)

## Logging

The script creates detailed logs in two places:
- **Console**: Real-time output showing file detection and import status
- **File**: `beets_watcher.log` in the current directory with full log history

Log levels can be configured in `config.ini` to control verbosity.

## Error Handling

The script includes robust error handling for common scenarios:
- **File Access Errors**: Handles permission issues and file locks
- **Beets Command Failures**: Logs errors and optionally moves failed files
- **Directory Monitoring Issues**: Gracefully handles directory access problems
- **Configuration Errors**: Provides clear error messages for invalid configuration

## Development

### Running Tests

The project includes comprehensive tests:

```bash
# Run all tests
pytest

# Run specific test categories
pytest tests/unit/          # Unit tests
pytest tests/integration/   # Integration tests

# Run with coverage
pytest --cov=src
```

### Test Structure

- **Unit Tests**: Test individual components in isolation
- **Integration Tests**: Test component interactions
- **End-to-End Tests**: Test the complete workflow

### Project Structure

```
src/
├── cli/           # Command-line interface
├── models/        # Data models
└── services/      # Core business logic

tests/
├── unit/          # Unit tests
└── integration/   # Integration and end-to-end tests
```

## Troubleshooting

### Common Issues

1. **"beet: command not found"**
   - Ensure beets is installed and in your PATH
   - Test by running `beet --version`

2. **Permission Denied Errors**
   - Check that the script has read/write access to the watched directory
   - Ensure the failed_imports_dir is writable

3. **Files Not Being Detected**
   - Verify the directory path in config.ini
   - Check that file extensions match your music files
   - Ensure the stability_threshold isn't too high

4. **Import Failures**
   - Check beets configuration and database
   - Review the log file for specific error messages
   - Verify file integrity

### Debug Mode

Enable debug logging for more detailed information:

```ini
[logging]
level = DEBUG
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Add tests for new functionality
4. Ensure all tests pass
5. Submit a pull request

## License

This project is open source. See the license file for details.

## Support

For issues and questions:
1. Check the troubleshooting section
2. Review the log files
3. Open an issue with detailed information about your setup and the problem
