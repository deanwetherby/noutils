from __future__ import annotations

import subprocess
import sys


def test_cli_module_invocation_with_ban_override() -> None:
    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "noutils",
            "--ban",
            "common",
            "common.py",
            "image_helper.py",
        ],
        capture_output=True,
        text=True,
        check=False,
    )

    assert result.returncode == 1
    assert "common.py: filename contains banned keyword 'common'" in result.stdout
    assert "image_helper.py" not in result.stdout
