"""API client for Restful Booker (Day 27): one place for URLs, headers, auth and timeouts."""
import requests

TIMEOUT = 15  # seconds; never call an API without a timeout


class BookingClient:
    def __init__(self, base_url: str):
        self.base_url = base_url.rstrip("/")
        self.session = requests.Session()
        self.session.headers.update({"Accept": "application/json"})

    def ping(self):
        return self.session.get(f"{self.base_url}/ping", timeout=TIMEOUT)

    def auth(self, username: str, password: str):
        return self.session.post(f"{self.base_url}/auth",
                                 json={"username": username, "password": password}, timeout=TIMEOUT)

    def create(self, booking: dict):
        return self.session.post(f"{self.base_url}/booking", json=booking, timeout=TIMEOUT)

    def get(self, booking_id: int):
        return self.session.get(f"{self.base_url}/booking/{booking_id}", timeout=TIMEOUT)

    def search(self, **params):
        return self.session.get(f"{self.base_url}/booking", params=params, timeout=TIMEOUT)

    def update(self, booking_id: int, booking: dict, token: str | None = None):
        cookies = {"token": token} if token else None
        return self.session.put(f"{self.base_url}/booking/{booking_id}", json=booking,
                                cookies=cookies, timeout=TIMEOUT)

    def patch(self, booking_id: int, fields: dict, token: str):
        return self.session.patch(f"{self.base_url}/booking/{booking_id}", json=fields,
                                  cookies={"token": token}, timeout=TIMEOUT)

    def delete(self, booking_id: int, token: str):
        return self.session.delete(f"{self.base_url}/booking/{booking_id}",
                                   cookies={"token": token}, timeout=TIMEOUT)
