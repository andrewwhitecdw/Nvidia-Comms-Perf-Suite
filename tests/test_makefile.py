"""Regression test: Makefile .PHONY declarations."""
import os
import subprocess
from pathlib import Path


def test_build_target_is_phony():
    """The 'build' target must be declared .PHONY so it runs even if build/ exists."""
    makefile = Path(__file__).resolve().parent.parent / "Makefile"
    content = makefile.read_text()
    # Find the .PHONY line
    phony_lines = [line for line in content.splitlines() if line.strip().startswith(".PHONY:")]
    assert phony_lines, "No .PHONY declaration found in Makefile"
    # Collect all targets declared as .PHONY
    phony_targets = set()
    for line in phony_lines:
        phony_line = line.strip()
        if phony_line.startswith(".PHONY:"):
            targets = phony_line.split(":", 1)[1].strip().split()
            phony_targets.update(targets)
    assert "build" in phony_targets, (
        f"'build' not in .PHONY declarations. Found: {phony_targets}"
    )
    assert "generate-docs" in phony_targets, (
        f"'generate-docs' not in .PHONY declarations. Found: {phony_targets}"
    )


def test_build_target_always_runs(tmp_path):
    """Even if a 'build' directory exists, make build should attempt to run."""
