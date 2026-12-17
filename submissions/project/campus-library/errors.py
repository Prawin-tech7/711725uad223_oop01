class LibraryError(Exception):
    """Anything that goes wrong in the library."""


class NotAvailableError(LibraryError):
    pass


class LimitReachedError(LibraryError):
    pass

