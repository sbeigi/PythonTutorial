from fastapi.testclient import TestClient

from example import app


with TestClient(app) as client:
    created = client.post("/bookings", json={"room": "A1", "seats": 2})
    assert created.status_code == 201
    assert created.json() == {"id": 1, "room": "A1", "seats": 2}
    found = client.get("/bookings/1")
    assert found.status_code == 200 and found.json() == created.json()
    limited = client.get("/bookings", params={"limit": 1})
    assert limited.status_code == 200 and limited.json() == [created.json()]
    missing = client.get("/bookings/99")
    assert missing.status_code == 404
    invalid = client.post("/bookings", json={"room": "A1", "seats": 0})
    assert invalid.status_code == 422
    print(created.status_code, created.json())
    print(found.status_code, found.json())
    print(limited.status_code, limited.json())
    print(missing.status_code, missing.json())
    print(invalid.status_code, invalid.json()["detail"][0]["loc"])
