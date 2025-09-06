import time
import configparser
import os
import logging
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
from services.stability import is_file_stable
from services.beets_runner import run_beets_import

class NewFileHandler(FileSystemEventHandler):
    def __init__(self, config):
        self.config = config
        self.extensions = [ext.strip() for ext in config.get("watcher", "extensions").split(",")]
        self.stability_threshold = config.getint("watcher", "stability_threshold")
        self.logger = logging.getLogger(__name__)

    def on_created(self, event):
        if event.is_directory:
            return

        if any(event.src_path.endswith(ext) for ext in self.extensions):
            self.logger.info(f"New file detected: {event.src_path}")
            while not is_file_stable(event.src_path, self.stability_threshold):
                time.sleep(1)
            
            self.logger.info(f"File is stable, importing: {event.src_path}")
            try:
                run_beets_import(event.src_path)
                self.logger.info(f"Successfully imported {event.src_path}")
            except Exception as e:
                self.logger.error(f"Failed to import {event.src_path}: {e}")
                # Move failed file to failed_imports directory if configured
                self._handle_failed_import(event.src_path, e)

    def _handle_failed_import(self, file_path, error):
        """Handle failed import by moving file to failed_imports directory."""
        try:
            failed_imports_dir = os.path.expanduser(
                self.config.get("watcher", "failed_imports_dir", fallback="")
            )
            if failed_imports_dir:
                os.makedirs(failed_imports_dir, exist_ok=True)
                import shutil
                filename = os.path.basename(file_path)
                dest_path = os.path.join(failed_imports_dir, filename)
                shutil.move(file_path, dest_path)
                self.logger.info(f"Moved failed import to: {dest_path}")
        except Exception as move_error:
            self.logger.error(f"Failed to move file to failed_imports directory: {move_error}")

def setup_logging(config):
    """Setup structured logging configuration."""
    log_level = config.get("logging", "level", fallback="INFO")
    log_format = config.get("logging", "format", raw=True, fallback="%(asctime)s - %(name)s - %(levelname)s - %(message)s")
    
    logging.basicConfig(
        level=getattr(logging, log_level.upper()),
        format=log_format,
        handlers=[
            logging.StreamHandler(),
            logging.FileHandler("beets_watcher.log")
        ]
    )

def setup_observer(config):
    directory = os.path.expanduser(config.get("watcher", "directory"))
    logger = logging.getLogger(__name__)
    logger.info(f"Watching directory: {directory}")
    event_handler = NewFileHandler(config)
    observer = Observer()
    observer.schedule(event_handler, directory, recursive=True)
    return observer

def start_watching(observer, stop_event=None):
    logger = logging.getLogger(__name__)
    observer.start()
    logger.info("File watcher started")
    try:
        while not stop_event or not stop_event.is_set():
            time.sleep(1)
    except KeyboardInterrupt:
        logger.info("Received keyboard interrupt, shutting down...")
    finally:
        observer.stop()
        observer.join()
        logger.info("File watcher stopped")

def main(config_path="config.ini"):
    config = configparser.ConfigParser()
    config.read(config_path)
    setup_logging(config)
    logger = logging.getLogger(__name__)
    logger.info("Starting beets watcher")
    
    try:
        observer = setup_observer(config)
        start_watching(observer)
    except Exception as e:
        logger.error(f"Fatal error: {e}")
        raise

if __name__ == "__main__":
    main()
