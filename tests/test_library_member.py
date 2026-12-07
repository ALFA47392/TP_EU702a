import pytest

from bookai.book import Book
from bookai.library_member import LibraryMember


@pytest.fixture
def member() -> LibraryMember:
    return LibraryMember("M001", "Ada Lovelace", "ada@example.com")


@pytest.fixture
def book() -> Book:
    return Book("Effective Java", "Joshua Bloch", 2018, "9780134685991")


def test_constructor_sets_all_fields(member: LibraryMember) -> None:
    assert member.member_id() == "M001"
    assert member.name() == "Ada Lovelace"
    assert member.email() == "ada@example.com"
    assert member.borrowed_books() == []


def test_borrow_book(member: LibraryMember, book: Book) -> None:
    member.borrow_book(book)

    assert member.borrowed_books() == [book]
    assert not book.is_available()


def test_borrow_book_twice_is_refused(member: LibraryMember, book: Book) -> None:
    member.borrow_book(book)

    with pytest.raises(ValueError, match="déjà emprunté"):
        member.borrow_book(book)
    assert member.borrowed_books() == [book]


def test_return_book(member: LibraryMember, book: Book) -> None:
    member.borrow_book(book)

    member.return_book(book)

    assert member.borrowed_books() == []
    assert book.is_available()


def test_return_book_not_borrowed_raises(member: LibraryMember, book: Book) -> None:
    with pytest.raises(ValueError, match="not in list"):
        member.return_book(book)


def test_calculator_without_books_is_zero(member: LibraryMember) -> None:
    assert member.calculator() == 0
