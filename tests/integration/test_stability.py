import time
from pathlib import Path
from services.stability import is_file_stable

def test_file_stability(tmp_path: Path):
    test_file = tmp_path / "test_file.txt"

    # 1. File just created, should be unstable initially
    test_file.write_text("initial content")
    assert not is_file_stable(test_file, 1)

    # 2. After waiting, it should become stable
    time.sleep(1.1)
    assert is_file_stable(test_file, 1)

    # 3. After modification, it should be unstable again
    test_file.write_text("modified content")
    assert not is_file_stable(test_file, 1)

    # 4. And stable again after a wait
    time.sleep(1.1)
    assert is_file_stable(test_file, 1)
