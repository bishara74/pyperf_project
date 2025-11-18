from fastapi.testclient import TestClient
from api.main import app  

client = TestClient(app)

def test_root_endpoint():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Welcome to PyPerf! Use /calculate/{number}"}

def test_calculate_endpoint():
    
    response = client.get("/calculate/10")
    assert response.status_code == 200
    assert response.json() == {"number": 10, "fib_result": 55}

def test_calculate_another_number():
    response = client.get("/calculate/20")
    assert response.status_code == 200
    assert response.json() == {"number": 20, "fib_result": 6765}