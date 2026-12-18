import hashlib
import os
from pathlib import Path

folder = Path("monitor_me")

def compute_file_hash(file_path):
    # computes the sha 256 hash of a file
    with open(file_path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()

def scan_folder():
    # stores file hashes in a dictionary
    file_hashes = {}
    # find every file in folder and subfolders
    for file_path in folder.rglob("*"):
        if file_path.is_file():
            file_hash = compute_file_hash(file_path)
            file_hashes[str(file_path)] = file_hash
    return file_hashes
            


