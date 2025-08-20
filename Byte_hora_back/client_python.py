import requests

BASE = "http://localhost:8000"


def register(email, password):
    r = requests.post(
        f"{BASE}/auth/register",
        json={"email": email, "password": password},
        timeout=5,
    )
    return r.json()


def login(email, password):
    r = requests.post(
        f"{BASE}/auth/login", json={"email": email, "password": password}, timeout=5
    )
    return r.json()


