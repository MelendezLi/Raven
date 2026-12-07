
-- Raven: Create vector indexes
-- Index type: HNSW
-- Distance metric: Cosine distance

CREATE INDEX IF NOT EXISTS academic_papers_embedding_idx
ON academic_papers
USING hnsw (embedding vector_cosine_ops);

CREATE INDEX IF NOT EXISTS book_reviews_embedding_idx
ON book_reviews
USING hnsw (embedding vector_cosine_ops);
