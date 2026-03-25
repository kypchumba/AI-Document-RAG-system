from pathlib import Path
import sys


BASE_DIR = Path(__file__).resolve().parent
for vendor_name in reversed(("vendor_local", ".vendor2", ".vendor")):
    vendor_dir = BASE_DIR / vendor_name
    if vendor_dir.exists():
        sys.path.insert(0, str(vendor_dir))
