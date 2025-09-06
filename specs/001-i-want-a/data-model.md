
# Data Model: Automated Beets Importer

## Entities

### MonitoredFile

Represents a file in the watched directory.

*   **Fields**:
    *   `path` (string): The absolute path to the file.
    *   `size` (integer): The size of the file in bytes.
    *   `last_modified` (datetime): The last modification time of the file.
*   **State Transitions**:
    *   `unstable`: The file is currently being written to.
    *   `stable`: The file has not been modified for a certain period and is ready for import.
