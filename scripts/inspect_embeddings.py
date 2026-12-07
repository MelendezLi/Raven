
from pathlib import Path
import numpy as np

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = PROJECT_ROOT / "data" / "sample"

# Inspect academic embeddings
academic = np.load(
    DATA_DIR / "academic_embeddings.npz",
    allow_pickle=True
)

print("ACADEMIC EMBEDDINGS")
print("Available fields:", academic.files)

for field in academic.files:
    print(f"{field}: shape={academic[field].shape}, dtype={academic[field].dtype}")

# Inspect book embeddings
books = np.load(
    DATA_DIR / "book_embeddings.npz",
    allow_pickle=True
)

print("\nBOOK EMBEDDINGS")
print("Available fields:", books.files)

for field in books.files:
    print(f"{field}: shape={books[field].shape}, dtype={books[field].dtype}")
