from app import app, add, subtract


def test_add():
    assert add(2, 3) == 5


def test_add_zero():
    assert add(5, 0) == 5


def test_subtract():
    assert subtract(5, 3) == 2


def test_subtract_negative():
    assert subtract(3, 5) == -2


def test_home():
    client = app.test_client()
    response = client.get("/")

    assert response.status_code == 200
    assert response.json["message"] == "Hello from Container World"
