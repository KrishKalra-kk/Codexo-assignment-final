class AccountAlreadyExistsError(Exception):
    """Raised when trying to create an account with a duplicate account number."""
    pass


class AccountNotFoundError(Exception):
    """Raised when an operation targets an account number that doesn't exist."""
    pass


class InvalidTransactionError(Exception):
    """Raised for bad input: negative amounts, empty names, insufficient funds, etc."""
    pass
