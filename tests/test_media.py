from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_media_deduplication():
    files = {"file": ("hello.txt", b"hello world", "text/plain")}
    r1 = client.post("/media/", files=files)
    assert r1.status_code == 200
    res1 = r1.json()
    assert res1["duplicate"] is False

    # upload same content again
    r2 = client.post("/media/", files=files)
    assert r2.status_code == 200
    res2 = r2.json()
    assert res2["duplicate"] is True
