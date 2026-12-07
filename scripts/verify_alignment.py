
from pathlib import Path
import numpy as np
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = PROJECT_ROOT / "data" / "sample"
PROCESSED_DIR = PROJECT_ROOT / "data" / "processed"

# Load prepared datasets
academic_df = pd.read_csv(
    PROCESSED_DIR / "academic_papers_prepared.csv"
)

books_df = pd.read_csv(
    PROCESSED_DIR / "book_reviews_prepared.csv"
)

# Load embedding files
academic_data = np.load(
    DATA_DIR / "academic_embeddings.npz",
    allow_pickle=True
)

book_data = np.load(
    DATA_DIR / "book_embeddings.npz",
    allow_pickle=True
)

# Compare IDs
academic_csv_ids = academic_df["paper_id"].astype(str).tolist()
academic_embedding_ids = academic_data["record_ids"].astype(str).tolist()

book_csv_ids = books_df["book_id"].astype(str).tolist()
book_embedding_ids = book_data["record_ids"].astype(str).tolist()

# Verify alignment
print("ACADEMIC DATA")
print("CSV records:", len(academic_csv_ids))
print("Embedding records:", len(academic_embedding_ids))
print("IDs match in order:", academic_csv_ids == academic_embedding_ids)

print("\nBOOK DATA")
print("CSV records:", len(book_csv_ids))
print("Embedding records:", len(book_embedding_ids))
print("IDs match in order:", book_csv_ids == book_embedding_ids)
