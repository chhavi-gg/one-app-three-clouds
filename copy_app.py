"""Each cloud uploads one folder, so app.py has to be inside it. Run this before you deploy."""
import shutil
from pathlib import Path

HERE = Path(__file__).parent
for cloud in ["aws", "azure", "google"]:
    shutil.copy(HERE / "app.py", HERE / cloud / "app.py")
    print(f"Copied app.py to {cloud}/")
