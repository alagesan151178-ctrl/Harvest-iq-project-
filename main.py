import pandas as pd
import hashlib
import sqlite3
from pathlib import Path

print("LogicVeda Transaction Data Loading Project")

def calculate_checksum(file_path):
    sha = hashlib.sha256()

    with open(file_path, "rb") as file:
        for chunk in iter(lambda: file.read(4096), b""):
            sha.update(chunk)

    return sha.hexdigest()

print("Project initialized successfully!")
