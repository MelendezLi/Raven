
from sentence_transformers import SentenceTransformer
import psycopg
from psycopg.rows import dict_row
from pgvector import Vector
from pgvector.psycopg import register_vector


MODEL_NAME = "ibm-granite/granite-embedding-small-english-r2"
DATABASE_URL = "dbname=raven"

# Load the model only once per Python session.
_model = None


def load_model():
    """Load IBM Granite when it is first needed."""
    global _model

    if _model is None:
        print("Loading IBM Granite embedding model...")
        _model = SentenceTransformer(MODEL_NAME)
        print("Model loaded successfully.")

    return _model


def create_query_embedding(query):
    """Convert a user's search query into a 384-dimensional vector."""
    model = load_model()

    embedding = model.encode(
        query,
        convert_to_numpy=True
    )

    return embedding


def search_academic(query, limit=5):
    """Search academic papers using cosine distance."""

    if not query.strip():
        raise ValueError("Search query cannot be empty.")

    if limit < 1:
        raise ValueError("Limit must be at least 1.")

    query_embedding = create_query_embedding(query)
    query_vector = Vector(query_embedding.tolist())

    sql = """
        SELECT
            paper_id,
            title,
            authors,
            abstract,
            categories,
            subject_area,
            published_date,
            embedding <=> %s AS distance
        FROM academic_papers
        WHERE embedding IS NOT NULL
        ORDER BY embedding <=> %s
        LIMIT %s;
    """

    with psycopg.connect(
        DATABASE_URL,
        row_factory=dict_row
    ) as connection:

        register_vector(connection)

        with connection.cursor() as cursor:
            cursor.execute(
                sql,
                (query_vector, query_vector, limit)
            )

            results = cursor.fetchall()

    # Convert cosine distance into a similarity score.
    for result in results:
        result["similarity"] = 1 - float(result["distance"])

    return results


def search_books(query, limit=5):
    """Search books and reviews using cosine distance."""

    if not query.strip():
        raise ValueError("Search query cannot be empty.")

    if limit < 1:
        raise ValueError("Limit must be at least 1.")

    query_embedding = create_query_embedding(query)
    query_vector = Vector(query_embedding.tolist())

    sql = """
        SELECT
            book_id,
            title,
            authors,
            genres,
            review_text,
            review_rating,
            publication_year,
            embedding <=> %s AS distance
        FROM book_reviews
        WHERE embedding IS NOT NULL
        ORDER BY embedding <=> %s
        LIMIT %s;
    """

    with psycopg.connect(
        DATABASE_URL,
        row_factory=dict_row
    ) as connection:

        register_vector(connection)

        with connection.cursor() as cursor:
            cursor.execute(
                sql,
                (query_vector, query_vector, limit)
            )

            results = cursor.fetchall()

    for result in results:
        result["similarity"] = 1 - float(result["distance"])

    return results
