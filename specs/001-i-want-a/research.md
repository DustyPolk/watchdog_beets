
# Research: Automated Beets Importer

## How to detect when a file is fully downloaded

*   **Decision**: Check the file's size and modification time. If the size doesn't change for a certain period (e.g., 5 seconds), we consider it stable.
*   **Rationale**: This is a common and simple heuristic to avoid acting on files that are still being written. It's not foolproof, but it's good enough for this use case.

## How to make the script configurable

*   **Decision**: The script will be configurable via a simple configuration file (`config.ini`).
*   **Rationale**: This addresses FR-004 and makes the script more flexible. The user can change the watch directory, the stability threshold, and other parameters without modifying the code.

## How to handle non-music files

*   **Decision**: Non-music files will be ignored. The script will check the file extension against a configurable list of common music file extensions.
*   **Rationale**: This addresses FR-005.

## How to handle `beets import` failures

*   **Decision**: If `beets import` fails, the error will be logged, and the file will be moved to a `failed_imports` directory.
*   **Rationale**: This addresses FR-006 and prevents retrying failed imports indefinitely. The user can inspect the failed imports and manually retry them later.
