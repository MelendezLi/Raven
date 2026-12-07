
from pathlib import Path
import pandas as pd

# Locate the sample data folder
PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = PROJECT_ROOT / "data" / "sample"

# Load both datasets
academic_df = pd.read_csv(DATA_DIR / "academic_papers.csv")
books_df = pd.read_csv(DATA_DIR / "book_reviews.csv")

# Inspect academic research data
print("\n===== ACADEMIC RESEARCH DATA =====")
print("Shape:", academic_df.shape)
print("\nColumns:")
print(academic_df.columns.tolist())
print("\nFirst 3 records:")
print(academic_df.head(3).to_string(index=False))

# Inspect books and reviews data
print("\n===== BOOKS & REVIEWS DATA =====")
print("Shape:", books_df.shape)
print("\nColumns:")
print(books_df.columns.tolist())
print("\nFirst 3 records:")
print(books_df.head(3).to_string(index=False))

# Check missing values
print("\n===== MISSING VALUES =====")
print("\nAcademic:")
print(academic_df.isnull().sum())

print("\nBooks:")
print(books_df.isnull().sum())

# Check duplicate IDs
print("\n===== DUPLICATE IDs =====")
print("Academic:", academic_df["paper_id"].duplicated().sum())
print("Books:", books_df["book_id"].duplicated().sum())
