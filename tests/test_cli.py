import subprocess
import sys


def test_update_logs_progress(tmp_path):
    # Run in a subprocess: pytest's own log capture would hide the problem.
    requirements = tmp_path / "requirements.txt"
    requirements.write_text("")
    result = subprocess.run(
        [
            sys.executable,
            "-c",
            "from slushy_build.cli import app; app()",
            "update",
            "-r",
            str(requirements),
            "--output-dir",
            str(tmp_path / "output"),
            "--no-update-pipeline",
        ],
        capture_output=True,
        text=True,
        cwd=tmp_path,
    )
    assert result.returncode == 0, result.stderr
    assert "Loaded 0 source packages\n" in result.stderr
    assert "No build dependencies found\n" in result.stderr
