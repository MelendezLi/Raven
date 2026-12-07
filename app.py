
from pathlib import Path
import html

import streamlit as st

from raven.search import search_academic, search_books


# ==========================================
# PROJECT PATHS
# ==========================================

PROJECT_ROOT = Path(__file__).resolve().parent
STYLE_PATH = PROJECT_ROOT / "styles" / "style.css"
LOGO_PATH = PROJECT_ROOT / "assets" / "raven_logo.png"


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Raven | Semantic Search",
    page_icon="🔎",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================
# LOAD CUSTOM CSS
# ==========================================

if STYLE_PATH.exists():
    css = STYLE_PATH.read_text(encoding="utf-8")
    st.markdown(
        f"<style>{css}</style>",
        unsafe_allow_html=True
    )


# ==========================================
# HELPER FUNCTIONS
# ==========================================

def safe_text(value):
    """Safely format values for HTML display."""
    if value is None:
        return "Not available"

    return html.escape(str(value))



def render_result_card(
    number,
    title,
    category,
    metadata,
    description,
    similarity
):
    """Display an individual search result card."""

    with st.container(border=True):

        st.caption(f"{number:02d} / {category.upper()}")

        st.subheader(title)

        st.caption(metadata)

        st.write(description)

        st.divider()

        st.caption(
            f"COSINE SIMILARITY: {float(similarity):.4f}"
        )


# ==========================================
# SIDEBAR
# ==========================================

with st.sidebar:

    if LOGO_PATH.exists():
        st.image(str(LOGO_PATH), width=110)

    st.markdown("## Raven")

    st.caption("Semantic Search Platform")

    st.divider()

    st.markdown("### About Raven")

    st.write(
        "Raven explores information through semantic search. "
        "Instead of relying only on matching keywords, it "
        "compares the meaning of search queries and stored records."
    )

    st.divider()

    st.markdown("### Technology")

    st.write("**Embedding model**")
    st.caption("IBM Granite Embedding Small English R2")

    st.write("**Database**")
    st.caption("PostgreSQL 18 + pgvector")

    st.write("**Vector dimensions**")
    st.caption("384")

    st.write("**Index**")
    st.caption("HNSW with cosine distance")

    st.divider()

    st.caption("Academic Research · Books & Reviews")


# ==========================================
# MAIN HEADER
# ==========================================

st.markdown(
    """
    <div class="raven-eyebrow">
        DISCOVER · EXPLORE · CONNECT
    </div>

    <div class="raven-title">
        Raven.
    </div>

    <div class="raven-subtitle">
        A search experience built around meaning.
        Explore academic research and books using natural language.
    </div>
    """,
    unsafe_allow_html=True
)

st.divider()


# ==========================================
# SEARCH SECTION
# ==========================================

st.markdown(
    '<div class="section-label">01 — YOUR SEARCH</div>',
    unsafe_allow_html=True
)

with st.form("raven_search_form"):

    category = st.selectbox(
        "Choose a collection",
        [
            "Academic Research",
            "Books & Reviews"
        ]
    )

    query = st.text_input(
        "What are you looking for?",
        placeholder=(
            "Try: Research about social media "
            "and adolescent mental health"
        )
    )

    result_limit = st.selectbox(
        "Number of results",
        [3, 5, 10],
        index=1
    )

    search_button = st.form_submit_button(
        "Search Raven",
        use_container_width=True
    )


# ==========================================
# SEARCH RESULTS
# ==========================================

if search_button:

    if not query.strip():

        st.warning("Please enter a search query.")

    else:

        try:

            with st.spinner("Exploring relevant results..."):

                if category == "Academic Research":

                    results = search_academic(
                        query,
                        limit=result_limit
                    )

                else:

                    results = search_books(
                        query,
                        limit=result_limit
                    )

            st.divider()

            st.markdown(
                '<div class="section-label">02 — DISCOVERED RESULTS</div>',
                unsafe_allow_html=True
            )

            st.subheader("Your search results")

            st.caption(
                f'{len(results)} results for "{query}" '
                f'in {category}'
            )

            if not results:

                st.info("No matching records were found.")

            else:

                for index, result in enumerate(
                    results,
                    start=1
                ):

                    if category == "Academic Research":

                        metadata = (
                            f"Subject: {result['subject_area']} "
                            f"· Authors: {result['authors']}"
                        )

                        description = result["abstract"]

                    else:

                        metadata = (
                            f"Genre: {result['genres']} "
                            f"· Authors: {result['authors']}"
                        )

                        description = result["review_text"]

                    render_result_card(
                        number=index,
                        title=result["title"],
                        category=category,
                        metadata=metadata,
                        description=description,
                        similarity=result["similarity"]
                    )

        except Exception as error:

            st.error(
                "Raven encountered a problem while searching."
            )

            st.exception(error)


# ==========================================
# FOOTER
# ==========================================

st.markdown(
    """
    <div class="raven-footer">
        RAVEN · SEMANTIC SEARCH PROTOTYPE
        <br>
        Powered by IBM Granite Embeddings and PostgreSQL
    </div>
    """,
    unsafe_allow_html=True
)
