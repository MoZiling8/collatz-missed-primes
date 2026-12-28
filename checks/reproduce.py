"""Verify a clean distribution and run the checks with the standard library."""

from pathlib import Path
import difflib
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]


def run(script, reference=None):
    print("Running", script, flush=True)
    command = [sys.executable, "-I", "-B", "-S", "-X", "utf8", "checks/" + script]
    process = subprocess.run(
        command, cwd=ROOT, stdout=subprocess.PIPE, encoding="utf-8", check=True
    )
    print(process.stdout, end="", flush=True)
    if reference:
        expected = (ROOT / "checks" / reference).read_text(encoding="utf-8")
        if process.stdout.splitlines() != expected.splitlines():
            diff = difflib.unified_diff(
                expected.splitlines(),
                process.stdout.splitlines(),
                fromfile=reference,
                tofile=script,
                lineterm="",
            )
            raise SystemExit("\n".join(diff))


if __name__ == "__main__":
    run("integrity.py")
    run("verify.py", "checks.txt")
    print("PASS. All recorded outputs match.")
