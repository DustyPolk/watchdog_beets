
# Quickstart: Automated Beets Importer

## Setup

1.  **Install Python 3.11**
2.  **Install dependencies**:
    ```bash
    pip install watchdog
    ```
3.  **Create a configuration file `config.ini`**:
    ```ini
    [watcher]
    directory = ~/Music/downloads
    extensions = .mp3, .flac, .ogg, .m4a
    stability_threshold = 5
    failed_imports_dir = ~/Music/failed_imports
    ```
4.  **Run the script**:
    ```bash
    python import_watcher.py
    ```

## Testing

1.  Add a music file (e.g., `my_song.mp3`) to the directory specified in `config.ini`.
2.  Observe the console output of the script. It should detect the new file and, after the stability threshold, log that it is running `beets import`.
3.  Verify that the `beets import` command was successful.
4.  Add a non-music file (e.g., `album_art.jpg`) to the directory.
5.  Verify that the script ignores the non-music file.
6.  Simulate a download by slowly writing to a file in the directory.
7.  Verify that the script waits for the file to be stable before importing it.
