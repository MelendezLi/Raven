
from raven.search import search_academic, search_books

queries = [
    "How to repair a bicycle tire",
    "The history of ancient Egyptian architecture"
]

with open("docs/search_validation.txt", "w", encoding="utf-8") as file:

    for query in queries:
        file.write("\n" + "=" * 60 + "\n")
        file.write(f"QUERY: {query}\n")

        for name, function in [
            ("ACADEMIC RESULTS", search_academic),
            ("BOOK RESULTS", search_books)
        ]:
            file.write(f"\n{name}\n")

            results = function(query, limit=3)

            for result in results:
                file.write(
                    f"- {result['title']} | "
                    f"Similarity: {result['similarity']:.4f}\n"
                )

    file.write("\nUNRELATED QUERY TEST COMPLETE\n")

print("Unrelated-query results saved to docs/search_validation.txt")
