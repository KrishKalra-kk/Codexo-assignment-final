class Account:
    """Represents a single bank account. Balance is kept private and only
    mutated through controlled methods so callers can't corrupt state."""

    def __init__(self, account_number: str, account_holder_name: str, initial_balance: float):
        self._account_number = account_number
        self._account_holder_name = account_holder_name
        self._balance = initial_balance

    @property
    def account_number(self) -> str:
        return self._account_number

    @property
    def account_holder_name(self) -> str:
        return self._account_holder_name

    @property
    def balance(self) -> float:
        return self._balance

    def deposit(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("Deposit amount must be greater than zero")
        self._balance += amount

    def withdraw(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("Withdrawal amount must be greater than zero")
        if amount > self._balance:
            raise ValueError("Insufficient balance")
        self._balance -= amount

    def to_dict(self) -> dict:
        return {
            "account_number": self._account_number,
            "account_holder_name": self._account_holder_name,
            "balance": self._balance,
        }
