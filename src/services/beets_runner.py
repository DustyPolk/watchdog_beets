import subprocess

def run_beets_import(file_path):
    """
    Runs the beets import command on the specified file.
    """
    subprocess.run(["beet", "import", file_path], check=True)