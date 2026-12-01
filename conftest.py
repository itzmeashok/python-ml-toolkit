import sys
import pytest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / "src"))
pytest_plugins = ["pytest_asyncio"]
