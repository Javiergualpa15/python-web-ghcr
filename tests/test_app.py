from app import app, sumar


def test_sumar_positivos():
    assert sumar(5, 3) == 8


def test_sumar_negativos():
    assert sumar(-5, -3) == -8


def test_sumar_cero():
    assert sumar(5, 0) == 5


def test_ruta_inicio():
    client = app.test_client()
    response = client.get("/")

    assert response.status_code == 200
    assert b"Bienvenido" in response.data


def test_ruta_sumar():
    client = app.test_client()
    response = client.get("/sumar/5/3")

    assert response.status_code == 200
    assert response.get_json() == {"resultado": 8}