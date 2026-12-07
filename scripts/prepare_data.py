
from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = PROJECT_ROOT / "data" / "sample"
PROCESSED_DIR = PROJECT_ROOT / "data" / "processed"

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

# Load datasets
academic_df = pd.read_csv(DATA_DIR / "academic_papers.csv")
books_df = pd.read_csv(DATA_DIR / "book_reviews.csv")

# Prepare academic text
academic_df["embedding_text"] = (
    "Title: " + academic_df["title"].astype(str)
    + "\nAbstract: " + academic_df["abstract"].astype(str)
)

# Prepare book and review text
books_df["embedding_text"] = (
    "Title: " + books_df["title"].astype(str)
    + "\nGenre: " + books_df["genres"].astype(str)
    + "\nReview: " + books_df["review_text"].astype(str)
)

# Save prepared datasets
academic_df.to_csv(
    PROCESSED_DIR / "academic_papers_prepared.csv",
    index=False
)

books_df.to_csv(
    PROCESSED_DIR / "book_reviews_prepared.csv",
    index=False
)

# Display examples
print("Academic embedding text:")
print(academic_df["embedding_text"].iloc[0])

print("\nBook embedding text:")
print(books_df["embedding_text"].iloc[0])

print("\nPrepared datasets:")
print(f"Academic records: {len(academic_df)}")
print(f"Book records: {len(books_df)}")
