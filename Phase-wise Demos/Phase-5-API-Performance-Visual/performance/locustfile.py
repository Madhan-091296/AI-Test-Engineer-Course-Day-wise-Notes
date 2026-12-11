"""Small load test for Restful Booker (Day 28).

Restful Booker is a SHARED public demo: keep it tiny (5 users max, 1 minute).
Run:  locust -f performance/locustfile.py --headless -u 5 -r 1 -t 1m --csv reports/load
"""
from locust import HttpUser, between, task

BOOKING = {
    "firstname": "Load", "lastname": "Test", "totalprice": 100, "depositpaid": True,
    "bookingdates": {"checkin": "2027-01-10", "checkout": "2027-01-11"},
}


class BookingUser(HttpUser):
    host = "https://restful-booker.herokuapp.com"
    wait_time = between(1, 3)                          # think time, like a real user

    @task(5)                                           # weights: browsing is 5x more common
    def list_bookings(self):
        self.client.get("/booking", name="GET /booking")

    @task(3)
    def view_booking(self):
        with self.client.get("/booking/1", name="GET /booking/{id}", catch_response=True) as r:
            if r.status_code == 404:
                r.success()                            # ids change on this demo; 404 is acceptable
            elif r.elapsed.total_seconds() > 2:
                r.failure("Too slow: over 2 seconds")

    @task(1)
    def create_booking(self):
        self.client.post("/booking", json=BOOKING, headers={"Accept": "application/json"},
                         name="POST /booking")
