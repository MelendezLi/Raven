
from pathlib import Path

import numpy as np
import pandas as pd
import psycopg
from pgvector import Vector
from pgvector.psycopg import register_vector


# Project paths
PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = PROJECT_ROOT / "data" / "sample"
PROCESSED_DIR = PROJECT_ROOT / "data" / "processed"


def clean_value(value):
    """Convert pandas missing values into Python None."""
    if pd.isna(value):
        return None
    return value


def load_academic_data(cursor):
    """Load academic papers and their embeddings."""

    df = pd.read_csv(
        PROCESSED_DIR / "academic_papers_prepared.csv"
    )

    embedding_data = np.load(
        DATA_DIR / "academic_embeddings.npz",
        allow_pickle=True
    )

    record_ids = embedding_data["record_ids"].astype(str)
    embeddings = embedding_data["embeddings"]

    if len(df) != len(record_ids):
        raise ValueError("Academic record and embedding counts differ.")

    if df["paper_id"].astype(str).tolist() != record_ids.tolist():
        raise ValueError("Academic record IDs do not match.")

    records = []

    for i, row in df.iterrows():
        published_date = pd.to_datetime(
            row["published_date"], errors="coerce"
        )
        updated_date = pd.to_datetime(
            row["updated_date"], errors="coerce"
        )

        records.append((
            str(row["paper_id"]),
            clean_value(row["title"]),
            clean_value(row["authors"]),
            clean_value(row["abstract"]),
            clean_value(row["categories"]),
            clean_value(row["subject_area"]),
            None if pd.isna(published_date) else published_date.date(),
            None if pd.isna(updated_date) else updated_date.date(),
            clean_value(row["source"]),
            bool(row["is_synthetic"]),
            Vector(embeddings[i].tolist())
        ))

    cursor.executemany(
        """
        INSERT INTO academic_papers (
            paper_id, title, authors, abstract, categories,
            subject_area, published_date, updated_date,
            source, is_synthetic, embedding
        )
        VALUES (
            %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s
        )
        ON CONFLICT (paper_id) DO UPDATE SET
            title = EXCLUDED.title,
            authors = EXCLUDED.authors,
            abstract = EXCLUDED.abstract,
            categories = EXCLUDED.categories,
            subject_area = EXCLUDED.subject_area,
            published_date = EXCLUDED.published_date,
            updated_date = EXCLUDED.updated_date,
            source = EXCLUDED.source,
            is_synthetic = EXCLUDED.is_synthetic,
            embedding = EXCLUDED.embedding
        """,
        records
    )

    print(f"Academic papers loaded: {len(records)}")


def load_book_data(cursor):
    """Load books, reviews, and their embeddings."""

    df = pd.read_csv(
        PROCESSED_DIR / "book_reviews_prepared.csv"
    )

    embedding_data = np.load(
        DATA_DIR / "book_embeddings.npz",
        allow_pickle=True
    )

    record_ids = embedding_data["record_ids"].astype(str)
    embeddings = embedding_data["embeddings"]

    if len(df) != len(record_ids):
        raise ValueError("Book record and embedding counts differ.")

    if df["book_id"].astype(str).tolist() != record_ids.tolist():
        raise ValueError("Book record IDs do not match.")

    records = []

    for i, row in df.iterrows():
        records.append((
            str(row["book_id"]),
            clean_value(row["title"]),
            clean_value(row["authors"]),
            clean_value(row["average_rating"]),
            clean_value(row["ratings_count"]),
            clean_value(row["text_reviews_count"]),
            clean_value(row["publisher"]),
            clean_value(row["publication_year"]),
            clean_value(row["genres"]),
            clean_value(row["review_id"]),
            clean_value(row["reviewer_id"]),
            clean_value(row["review_text"]),
            clean_value(row["review_rating"]),
            clean_value(row["source"]),
            bool(row["is_synthetic"]),
            Vector(embeddings[i].tolist())
        ))

    cursor.executemany(
        """
        INSERT INTO book_reviews (
            book_id, title, authors, average_rating,
            ratings_count, text_reviews_count, publisher,
            publication_year, genres, review_id, reviewer_id,
            review_text, review_rating, source, is_synthetic,
            embedding
        )
        VALUES (
            %s, %s, %s, %s, %s, %s, %s, %s,
            %s, %s, %s, %s, %s, %s, %s, %s
        )
        ON CONFLICT (book_id) DO UPDATE SET
            title = EXCLUDED.title,
            authors = EXCLUDED.authors,
            average_rating = EXCLUDED.average_rating,
            ratings_count = EXCLUDED.ratings_count,
            text_reviews_count = EXCLUDED.text_reviews_count,
            publisher = EXCLUDED.publisher,
            publication_year = EXCLUDED.publication_year,
            genres = EXCLUDED.genres,
            review_id = EXCLUDED.review_id,
            reviewer_id = EXCLUDED.reviewer_id,
            review_text = EXCLUDED.review_text,
            review_rating = EXCLUDED.review_rating,
            source = EXCLUDED.source,
            is_synthetic = EXCLUDED.is_synthetic,
            embedding = EXCLUDED.embedding
        """,
        records
    )

    print(f"Book records loaded: {len(records)}")


def main():
    print("Connecting to Raven database...")

    with psycopg.connect("dbname=raven") as connection:
        register_vector(connection)

        with connection.cursor() as cursor:
            load_academic_data(cursor)
            load_book_data(cursor)

            cursor.execute("SELECT COUNT(*) FROM academic_papers")
            academic_count = cursor.fetchone()[0]

            cursor.execute("SELECT COUNT(*) FROM book_reviews")
            book_count = cursor.fetchone()[0]

    print("\nDatabase loading complete.")
    print(f"Academic papers in database: {academic_count}")
    print(f"Book records in database: {book_count}")
    print(f"Total records: {academic_count + book_count}")


if __name__ == "__main__":
    main()
