"""Restful Booker API tests (Days 26-27): status codes, body, schema, auth, CRUD, negatives, timing."""
import pytest
from jsonschema import validate

from schemas.booking_schema import BOOKING, CREATED

pytestmark = pytest.mark.api


def test_health_check(client):
    assert client.ping().status_code == 201          # this API uses 201 for /ping (documented quirk)


def test_auth_returns_token(client):
    response = client.auth("admin", "password123")
    assert response.status_code == 200
    assert len(response.json()["token"]) > 5


def test_create_booking(client, token, booking_data):
    response = client.create(booking_data)
    assert response.status_code == 200
    body = response.json()
    validate(instance=body, schema=CREATED)
    assert body["booking"] == booking_data
    client.delete(body["bookingid"], token)          # clean up


def test_get_booking(client, booking_id, booking_data):
    response = client.get(booking_id)
    assert response.status_code == 200
    assert response.headers["Content-Type"].startswith("application/json")
    validate(instance=response.json(), schema=BOOKING)
    assert response.json() == booking_data


def test_update_booking_with_token(client, token, booking_id, booking_data):
    changed = {**booking_data, "totalprice": 1800}
    response = client.update(booking_id, changed, token)
    assert response.status_code == 200
    assert client.get(booking_id).json()["totalprice"] == 1800


def test_update_without_token_is_forbidden(client, booking_id, booking_data):
    assert client.update(booking_id, booking_data).status_code == 403


def test_patch_changes_only_one_field(client, token, booking_id, booking_data):
    assert client.patch(booking_id, {"additionalneeds": "Dinner"}, token).status_code == 200
    after = client.get(booking_id).json()
    assert after["additionalneeds"] == "Dinner"
    assert {k: v for k, v in after.items() if k != "additionalneeds"} == \
           {k: v for k, v in booking_data.items() if k != "additionalneeds"}


def test_delete_then_get_returns_404(client, token, booking_data):
    new_id = client.create(booking_data).json()["bookingid"]
    assert client.delete(new_id, token).status_code == 201   # another quirk: 201 for delete
    assert client.get(new_id).status_code == 404


def test_get_unknown_id_returns_404(client):
    assert client.get(999999999).status_code == 404


def test_search_by_name_finds_new_booking(client, booking_id):
    ids = [b["bookingid"] for b in client.search(firstname="Asha", lastname="Rao").json()]
    assert booking_id in ids


@pytest.mark.parametrize("name, price", [("Ravi", 900), ("Meera", 2500), ("José", 1200)])
def test_create_many_bookings(client, token, booking_data, name, price):
    data = {**booking_data, "firstname": name, "totalprice": price}
    body = client.create(data).json()
    assert body["booking"]["firstname"] == name and body["booking"]["totalprice"] == price
    client.delete(body["bookingid"], token)


def test_response_time_under_3_seconds(client, booking_id):
    assert client.get(booking_id).elapsed.total_seconds() < 3


# ---- Findings: behaviour that looks wrong. They PASS while the bug exists, so the suite records
# ---- reality; when the API is fixed they fail and tell you to update the expectation.

@pytest.mark.finding
def test_finding_bad_credentials_return_200(client):
    response = client.auth("admin", "wrong")
    assert response.status_code == 200                      # should be 401
    assert response.json() == {"reason": "Bad credentials"}


@pytest.mark.finding
def test_finding_missing_field_returns_500(client, booking_data):
    data = {k: v for k, v in booking_data.items() if k != "firstname"}
    assert client.create(data).status_code == 500           # should be 400 with a message
