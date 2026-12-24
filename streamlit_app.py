"""Starter: unpacks the project zip next to this file and runs its dashboard."""
import os, runpy, sys, tempfile, zipfile
from pathlib import Path

archive = next(Path(__file__).resolve().parent.glob("gtf_eye_mega*.zip"))
target = Path(tempfile.gettempdir()) / f"eye_{archive.stat().st_size}"
root = target / "gtf_eye_mega"
if not (root / "app.py").exists():
    zipfile.ZipFile(archive).extractall(target)
os.chdir(root)
if str(root) not in sys.path:
    sys.path.insert(0, str(root))
runpy.run_path(str(root / "app.py"), run_name="__main__")
