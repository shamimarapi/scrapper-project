import json
import sys
from collections import defaultdict
from pathlib import Path


def load_books(path: Path = Path("books.json")) -> list[dict]:
    """Load book records from a JSON file."""
    with path.open("r", encoding="utf-8") as file:
        return json.load(file)


def average_price(books: list[dict]) -> float:
    """Return the average price in pounds for a list of books."""
    if not books:
        return 0.0
    return sum(book["price"] for book in books) / len(books)


def cheapest_book(books: list[dict]) -> dict | None:
    """Return the cheapest book dict, or None if the list is empty."""
    if not books:
        return None
    return min(books, key=lambda book: book["price"])


def count_five_star(books: list[dict]) -> int:
    """Count how many books have a 5-star rating."""
    return sum(1 for book in books if book["rating"] == 5)


def category_summary(books: list[dict]) -> dict[str, dict[str, int | float]]:
    """Return book count and average price grouped by category."""
    grouped: dict[str, list[dict]] = defaultdict(list)
    for book in books:
        grouped[book["category"]].append(book)

    return {
        category: {
            "count": len(items),
            "average_price": average_price(items),
        }
        for category, items in grouped.items()
    }


def format_report(books: list[dict]) -> str:
    """Build a human-readable price report from a list of books."""
    if not books:
        return "No books found in books.json."

    lines = [
        "Book Price Report",
        "=================",
        f"Total books: {len(books)}",
        f"Average price: £{average_price(books):.2f}",
    ]

    cheapest = cheapest_book(books)
    if cheapest is not None:
        lines.append(
            f"Cheapest book: {cheapest['title']} (£{cheapest['price']:.2f})"
        )

    lines.append(f"5-star books: {count_five_star(books)}")
    lines.append("")
    lines.append("By category:")
    for category, stats in category_summary(books).items():
        lines.append(
            f"  - {category}: {stats['count']} books, avg £{stats['average_price']:.2f}"
        )

    return "\n".join(lines)


def main(books_path: Path = Path("books.json")) -> int:
    """Load books.json and print the price report without tracebacks on missing file."""
    try:
        books = load_books(books_path)
    except FileNotFoundError:
        print(
            f"Error: '{books_path}' was not found. "
            "Please scrape the book data into 'books.json' first, then run 'uv run python report.py' again."
        )
        return 1
    except json.JSONDecodeError as exc:
        print(
            f"Error: '{books_path}' is not valid JSON ({exc}). "
            "Please regenerate 'books.json' and try again."
        )
        return 1

    print(format_report(books))
    return 0


if __name__ == "__main__":
    # Ensure £ prints cleanly on Windows consoles with non-UTF-8 encodings
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    raise SystemExit(main())
