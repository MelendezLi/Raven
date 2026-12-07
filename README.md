# Raven

**A Semantic Search Platform for Academic Research and Books & Reviews**

Raven is a semantic search application that helps users discover information based on meaning and contextual similarity rather than relying exclusively on exact keyword matches.

The application supports two collections:

- **Academic Research:** Search synthetic academic paper records using natural-language queries.
- **Books & Reviews:** Search synthetic book and reader-review records using natural-language queries.

Raven generates text embeddings with IBM Granite and stores them in PostgreSQL using the pgvector extension.

## 1. Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Embedding Model | IBM Granite Embedding Small English R2 |
| Model Architecture | ModernBERT |
| Embedding Dimensions | 384 |
| Database | PostgreSQL 18 |
| Vector Extension | pgvector |
| Vector Index | HNSW |
| Similarity Metric | Cosine Distance |
| Application Interface | Streamlit |

## 2. How Raven Works

1. A user enters a natural-language search query.
2. IBM Granite converts the query into a 384-dimensional embedding.
3. Raven sends the query embedding to PostgreSQL.
4. pgvector compares the query against stored embeddings using cosine distance.
5. The database returns the nearest records.
6. Streamlit displays the ranked results and similarity scores.

The application uses a pretrained embedding model. No model training or fine-tuning is performed.

## 3. Project Structure

```text
Raven/
├── data/
│   └── sample/
│       ├── academic_papers.csv
│       ├── book_reviews.csv
│       ├── academic_embeddings.npz
│       └── book_embeddings.npz
├── docs/
│   ├── DATASET_README.md
│   ├── query_plan_hnsw.txt
│   ├── query_plan_sequential.txt
│   ├── search_validation.txt
│   └── testing_summary.md
├── scripts/
│   ├── generate_embeddings.py
│   ├── generate_synthetic_data.py
│   ├── inspect_data.py
│   ├── inspect_embeddings.py
│   ├── load_data.py
│   ├── prepare_data.py
│   ├── test_edge_cases.py
│   └── verify_alignment.py
├── sql/
│   ├── 01_create_tables.sql
│   └── 02_create_indexes.sql
├── src/
│   └── raven/
│       ├── embeddings.py
│       └── search.py
├── styles/
│   └── style.css
├── tests/
│   └── test_search.py
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

## 4. Requirements

- Python 3.14 (used for development and testing)
- PostgreSQL 18
- pgvector extension
- Git
- A compatible operating system and Python environment

Other Python versions and operating systems have not been fully verified.

## 5. Installation

Clone the repository:

```bash
git clone <repository-url>
cd Raven
```

Create a virtual environment:

```bash
python3 -m venv .venv
```

Activate it:

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## 6. PostgreSQL and pgvector Setup

Raven uses PostgreSQL to store the original records, metadata, and generated vector embeddings.

The pgvector extension enables PostgreSQL to store and search vector embeddings.

Install PostgreSQL 18 and pgvector using the appropriate instructions for your operating system.

Make sure the PostgreSQL server is running before continuing.

Create the Raven database:

```bash
createdb raven
```

Enable pgvector:

```bash
psql -d raven -c "CREATE EXTENSION IF NOT EXISTS vector;"
```

Verify the extension:

```bash
psql -d raven -c "
SELECT extversion
FROM pg_extension
WHERE extname = 'vector';
"
```

## 7. Recreating the Database

Raven includes sample datasets and pre-generated embeddings so that the demonstration database can be recreated without regenerating all embeddings.

From the project root, activate the virtual environment and follow these steps.

**Step 1: Create the database tables**

```bash
psql -d raven -f sql/01_create_tables.sql
```

**Step 2: Prepare the sample datasets**

```bash
PYTHONPATH=src python scripts/prepare_data.py
```

This creates prepared CSV files in `data/processed/` by combining the relevant text fields for embedding and database use.

**Step 3: Load records and pre-generated embeddings**

```bash
PYTHONPATH=src python scripts/load_data.py
```

The loader reads the prepared CSV files and corresponding `.npz` embedding files from `data/sample/`, verifies record alignment, and inserts the records into PostgreSQL.

**Step 4: Create the vector indexes**

```bash
psql -d raven -f sql/02_create_indexes.sql
```

This creates HNSW indexes using cosine distance for both collections.

**Step 5: Verify the records**

```bash
psql -d raven -c "
SELECT COUNT(*) FROM academic_papers;
"

psql -d raven -c "
SELECT COUNT(*) FROM book_reviews;
"
```

The sample database should contain:

- 100 academic paper records
- 100 book and review records
- 200 total records

## 8. Embedding Model

Raven uses the pretrained [IBM Granite Embedding Small English R2](https://huggingface.co/ibm-granite/granite-embedding-small-english-r2) model.

Model details:

- Approximately 47 million parameters
- 384-dimensional embeddings
- ModernBERT architecture
- Apache 2.0 license

The model runs locally through Sentence Transformers. Its weights are downloaded automatically when first needed.

No fine-tuning or additional model training is performed.

## 9. Running the Application

After recreating the database and loading the sample records, run:

```bash
PYTHONPATH=src streamlit run app.py
```

Streamlit will provide a local URL for opening Raven in a browser.

Users can select either Academic Research or Books & Reviews, enter a natural-language query, and choose how many results to display.

## 10. Testing

Raven includes scripts for testing search functionality and validating the database implementation.

Run the main search tests:

```bash
PYTHONPATH=src python tests/test_search.py
```

Run unrelated-query tests:

```bash
PYTHONPATH=src python scripts/test_edge_cases.py
```

The testing documentation in `docs/` includes:

- Search validation results
- Sequential-scan query plan
- HNSW query plan
- Overall testing summary

The query plans were examined using PostgreSQL `EXPLAIN ANALYZE`.

## 11. Dataset Information and Limitations

Raven uses synthetic datasets for its demonstration.

The academic records are generated to resemble academic paper metadata, while the book collection resembles book and review metadata.

**These are not real academic papers, published books, or actual reader reviews.**

The sample datasets contain 100 records per collection.

Known limitations:

- Some synthetic records have similar titles or repeated review text.
- The small dataset does not demonstrate the full scalability benefits of HNSW indexing.
- Raven returns the nearest available records even when a query is unrelated to the collection.
- No minimum similarity threshold is currently implemented.

Similarity scores represent cosine similarity derived from cosine distance. They should not be interpreted as percentages or guarantees of relevance.

## 12. Reproducibility

The repository includes:

- SQL scripts for table and index creation
- Synthetic sample CSV datasets
- Pre-generated 384-dimensional embeddings
- Python scripts for data preparation and database loading
- Search and validation scripts
- Documentation of database query plans and testing

These resources allow another user to recreate the demonstration database and run the application without needing the original development environment.

---

**COMSC 4345 – Foundations of Data Science**

**Project: Raven – Semantic Search Prototype**