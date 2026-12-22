
import sys
from pathlib import Path

sys.path.insert(
    0,
    str(Path(__file__).parent / "src")
)

from fastapi_mongodb_crud.main import app
