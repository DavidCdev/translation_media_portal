from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_site_register_and_push():
    r = client.post("/sites/", json={"url": "http://example.com","metadata":{"env":"prod"}})
    assert r.status_code == 200
    r = client.get("/sites/")
    assert r.status_code == 200
    assert isinstance(r.json(), list)


def test_locks():
    # create translation
    r = client.post("/translations/", json={"key": "foo.bar","locale": "en","content": "hello"})
    tid = r.json()["id"]
    r = client.post(f"/translations/{tid}/lock", json={"owner": "alice"})
    assert r.status_code == 200
    assert r.json()["acquired"] is True

    # second attempt should fail
    r = client.post(f"/translations/{tid}/lock", json={"owner": "bob"})
    assert r.status_code == 200
    assert r.json()["acquired"] is False

    # release
    r = client.post(f"/translations/{tid}/unlock", json={"owner": "alice"})
    assert r.status_code == 200
    assert r.json()["released"] is True


