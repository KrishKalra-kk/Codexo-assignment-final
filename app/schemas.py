from pydantic import BaseModel


class CreateAccountRequest(BaseModel):
    account_number: str
    account_holder_name: str
    initial_balance: float


class AmountRequest(BaseModel):
    amount: float


class TransferRequest(BaseModel):
    to_account_number: str
    amount: float


class AccountResponse(BaseModel):
    account_number: str
    account_holder_name: str
    balance: float
