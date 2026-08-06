from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def _create(account_number="ACC101", holder="Rahul Sharma", balance=5000):
    return client.post("/accounts", json={
        "account_number": account_number,
        "account_holder_name": holder,
        "initial_balance": balance,
    })


def test_create_account_success():
    resp = _create()
    assert resp.status_code == 201
    assert resp.json()["balance"] == 5000


def test_create_account_duplicate():
    _create("ACC201")
    resp = _create("ACC201")
    assert resp.status_code == 409


def test_create_account_negative_balance():
    resp = _create("ACC202", balance=-10)
    assert resp.status_code == 400


def test_deposit_success():
    _create("ACC301")
    resp = client.post("/accounts/ACC301/deposit", json={"amount": 1000})
    assert resp.status_code == 200
    assert resp.json()["balance"] == 6000


def test_deposit_invalid_amount():
    _create("ACC302")
    resp = client.post("/accounts/ACC302/deposit", json={"amount": -5})
    assert resp.status_code == 400


def test_deposit_account_not_found():
    resp = client.post("/accounts/NOPE/deposit", json={"amount": 100})
    assert resp.status_code == 404


def test_withdraw_success():
    _create("ACC401")
    resp = client.post("/accounts/ACC401/withdraw", json={"amount": 500})
    assert resp.status_code == 200
    assert resp.json()["balance"] == 4500


def test_withdraw_insufficient_balance():
    _create("ACC402", balance=100)
    resp = client.post("/accounts/ACC402/withdraw", json={"amount": 500})
    assert resp.status_code == 400
    # balance must be unchanged
    get_resp = client.get("/accounts/ACC402")
    assert get_resp.json()["balance"] == 100


def test_get_account_not_found():
    resp = client.get("/accounts/GHOST")
    assert resp.status_code == 404


def test_get_all_accounts():
    resp = client.get("/accounts")
    assert resp.status_code == 200
    assert isinstance(resp.json(), list)


def test_transfer_success():
    _create("ACC501", balance=1000)
    _create("ACC502", balance=0)
    resp = client.post("/accounts/ACC501/transfer", json={"to_account_number": "ACC502", "amount": 300})
    assert resp.status_code == 200
    assert resp.json()["balance"] == 700
    dest = client.get("/accounts/ACC502")
    assert dest.json()["balance"] == 300


def test_delete_account():
    _create("ACC601")
    resp = client.delete("/accounts/ACC601")
    assert resp.status_code == 204
    resp2 = client.get("/accounts/ACC601")
    assert resp2.status_code == 404
