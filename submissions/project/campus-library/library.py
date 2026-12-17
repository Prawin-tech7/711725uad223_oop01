from errors import LibraryError, LimitReachedError, NotAvailableError
from loan import Loan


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

    def lend(self, title, member):
        item = self.find(title)
        if item is None:
            raise LibraryError(f"No book called {title}")
        if not member.can_borrow():
            raise LimitReachedError(f"{member.name} has reached the limit of {member.max_books}")
        if not item.borrow():
            raise NotAvailableError(f"{title} is not available")
        member.take(item)
        return Loan(title=item.title, member=member.name, days=item.loan_days())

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

