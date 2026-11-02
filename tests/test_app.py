import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from app import app  # noqa: E402


def client():
    app.config["TESTING"] = True
    return app.test_client()


def test_home():
    assert client().get("/").status_code == 200


def test_search():
    r = client().get("/search?q=amber")
    assert b"Baltic" in r.data


def test_login():
    r = client().post("/login", data={"username": "astrid", "password": "shieldmaiden"})
    assert r.status_code == 302
