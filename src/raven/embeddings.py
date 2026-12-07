
from sentence_transformers import SentenceTransformer

MODEL_NAME = "ibm-granite/granite-embedding-small-english-r2"


def load_embedding_model():
    """
    Load the pretrained IBM Granite embedding model.
    """
    print("Loading IBM Granite embedding model...")

    model = SentenceTransformer(MODEL_NAME)

    print("Model loaded successfully.")
    print("Embedding dimensions:", model.get_embedding_dimension())

    return model


def generate_embedding(model, text):
    """
    Convert text into a 384-dimensional embedding.
    """
    embedding = model.encode(text, convert_to_numpy=True)
    return embedding


if __name__ == "__main__":
    model = load_embedding_model()

    sample_text = (
        "Research about how social media affects "
        "teenagers' mental health."
    )

    embedding = generate_embedding(model, sample_text)

    print("\nTest embedding:")
    print("Shape:", embedding.shape)
    print("First 5 values:", embedding[:5])
