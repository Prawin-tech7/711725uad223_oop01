class Library:
    def __init__(self, name):
        self.name = name
        self._items = []

    def add(self, item):
        self._items.append(item)

    def find(self, title):
        for item in self._items:
            if item.title == title:
                return item
        return None

    def report(self):
        lines = [f"{self.name}:"]
        for item in self._items:
            lines.append(f"- {item.describe()}, {item.loan_days()} days")
        return "\n".join(lines)

    def __len__(self):
        return len(self._items)

    def __contains__(self, title):
        return any(item.title == title for item in self._items)

    def __iter__(self):
        return iter(self._items)


class Member:
    def __init__(self, name, max_books=3):
        self.name = name
        self.max_books = max_books
        self._books = []

    @property
    def max_books(self):
        return self._max_books

    @max_books.setter
    def max_books(self, value):
        if not 1 <= value <= 10:
            raise ValueError("max_books must be from 1 to 10")
        self._max_books = value

    @property
    def books(self):
        return tuple(self._books)

    def can_borrow(self):
        return len(self._books) < self._max_books
