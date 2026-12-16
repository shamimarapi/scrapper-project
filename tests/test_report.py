from pathlib import Path

from report import (
    average_price,
    category_summary,
    cheapest_book,
    count_five_star,
    main,
)

SAMPLE_BOOKS = [
    {
        "title": "Mountain Trails",
        "category": "Travel",
        "price": 20.00,
        "rating": 4,
        "in_stock": True,
    },
    {
        "title": "Hidden Clue",
        "category": "Mystery",
        "price": 10.00,
        "rating": 5,
        "in_stock": True,
    },
    {
        "title": "Starry Skies",
        "category": "Science",
        "price": 30.00,
        "rating": 3,
        "in_stock": False,
    },
    {
        "title": "Deep Sea",
        "category": "Science",
        "price": 20.00,
        "rating": 5,
        "in_stock": True,
    },
]


def test_average_price() -> None:
    assert average_price(SAMPLE_BOOKS) == 20.00


def test_cheapest_book() -> None:
    cheapest = cheapest_book(SAMPLE_BOOKS)
    assert cheapest is not None
    assert cheapest["title"] == "Hidden Clue"
    assert cheapest["price"] == 10.00


def test_count_five_star_with_none() -> None:
    no_five_star = [
        {
            "title": "Quiet Road",
            "category": "Travel",
            "price": 15.00,
            "rating": 4,
            "in_stock": True,
        },
        {
            "title": "Old Lab",
            "category": "Science",
            "price": 25.00,
            "rating": 2,
            "in_stock": True,
        },
    ]
    assert count_five_star(no_five_star) == 0


def test_category_summary() -> None:
    summary = category_summary(SAMPLE_BOOKS)
    assert summary["Travel"] == {"count": 1, "average_price": 20.00}
    assert summary["Mystery"] == {"count": 1, "average_price": 10.00}
    assert summary["Science"] == {"count": 2, "average_price": 25.00}


def test_missing_books_file_prints_message(tmp_path: Path, capsys) -> None:
    missing = tmp_path / "books.json"
    exit_code = main(missing)
    captured = capsys.readouterr()
    assert exit_code == 1
    assert "not found" in captured.out.lower()
    assert "books.json" in captured.out
