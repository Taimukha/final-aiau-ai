
import json
import re
from pathlib import Path


VALID_LANGUAGES = ["Kazakh", "Russian", "English"]

VALID_GENRES = [
    "Psychology & Self-development",
    "Fiction",
    "Adventure & Fantasy",
    "Mystery & Detective"
]


# ==================================================
# GENRE ALIASES
# ==================================================

GENRE_ALIASES = {
    "psychology": "Psychology & Self-development",
    "self-development": "Psychology & Self-development",
    "self development": "Psychology & Self-development",
    "personal development": "Psychology & Self-development",
    "self-help": "Psychology & Self-development",
    "self help": "Psychology & Self-development",
    "self-improvement": "Psychology & Self-development",
    "self improvement": "Psychology & Self-development",
    "personal growth": "Psychology & Self-development",

    "fiction": "Fiction",

    "fantasy": "Adventure & Fantasy",
    "adventure": "Adventure & Fantasy",
    "adventure & fantasy": "Adventure & Fantasy",

    "mystery": "Mystery & Detective",
    "detective": "Mystery & Detective",
    "mystery & detective": "Mystery & Detective"
}


# ==================================================
# QUERY ALIASES
# ==================================================

SELF_DEVELOPMENT_QUERIES = {
    "self development",
    "self help",
    "self improvement",
    "personal growth",
    "personal development"
}


# ==================================================
# NORMALIZE TEXT
# ==================================================

def normalize_text(text):
    """Normalize text for flexible keyword matching."""

    return re.sub(r"[^\w]+", " ", str(text).lower()).strip()


# ==================================================
# NORMALIZE GENRE
# ==================================================

def normalize_genre(genre):

    if genre is None:
        return None

    normalized = genre.strip().lower()

    if not normalized:
        return None

    for valid_genre in VALID_GENRES:
        if normalized == valid_genre.lower():
            return valid_genre

    if normalized in GENRE_ALIASES:
        return GENRE_ALIASES[normalized]

    raise ValueError(f"Unsupported genre: {genre}")


# ==================================================
# LOAD BOOKS
# ==================================================

def load_books():

    file_path = Path(__file__).parent.parent / "books.json"

    with open(file_path, "r", encoding="utf-8") as file:
        books = json.load(file)

    return books


# ==================================================
# SEARCH BOOKS
# ==================================================

def search_books(language=None, genre=None, query=None):

    # Validate input types
    if language is not None and not isinstance(language, str):
        raise ValueError("Language must be a string")

    if genre is not None and not isinstance(genre, str):
        raise ValueError("Genre must be a string")

    if query is not None and not isinstance(query, str):
        raise ValueError("Query must be a string")

    # Validate language
    if language:
        language = language.strip()

        for valid_language in VALID_LANGUAGES:
            if language.lower() == valid_language.lower():
                language = valid_language
                break
        else:
            raise ValueError(f"Unsupported language: {language}")

    # Normalize genre
    genre = normalize_genre(genre)

    books = load_books()
    results = []

    normalized_query = normalize_text(query) if query else ""

    for book in books:

        # Language filter
        if language and book["language"].lower() != language.lower():
            continue

        # Genre filter
        if genre and book["genre"].lower() != genre.lower():
            continue

        # Flexible keyword search
        if normalized_query:

            search_text = normalize_text(
                book["title"] + " " +
                book["author"] + " " +
                book["description"] + " " +
                book["genre"] + " " +
                " ".join(book["topics"])
            )

            matches = normalized_query in search_text

            # Related self-development search terms
            if normalized_query in SELF_DEVELOPMENT_QUERIES:
                if book["genre"] == "Psychology & Self-development":
                    matches = True

            if not matches:
                continue

        results.append(book)

    return results


# ==================================================
# GET BOOK DETAILS
# ==================================================

def get_book_details(book_id):

    if not isinstance(book_id, int) or isinstance(book_id, bool):
        raise ValueError("Book ID must be an integer")

    books = load_books()

    for book in books:

        if book["id"] == book_id:
            return book

    return None
