"""
Regenerate Raven's deterministic synthetic prototype datasets.

These are fictional records inspired by arXiv- and Goodreads-style schemas.
They are not downloaded from either source.

From the Raven project root:
    python scripts/generate_synthetic_data.py

The script writes both CSVs to data/sample/.
"""
from pathlib import Path
from datetime import date, timedelta
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "sample"
OUT.mkdir(parents=True, exist_ok=True)

DOMAINS = [
    ("Computer Science", "cs.AI", ["machine learning", "human-computer interaction", "data privacy", "language technology", "accessible computing"]),
    ("Psychology", "q-bio.NC", ["adolescent well-being", "attention and memory", "social relationships", "stress and coping", "digital behavior"]),
    ("Education", "cs.CY", ["online learning", "student motivation", "feedback practices", "educational technology", "learning differences"]),
    ("Public Health", "q-bio.PE", ["community health", "health communication", "preventive care", "sleep habits", "health access"]),
    ("Environmental Science", "physics.ao-ph", ["urban air quality", "water conservation", "climate adaptation", "biodiversity", "renewable energy"]),
    ("Sociology", "econ.GN", ["social networks", "workplace inequality", "community participation", "migration experiences", "family support"]),
    ("Linguistics", "cs.CL", ["language learning", "multilingual communication", "speech recognition", "reading comprehension", "online discourse"]),
    ("Healthcare", "q-bio.QM", ["clinical decision support", "patient experience", "care coordination", "medical information", "telehealth"]),
    ("Economics", "econ.GN", ["household spending", "small business resilience", "labor market changes", "financial literacy", "consumer behavior"]),
    ("Information Science", "cs.IR", ["digital archives", "information retrieval", "search interfaces", "misinformation detection", "library discovery"]),
]

METHODS = [
    "This study examines {topic} using a mixed-methods design that combines survey responses with structured interviews.",
    "We investigate {topic} through a comparative analysis of publicly available records and participant observations.",
    "The project evaluates how patterns of {topic} vary across age groups and community settings, using descriptive statistics and qualitative coding.",
    "Using a small-scale observational design, this work explores the relationship between {topic} and everyday decision-making.",
    "This paper presents a prototype approach to studying {topic}, with attention to usability, access, and practical limitations.",
]
FINDINGS = [
    "Results suggest that context and access to resources may shape the patterns observed.",
    "The findings highlight differences between groups, although the sample does not support broad causal claims.",
    "Participants emphasized convenience, trust, and clarity as important factors in their experiences.",
    "The analysis identifies recurring themes and points to opportunities for further evaluation.",
    "The results indicate that design choices can influence how people discover, interpret, and use information.",
]
IMPLICATIONS = [
    "These observations may inform future research and the design of more inclusive services.",
    "The study provides a starting point for larger studies with more diverse samples and longer follow-up periods.",
    "Limitations include sample size, self-reported measures, and the use of a single study setting.",
    "The work offers practical considerations for researchers, educators, and service providers.",
    "Future work should test these patterns across additional populations and real-world environments.",
]
FOCUS = [
    "The analysis focuses on {topic} in relation to changing social and technological conditions.",
    "Particular attention is given to how individuals encounter and respond to {topic}.",
    "The work considers differences in experience, available resources, and the settings in which {topic} occurs.",
    "Measures include reported experiences, observed patterns, and relevant contextual factors.",
]
TITLE_PATTERNS = [
    "Understanding {topic}: Evidence from a Multi-Context Study",
    "Exploring {topic} in Contemporary Communities",
    "A Practical Framework for Research on {topic}",
    "Patterns and Experiences Related to {topic}",
    "Examining {topic} Across Different Settings",
]
FIRST = ["Avery", "Jordan", "Morgan", "Taylor", "Riley", "Casey", "Cameron", "Drew", "Quinn", "Alex",
         "Sam", "Jamie", "Robin", "Skyler", "Reese", "Parker", "Devon", "Rowan", "Emerson", "Blake"]
LAST = ["Chen", "Patel", "Rivera", "Brooks", "Nguyen", "Morgan", "Kim", "Bennett", "Garcia", "Shah",
        "Williams", "Carter", "Singh", "Reed", "Lopez", "Turner", "Price", "Wong", "Foster", "Diaz"]

def author_pair(i):
    first = f"{FIRST[i % len(FIRST)]} {LAST[(i * 3) % len(LAST)]}"
    second = f"{FIRST[(i * 7 + 5) % len(FIRST)]} {LAST[(i * 11 + 2) % len(LAST)]}"
    return f"{first}; {second}" if first != second else first

def make_papers():
    rows = []
    base = date(2021, 1, 1)
    for i in range(100):
        area, category, topics = DOMAINS[i % len(DOMAINS)]
        topic = topics[(i // len(DOMAINS) + (i % 3)) % len(topics)]
        abstract = " ".join([
            METHODS[(i * 2 + i // 7) % len(METHODS)].format(topic=topic),
            FOCUS[i % len(FOCUS)].format(topic=topic),
            FINDINGS[(i * 3 + i // 5) % len(FINDINGS)],
            IMPLICATIONS[(i * 4 + i // 9) % len(IMPLICATIONS)],
        ])
        title = TITLE_PATTERNS[(i // 2 + i) % len(TITLE_PATTERNS)].format(topic=topic.title())
        published = base + timedelta(days=(i * 19) % 2100)
        updated = published + timedelta(days=(i * 7) % 160)
        rows.append({
            "paper_id": f"SYN-ARXIV-{i+1:04d}",
            "title": title,
            "authors": author_pair(i),
            "abstract": abstract,
            "categories": category,
            "subject_area": area,
            "published_date": published.isoformat(),
            "updated_date": updated.isoformat(),
            "source": "synthetic_arxiv_style",
            "is_synthetic": True,
        })
    return pd.DataFrame(rows)

GENRES = [
    ("Science Fiction", ["distant worlds", "artificial intelligence", "space exploration", "climate futures"]),
    ("Fantasy", ["forgotten kingdoms", "old magic", "unlikely alliances", "dangerous journeys"]),
    ("Mystery", ["a quiet town", "a missing archive", "family secrets", "an unexplained letter"]),
    ("Contemporary Fiction", ["friendship and change", "family expectations", "starting over", "small-town life"]),
    ("Romance", ["second chances", "unexpected friendship", "a summer reunion", "opposing ambitions"]),
    ("Historical Fiction", ["a changing city", "wartime correspondence", "an overlooked artist", "generational memory"]),
    ("Nonfiction", ["everyday habits", "scientific discovery", "personal finance", "the natural world"]),
    ("Young Adult", ["identity and belonging", "school pressures", "close friendships", "finding a voice"]),
    ("Thriller", ["a hidden identity", "a disputed inheritance", "a suspicious message", "a race to uncover the truth"]),
    ("Literary Fiction", ["memory and loss", "community ties", "ordinary routines", "the meaning of home"]),
]
BOOK_TITLES = [
    "The {phrase} Project", "A Map of {phrase}", "The Last {phrase}", "Where {phrase} Begins",
    "The {phrase} Letters", "Beneath the {phrase}", "An Atlas of {phrase}", "The Quiet {phrase}",
    "The Shape of {phrase}", "When {phrase} Changes",
]
REVIEWS = [
    "I enjoyed the way the story explores {phrase}. The characters felt believable, and the pacing kept me interested. A few parts moved slowly, but the overall experience was thoughtful and satisfying.",
    "This was an engaging read about {phrase}. I especially liked the atmosphere and the small details that connected the plot. It may not be for readers who want constant action, but I would recommend it.",
    "The strongest part for me was the treatment of {phrase}. The writing was accessible and several scenes stayed with me. Some ideas could have been developed further, though I still found it worthwhile.",
    "I picked this up because I was curious about {phrase}, and it offered a fresh perspective. The middle section felt uneven, but the ending brought the main ideas together in a memorable way.",
    "A solid book with an interesting take on {phrase}. I liked the setting and the relationships between the characters. It was not perfect, but it gave me plenty to think about afterward.",
]
PUBLISHERS = ["North Harbor Press", "Juniper House", "Cedar & Finch", "Open Field Books", "Blue Lantern Press",
              "Meridian Editions", "Westbridge Publishing", "Paper Kite Press", "Silverline Books", "Common Ground Press"]

def make_books():
    rows = []
    for i in range(100):
        genre, phrases = GENRES[i % len(GENRES)]
        phrase = phrases[(i // len(GENRES) + (i % 4)) % len(phrases)]
        title = BOOK_TITLES[(i * 3 + i // 6) % len(BOOK_TITLES)].format(phrase=phrase.title())
        review = REVIEWS[(i * 2 + i // 8) % len(REVIEWS)].format(phrase=phrase)
        average = round(3.0 + ((i * 7) % 21) / 10, 1)
        ratings = 120 + ((i * 137) % 18000)
        review_count = max(8, int(ratings * (0.025 + (i % 5) * 0.004)))
        rows.append({
            "book_id": f"SYN-GR-{i+1:04d}",
            "title": title,
            "authors": f"{FIRST[i % len(FIRST)]} {LAST[(i * 5 + 1) % len(LAST)]}",
            "average_rating": average,
            "ratings_count": ratings,
            "text_reviews_count": review_count,
            "publisher": PUBLISHERS[i % len(PUBLISHERS)],
            "publication_year": 2000 + ((i * 13) % 27),
            "genres": genre,
            "review_id": f"SYN-REVIEW-{i+1:04d}",
            "reviewer_id": f"SYN-READER-{(i * 17) % 83 + 1:04d}",
            "review_text": review,
            "review_rating": max(1, min(5, round(average + ((i % 3) - 1) * 0.5))),
            "source": "synthetic_goodreads_style",
            "is_synthetic": True,
        })
    return pd.DataFrame(rows)

def main():
    papers = make_papers()
    books = make_books()
    papers.to_csv(OUT / "academic_papers.csv", index=False)
    books.to_csv(OUT / "book_reviews.csv", index=False)
    print(f"Created {len(papers)} academic records: {OUT / 'academic_papers.csv'}")
    print(f"Created {len(books)} book/review records: {OUT / 'book_reviews.csv'}")

if __name__ == "__main__":
    main()
