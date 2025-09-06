import os
import time

def is_file_stable(file_path, stability_threshold):
    """
    Checks if a file is stable by checking if the time since the last
    modification is greater than the stability threshold.
    """
    try:
        mtime = os.path.getmtime(file_path)
        return (time.time() - mtime) > stability_threshold
    except FileNotFoundError:
        return False
