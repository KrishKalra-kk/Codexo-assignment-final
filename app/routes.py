from fastapi import APIRouter, HTTPException, status

from app.schemas import CreateAccountRequest, AmountRequest, AccountResponse, TransferRequest
from app.service import AccountService
from app.exceptions import (
    AccountAlreadyExistsError,
    AccountNotFoundError,
    InvalidTransactionError,
)

router = APIRouter(prefix="/accounts", tags=["accounts"])

# Single shared service instance backing all routes (in-memory store).
account_service = AccountService()


@router.post("", response_model=AccountResponse, status_code=status.HTTP_201_CREATED)
def create_account(payload: CreateAccountRequest):
    try:
        account = account_service.create_account(
            payload.account_number, payload.account_holder_name, payload.initial_balance
        )
    except InvalidTransactionError as exc:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(exc))
    except AccountAlreadyExistsError as exc:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=str(exc))
    return account.to_dict()


@router.get("", response_model=list[AccountResponse])
def get_all_accounts():
    return [account.to_dict() for account in account_service.get_all_accounts()]


@router.get("/{account_number}", response_model=AccountResponse)
def get_account(account_number: str):
    try:
        account = account_service.get_account(account_number)
    except AccountNotFoundError as exc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(exc))
    return account.to_dict()


@router.post("/{account_number}/deposit", response_model=AccountResponse)
def deposit(account_number: str, payload: AmountRequest):
    try:
        account = account_service.deposit(account_number, payload.amount)
    except AccountNotFoundError as exc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(exc))
    except InvalidTransactionError as exc:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(exc))
    return account.to_dict()


@router.post("/{account_number}/withdraw", response_model=AccountResponse)
def withdraw(account_number: str, payload: AmountRequest):
    try:
        account = account_service.withdraw(account_number, payload.amount)
    except AccountNotFoundError as exc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(exc))
    except InvalidTransactionError as exc:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(exc))
    return account.to_dict()


# --- Bonus endpoints ---

@router.post("/{account_number}/transfer", response_model=AccountResponse)
def transfer(account_number: str, payload: TransferRequest):
    """Transfer money from account_number to payload.to_account_number.
    Returns the source account's updated details."""
    try:
        source, _destination = account_service.transfer(
            account_number, payload.to_account_number, payload.amount
        )
    except AccountNotFoundError as exc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(exc))
    except InvalidTransactionError as exc:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(exc))
    return source.to_dict()


@router.delete("/{account_number}", status_code=status.HTTP_204_NO_CONTENT)
def delete_account(account_number: str):
    try:
        account_service.delete_account(account_number)
    except AccountNotFoundError as exc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(exc))
