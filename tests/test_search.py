
from raven.search import search_academic, search_books


def main():
    # Test academic research search
    academic_query = (
        "Research about how social media affects "
        "teenagers' mental health"
    )

    print("\n========== ACADEMIC SEARCH ==========")
    print("Query:", academic_query)

    academic_results = search_academic(academic_query, limit=5)

    for i, result in enumerate(academic_results, start=1):
        print(f"\n{i}. {result['title']}")
        print("Subject:", result["subject_area"])
        print("Abstract:", result["abstract"][:250])
        print("Similarity:", round(result["similarity"], 4))

    # Test book search
    book_query = (
        "A story about friendship, secrets, "
        "and unexpected discoveries"
    )

    print("\n========== BOOK SEARCH ==========")
    print("Query:", book_query)

    book_results = search_books(book_query, limit=5)

    for i, result in enumerate(book_results, start=1):
        print(f"\n{i}. {result['title']}")
        print("Genre:", result["genres"])
        print("Review:", result["review_text"][:250])
        print("Similarity:", round(result["similarity"], 4))


if __name__ == "__main__":
    main()
