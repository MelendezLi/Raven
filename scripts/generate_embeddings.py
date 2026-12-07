
from pathlib import Path

import numpy as np
import pandas as pd

from raven.embeddings import load_embedding_model, MODEL_NAME


# Locate project folders
PROJECT_ROOT = Path(__file__).resolve().parents[1]
PROCESSED_DIR = PROJECT_ROOT / "data" / "processed"
SAMPLE_DIR = PROJECT_ROOT / "data" / "sample"


def generate_dataset_embeddings(model, csv_path, id_column, output_path):
    """
    Generate normalized embeddings for every record in a prepared dataset.
    Save the record IDs and embeddings together.
    """

    # Load prepared dataset
    df = pd.read_csv(csv_path)

    # Get the text that will be converted into embeddings
    texts = df["embedding_text"].fillna("").astype(str).tolist()

    # Generate embeddings
    embeddings = model.encode(
        texts,
        convert_to_numpy=True,
        normalize_embeddings=True,
        show_progress_bar=True,
        batch_size=16
    )

    # Convert to float32 for efficient storage
    embeddings = embeddings.astype(np.float32)

    # Check that the output has the expected dimensions
    if embeddings.shape != (len(df), 384):
        raise ValueError(
            f"Unexpected embedding shape: {embeddings.shape}"
        )

    # Save IDs and embeddings together
    np.savez_compressed(
        output_path,
        record_ids=df[id_column].astype(str).to_numpy(),
        embeddings=embeddings,
        model_name=np.array(MODEL_NAME),
        embedding_dimension=np.array(384),
        normalized=np.array(True)
    )

    print(f"\nSaved: {output_path.name}")
    print(f"Records: {len(df)}")
    print(f"Embedding shape: {embeddings.shape}")


def main():
    # Load the model once and reuse it for both datasets
    model = load_embedding_model()

    # Generate academic paper embeddings
    generate_dataset_embeddings(
        model=model,
        csv_path=PROCESSED_DIR / "academic_papers_prepared.csv",
        id_column="paper_id",
        output_path=SAMPLE_DIR / "academic_embeddings.npz"
    )

    # Generate book review embeddings
    generate_dataset_embeddings(
        model=model,
        csv_path=PROCESSED_DIR / "book_reviews_prepared.csv",
        id_column="book_id",
        output_path=SAMPLE_DIR / "book_embeddings.npz"
    )

    print("\nEmbedding generation completed.")


if __name__ == "__main__":
    main()
