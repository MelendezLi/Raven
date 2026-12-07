
# Raven – Testing Summary

## 1. Semantic Search Tests

Both search collections were tested successfully.

- Academic Research: relevant academic records were returned.
- Books & Reviews: relevant books and reviews were returned.
- Results were ranked using cosine similarity.

## 2. Input Validation

All six invalid-input tests passed.

- Empty academic query rejected.
- Empty book query rejected.
- Zero result limit rejected.
- Negative result limit rejected.

## 3. Unrelated Query Tests

Tested queries outside the primary dataset topics:

- How to repair a bicycle tire
- The history of ancient Egyptian architecture

Raven returned the closest available records for these queries.

This is expected behavior because the prototype does not currently implement a minimum similarity threshold.

## 4. Vector Index Verification

PostgreSQL HNSW indexes were created for both collections.

EXPLAIN ANALYZE confirmed:

- PostgreSQL selected a sequential scan under default planner settings for the 100-record academic dataset.
- The HNSW index could be used when sequential scans were temporarily disabled.
- Both query plans completed successfully.

## 5. Application Testing

The Streamlit interface was tested successfully.

- Academic Research search
- Books & Reviews search
- Empty search handling
- Result count selection

## 6. Testing Limitations

- The datasets contain synthetic records.
- Some synthetic records have similar titles and repeated review text.
- The small dataset does not demonstrate the full performance benefits of HNSW indexing.
- Unrelated queries are not automatically rejected.

## Conclusion

Raven successfully demonstrates semantic search using IBM Granite embeddings, PostgreSQL, and pgvector. The application generates query embeddings, retrieves similar records using cosine distance, and presents ranked results through a Streamlit interface.
