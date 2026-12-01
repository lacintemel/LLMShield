"""Exercise the installed CLI in a private, disposable history database."""
import json
import os
import subprocess
import tempfile
from pathlib import Path


def main():
    with tempfile.TemporaryDirectory() as stage:
        env = dict(os.environ, LLMSHIELD_DB=str(Path(stage)/"history.db"))

        def command(*args, expected=0):
            result = subprocess.run(["llmshield", *args], env=env, capture_output=True, text=True)
            if result.returncode != expected:
                raise RuntimeError(f"Unexpected status {result.returncode}: {result.stderr}")
            return result.stdout

        secure = json.loads(command("scan"))["id"]
        assert json.loads(command("gate", secure))["passed"]
        fixture = Path(__file__).parents[1]/"examples/conversation.json"
        mixed = json.loads(command("review", str(fixture)))["id"]
        assert not json.loads(command("gate", mixed, expected=1))["passed"]
        assert "Violating turns: 3." in command("report", mixed, "--format", "markdown")
        command("gate", mixed, "--min-coverage", "101", expected=2)


if __name__ == "__main__":
    main()
