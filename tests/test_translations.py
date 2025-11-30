from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_create_edit_state_cycle():
    payload = {"key": "home.title", "locale": "es", "content": "Hola"}
    r = client.post("/translations/", json=payload)
    assert r.status_code == 200
    t = r.json()
    tid = t["id"]

    # edit
    r = client.post(f"/translations/{tid}/edit", json={"content": "Hola Mundo"})
    assert r.status_code == 200
    assert r.json()["content"] == "Hola Mundo"

    # move state
    r = client.post(f"/translations/{tid}/state", json={"state": "In Review"})
    assert r.status_code == 200
    assert r.json()["state"] == "In Review"
