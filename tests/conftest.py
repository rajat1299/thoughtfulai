from pathlib import Path
import sys

# check project root is importable in tests when running.
sys.path.append(str(Path(__file__).resolve().parents[1]))
