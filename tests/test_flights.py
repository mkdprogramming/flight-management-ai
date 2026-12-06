from fastapi.testclient import TestClient
from src.main import app
from src.risk import delay_risk

client = TestClient(app)

def test_list_and_filter():
    assert len(client.get("/flights").json()) == 5
    assert len(client.get("/flights", params={"origin": "DAC", "destination": "CGP"}).json()) == 1

def test_book_reduces_seats():
    before = client.get("/flights/BG101").json()["seats_left"]
    r = client.post("/book", json={"flight_id": "BG101", "passenger": "Muktadir Rahman", "seats": 2})
    assert r.status_code == 200 and r.json()["status"] == "confirmed"
    assert client.get("/flights/BG101").json()["seats_left"] == before - 2
    assert client.get(f"/bookings/{r.json()['booking_id']}").status_code == 200

def test_book_unknown_flight():
    assert client.post("/book", json={"flight_id": "XX999", "passenger": "Ali", "seats": 1}).status_code == 404

def test_delay_risk():
    assert delay_risk(9, 9, 2, 0.95)["risk_level"] == "High"
    assert delay_risk(1, 1, 12, 0.2)["risk_level"] == "Low"
    assert client.post("/delay-risk", json={"weather": 2, "congestion": 2, "hour": 12, "load_factor": 0.3}).status_code == 200

def test_health():
    assert client.get("/health").json()["status"] == "ok"
