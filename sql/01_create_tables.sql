
-- Raven: Create the database tables
-- Embedding model: IBM Granite Embedding Small English R2
-- Vector dimensions: 384

CREATE TABLE IF NOT EXISTS academic_papers (
    paper_id TEXT PRIMARY KEY,
    title TEXT NOT NULL,
    authors TEXT,
    abstract TEXT,
    categories TEXT,
    subject_area TEXT,
    published_date DATE,
    updated_date DATE,
    source TEXT,
    is_synthetic BOOLEAN DEFAULT TRUE,
    embedding VECTOR(384)
);

CREATE TABLE IF NOT EXISTS book_reviews (
    book_id TEXT PRIMARY KEY,
    title TEXT NOT NULL,
    authors TEXT,
    average_rating DOUBLE PRECISION,
    ratings_count INTEGER,
    text_reviews_count INTEGER,
    publisher TEXT,
    publication_year INTEGER,
    genres TEXT,
    review_id TEXT,
    reviewer_id TEXT,
    review_text TEXT,
    review_rating DOUBLE PRECISION,
    source TEXT,
    is_synthetic BOOLEAN DEFAULT TRUE,
    embedding VECTOR(384)
);
