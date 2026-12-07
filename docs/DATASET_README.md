# Raven synthetic prototype datasets

These datasets contain fictional records created for the Raven semantic-search prototype.
They are inspired by common metadata structures used in arXiv-style research-paper
collections and Goodreads-style book/review collections. They are **not** real arXiv
papers, books, authors, reviewers, or Goodreads user reviews.

## Files

- `academic_papers.csv`: 100 fictional research-paper records.
- `book_reviews.csv`: 100 fictional book/review records.

## Academic research fields

| Field | Description |
|---|---|
| `paper_id` | Synthetic stable ID (`SYN-ARXIV-...`) |
| `title` | Fictional paper title |
| `authors` | Fictional author names, separated by semicolons |
| `abstract` | Short, fictional abstract |
| `categories` | arXiv-inspired subject category code |
| `subject_area` | Readable subject area |
| `published_date` | Fictional publication date |
| `updated_date` | Fictional update date |
| `source` | Synthetic-source label |
| `is_synthetic` | Always `True` |

## Books and reviews fields

| Field | Description |
|---|---|
| `book_id` | Synthetic stable book ID (`SYN-GR-...`) |
| `title` | Fictional book title |
| `authors` | Fictional author name |
| `average_rating` | Synthetic average rating |
| `ratings_count` | Synthetic rating count |
| `text_reviews_count` | Synthetic text-review count |
| `publisher` | Fictional publisher |
| `publication_year` | Synthetic publication year |
| `genres` | Fictional book genre |
| `review_id` | Synthetic review ID |
| `reviewer_id` | Synthetic reviewer ID |
| `review_text` | Fictional review text |
| `review_rating` | Synthetic individual review rating |
| `source` | Synthetic-source label |
| `is_synthetic` | Always `True` |

## Notes for semantic search

For the academic collection, embed a combined text field such as `title + abstract`.
For the books collection, embed `title + genres + review_text` (and optionally author).
Keep the metadata columns separately so search results can display titles, authors,
dates, categories/genres, and ratings.

The IDs are intentionally prefixed with `SYN` to make their synthetic origin obvious.
The generated data is small by design: it is intended for demonstrating ingestion,
embedding generation, PostgreSQL/pgvector storage, similarity search, and filtering,
not for evaluating production retrieval quality.
