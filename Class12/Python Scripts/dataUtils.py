from pathlib import Path
import pandas as pd

# ---------------- PROJECT CONSTANTS ----------------

BASE_DIR = Path(__file__).resolve().parent.parent
CSV_ENCODING = "latin1"

# ---------------- GENERIC CSV LOADER ----------------

def loadCsv(relativePath):
    """
    Load a CSV file using a path relative to project root
    """
    csvPath = BASE_DIR / relativePath
    return pd.read_csv(csvPath, encoding=CSV_ENCODING)
