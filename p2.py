import re
import difflib

BOOKS = [
    {"title": "Designing the User Interface", "author": "shneiderman", "year": 2021, "city": "boston"},
    {"title": "Human Computer Interaction", "author": "dix", "year": 2008, "city": "london"},
    {"title": "The Design of Everyday Things", "author": "norman", "year": 2013, "city": "new york"},
    {"title": "About Face", "author": "cooper", "year": 2014, "city": "indianapolis"}
]

SYNONYMS = {"find": "search", "show": "search", "get": "search", "list": "search", "book": "books", "novel": "books", "writer": "author"}
KNOWN_WORDS = ["search", "books", "by", "author", "year", "city", "shneiderman", "dix", "norman", "cooper", "boston", "london", "exit"]

def normalize(text):
    # i. Lowercase, remove punctuation, fix typos, map synonyms
    text = re.sub(r"[^\w\s]", "", text.lower())
    tokens = text.split()
    cleaned = []
    for tok in tokens:
        if not tok.isdigit():
            match = difflib.get_close_matches(tok, KNOWN_WORDS, n=1, cutoff=0.75)
            tok = match[0] if match else tok
        tok = SYNONYMS.get(tok, tok)
        cleaned.append(tok)
    return cleaned

def process_nli(query):
    tokens = normalize(query)
    if "exit" in tokens:
        return "EXIT"

    # ii. Recognise intent
    intent = "search" if ("search" in tokens or "books" in tokens or any(t in ["shneiderman", "dix", "norman", "cooper"] for t in tokens)) else "unknown"

    # iii. Extract entities (author, year, city)
    author = next((t for t in tokens if t in ["shneiderman", "dix", "norman", "cooper"]), None)
    city = next((t for t in tokens if t in ["boston", "london", "new york"]), None)
    year = next((int(t) for t in tokens if t.isdigit() and len(t) == 4), None)

    # iv. Respond or ask clarification
    if intent == "unknown":
        return "Help: Try asking like 'Find books by Dix' or 'Show books from 2021'."
    if not (author or city or year):
        return "Clarification: Which author, year, or city should I search books for?"

    results = [b for b in BOOKS if (not author or b["author"] == author) and (not year or b["year"] == year) and (not city or b["city"] == city)]
    if not results:
        return "No matching books found."
    return "\n".join([f"{b['title']} — {b['author'].title()} ({b['year']}, {b['city'].title()})" for b in results])

print("=== Book NLI (Type 'exit' to quit) ===")
while True:
    res = process_nli(input("\nYou: "))
    if res == "EXIT":
        break
    print(res)