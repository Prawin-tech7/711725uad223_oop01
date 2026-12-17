from book import Book


class EBook(Book):
    def __init__(self, title, author, size_mb):
        super().__init__(title, author)
        self.size_mb = size_mb

    def borrow(self):
        return True

    def give_back(self):
        pass

    def loan_days(self):
        return 7

    def describe(self):
        return f"{self.title} by {self.author} (e-book, {self.size_mb} MB)"

    def __repr__(self):
        return f"EBook({self.title!r}, {self.author!r}, {self.size_mb!r})"

    def __eq__(self, other):
        if type(other) is not EBook:
            return NotImplemented
        return (self.title, self.author) == (other.title, other.author)

