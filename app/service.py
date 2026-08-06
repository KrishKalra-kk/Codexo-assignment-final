from app.models import Account
from app.exceptions import (
    AccountAlreadyExistsError,
    AccountNotFoundError,
    InvalidTransactionError,
)


class AccountService:
    """Owns all account business logic and the in-memory account store.
    Controllers/routes should never touch account state directly."""

    def __init__(self):
        self._accounts: dict[str, Account] = {}

    def create_account(self, account_number: str, account_holder_name: str, initial_balance: float) -> Account:
        if not account_holder_name or not account_holder_name.strip():
            raise InvalidTransactionError("Account holder name must not be empty")
        if initial_balance < 0:
            raise InvalidTransactionError("Initial balance must not be negative")
        if account_number in self._accounts:
            raise AccountAlreadyExistsError(f"Account '{account_number}' already exists")

        account = Account(account_number, account_holder_name, initial_balance)
        self._accounts[account_number] = account
        return account

    def get_account(self, account_number: str) -> Account:
        account = self._accounts.get(account_number)
        if account is None:
            raise AccountNotFoundError(f"Account '{account_number}' not found")
        return account

    def get_all_accounts(self) -> list[Account]:
        return list(self._accounts.values())

    def deposit(self, account_number: str, amount: float) -> Account:
        account = self.get_account(account_number)
        try:
            account.deposit(amount)
        except ValueError as exc:
            raise InvalidTransactionError(str(exc)) from exc
        return account

    def withdraw(self, account_number: str, amount: float) -> Account:
        account = self.get_account(account_number)
        try:
            account.withdraw(amount)
        except ValueError as exc:
            raise InvalidTransactionError(str(exc)) from exc
        return account

    def transfer(self, from_account_number: str, to_account_number: str, amount: float) -> tuple[Account, Account]:
        if from_account_number == to_account_number:
            raise InvalidTransactionError("Cannot transfer to the same account")
        source = self.get_account(from_account_number)
        destination = self.get_account(to_account_number)
        try:
            source.withdraw(amount)
        except ValueError as exc:
            raise InvalidTransactionError(str(exc)) from exc
        destination.deposit(amount)
        return source, destination

    def delete_account(self, account_number: str) -> None:
        self.get_account(account_number)
        del self._accounts[account_number]
