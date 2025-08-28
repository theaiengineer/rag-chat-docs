import os, sys
from pathlib import Path
from subprocess import run
import pytest

@pytest.mark.skipif(not os.environ.get("OPENAI_API_KEY"), reason="No API key set")
def test_inference_runs():
    ROOT = Path(__file__).resolve().parents[1]
    cmd = [sys.executable, str(ROOT / "src" / "inference.py"), "--prompt", "Say hi"]
    run(cmd, check=True)
