# Day 27: API Automation with AI

AI Test Engineer Course · Phase 5: API, Performance, Mobile and Visual Testing

📖 New word? Look it up in the [Glossary](../Glossary.md).

## Day at a glance

Today you turn yesterday's Postman checks into an automated Python suite with Requests and Pytest, add JSON schema validation, and use AI to generate API tests from an OpenAPI (Swagger) specification. You will automate 15 API checks.

| Block | Time | What happens |
| --- | --- | --- |
| Concepts | 45 min | Requests library, API client class, fixtures, schema validation, OpenAPI, AI test generation |
| Hands-on lab | 90 min | Automate 15 API checks for Restful Booker |
| Recap and assignment | 15 min | Quiz review, assignment brief |

**Learning objectives.** After today you can:

1. Send API requests and check responses with Python Requests.
2. Structure API tests with a client class and Pytest fixtures.
3. Validate response structure with JSON Schema.
4. Read an OpenAPI specification.
5. Generate API tests from a specification with AI and review them.

**Before you start.** Day 26 done. `pip install requests pytest jsonschema`.

## At work: where today's skill is used

> 🏢 **At work.** The backend team ships an API with 60 endpoints and a Swagger document. You have a week. Testing each one by hand in Postman would take the whole week and would have to be repeated every release. With Python and an AI assistant you build an automated API suite that runs on every code change.

## 1. Requests basics

```python
import requests

BASE = "https://restful-booker.herokuapp.com"

response = requests.get(f"{BASE}/booking/1", headers={"Accept": "application/json"}, timeout=10)
print(response.status_code)          # 200
print(response.headers["Content-Type"])
print(response.json())               # body as a Python dict
print(response.elapsed.total_seconds())   # response time
```

```python
payload = {
    "firstname": "Asha", "lastname": "Rao", "totalprice": 1500, "depositpaid": True,
    "bookingdates": {"checkin": "2027-01-10", "checkout": "2027-01-12"},
    "additionalneeds": "Breakfast",
}
response = requests.post(f"{BASE}/booking", json=payload,
                         headers={"Accept": "application/json"}, timeout=10)
booking_id = response.json()["bookingid"]
```

`json=` converts the dict to JSON and sets `Content-Type: application/json` for you. Always set a `timeout`, or a hanging server hangs your test run.

## 2. Structure: an API client and fixtures

![API test with fixtures](../images/d29-api-test-fixture.svg)

Keep URLs, headers and auth in one class, like a page object for APIs.

```python
# api/booking_client.py
import requests


class BookingClient:
    def __init__(self, base_url):
        self.base_url = base_url
        self.session = requests.Session()           # reuses connections and headers
        self.session.headers.update({"Accept": "application/json"})

    def auth_token(self, username, password):
        r = self.session.post(f"{self.base_url}/auth",
                              json={"username": username, "password": password}, timeout=10)
        return r.json().get("token")

    def create(self, booking):
        return self.session.post(f"{self.base_url}/booking", json=booking, timeout=10)

    def get(self, booking_id):
        return self.session.get(f"{self.base_url}/booking/{booking_id}", timeout=10)

    def update(self, booking_id, booking, token=None):
        cookies = {"token": token} if token else None
        return self.session.put(f"{self.base_url}/booking/{booking_id}",
                                json=booking, cookies=cookies, timeout=10)

    def partial_update(self, booking_id, fields, token):
        return self.session.patch(f"{self.base_url}/booking/{booking_id}",
                                  json=fields, cookies={"token": token}, timeout=10)

    def delete(self, booking_id, token):
        return self.session.delete(f"{self.base_url}/booking/{booking_id}",
                                   cookies={"token": token}, timeout=10)
```

```python
# conftest.py
import os

import pytest

from api.booking_client import BookingClient


@pytest.fixture(scope="session")
def client():
    return BookingClient(os.getenv("BOOKER_URL", "https://restful-booker.herokuapp.com"))


@pytest.fixture(scope="session")
def token(client):
    # demo credentials published in the API docs; real projects read these from environment variables
    return client.auth_token(os.getenv("BOOKER_USER", "admin"), os.getenv("BOOKER_PASS", "password123"))


@pytest.fixture
def booking_data():
    return {
        "firstname": "Asha", "lastname": "Rao", "totalprice": 1500, "depositpaid": True,
        "bookingdates": {"checkin": "2027-01-10", "checkout": "2027-01-12"},
        "additionalneeds": "Breakfast",
    }


@pytest.fixture
def booking_id(client, token, booking_data):
    """Create a booking for the test, and delete it afterwards."""
    booking_id = client.create(booking_data).json()["bookingid"]
    yield booking_id
    client.delete(booking_id, token)
```

The `booking_id` fixture makes each test independent: it creates its own data and cleans up.

## 3. JSON Schema validation

> 💡 **In plain words:** a JSON Schema is a form template: it says which boxes must be filled, with what type of answer. Validating a response against it catches a missing field or a number that suddenly became text.

A schema describes the expected structure: fields, types and required keys. It catches contract changes (a field renamed, a number sent as text) that value checks miss.

```python
# schemas/booking.py
BOOKING_SCHEMA = {
    "type": "object",
    "required": ["firstname", "lastname", "totalprice", "depositpaid", "bookingdates"],
    "properties": {
        "firstname": {"type": "string"},
        "lastname": {"type": "string"},
        "totalprice": {"type": "integer"},
        "depositpaid": {"type": "boolean"},
        "bookingdates": {
            "type": "object",
            "required": ["checkin", "checkout"],
            "properties": {
                "checkin": {"type": "string", "format": "date"},
                "checkout": {"type": "string", "format": "date"},
            },
        },
        "additionalneeds": {"type": "string"},
    },
}
```

```python
from jsonschema import validate

validate(instance=response.json(), schema=BOOKING_SCHEMA)   # raises ValidationError if it does not match
```

## 4. OpenAPI (Swagger) specifications

> 💡 **In plain words:** an OpenAPI file is the restaurant's full menu with ingredients: every endpoint, what to send and what comes back. Tools and AI can read it to generate tests.

An **OpenAPI specification** is a machine-readable description of an API: endpoints, methods, parameters, request and response schemas, status codes and auth. Swagger UI turns it into interactive documentation.

Example: the Swagger Petstore at https://petstore3.swagger.io (spec: https://petstore3.swagger.io/api/v3/openapi.json).

A spec is a perfect input for AI, because it contains exactly the rules a tester needs.

## 5. Generating API tests from a spec with AI

```
ROLE: You are an SDET writing API tests in Python with Requests and Pytest.

CONTEXT: Below is part of an OpenAPI 3 specification. Our framework uses a `client` fixture
(an API client class) and a `token` fixture. Tests must be independent: create their own data
and clean up with fixtures.

TASK: For the endpoints POST /pet, GET /pet/{petId}, PUT /pet and DELETE /pet/{petId}:
1. List test scenarios: positive, negative (missing required fields, wrong types, invalid ids),
   and status codes declared in the spec.
2. Write Pytest tests for them, including JSON Schema validation built from the spec's schemas.

CONSTRAINTS: Use only status codes and fields defined in the spec. Where the spec does not say
what happens (for example, an invalid type), write the test to record the actual behaviour and mark
it with a comment "# behaviour not in spec: confirm with team".
<spec> ... </spec>
```

Review the result with the Day 21 checklist, plus API-specific checks:

- Every request has a `timeout`.
- Tests do not depend on data created by other tests.
- Status codes in assertions exist in the spec.
- Schema matches the spec, not the AI's guess.

## 6. Hands-on lab: automate 15 API checks (90 min)

Build the project:

```
day29/
├── api/booking_client.py
├── schemas/booking.py
├── conftest.py
└── tests/test_booking_api.py
```

Here are the first tests; write the rest yourself (with AI help, reviewed).

```python
# tests/test_booking_api.py
import pytest
from jsonschema import validate

from schemas.booking import BOOKING_SCHEMA


def test_create_booking(client, token, booking_data):
    response = client.create(booking_data)
    assert response.status_code == 200
    body = response.json()
    assert body["booking"]["firstname"] == "Asha"
    validate(instance=body["booking"], schema=BOOKING_SCHEMA)
    client.delete(body["bookingid"], token)     # clean up


def test_get_booking(client, booking_id, booking_data):
    response = client.get(booking_id)
    assert response.status_code == 200
    assert response.json() == booking_data
    validate(instance=response.json(), schema=BOOKING_SCHEMA)


def test_update_without_token_is_forbidden(client, booking_id, booking_data):
    response = client.update(booking_id, booking_data)       # no token
    assert response.status_code == 403


def test_delete_booking(client, token, booking_data):
    booking_id = client.create(booking_data).json()["bookingid"]
    assert client.delete(booking_id, token).status_code == 201
    assert client.get(booking_id).status_code == 404


def test_response_time(client, booking_id):
    response = client.get(booking_id)
    assert response.elapsed.total_seconds() < 3
```

Add 10 more, for example:

1. PUT with token updates the total price.
2. PATCH changes only `additionalneeds`; other fields unchanged.
3. GET a non-existent id returns 404.
4. Auth with wrong password returns no token (check the body: this API returns 200 with `{"reason": "Bad credentials"}`; note it as a finding).
5. Parametrised: create bookings with 3 different names and prices.
6. Missing `firstname` in POST: record the actual status (it returns 500: a finding).
7. `totalprice` as a string: record the behaviour.
8. Checkout before check-in: record the behaviour.
9. GET `/booking?firstname=Asha` returns ids that include your new booking.
10. Content-Type of the response is JSON.

Then: give AI the Petstore spec for `/pet` endpoints and generate 5 tests with the prompt in section 5. Review and run them.

## 7. Assignment (due before Day 28)

1. Finish the 15 tests; all independent; run them twice in a row and in random order.
2. Write up every behaviour that looks like a bug (500 on missing field, 200 on bad credentials, etc.) as bug reports.
3. Add an HTML report and run the suite from the command line.

## 8. Quiz

<details><summary>1. Why always set `timeout` in Requests?</summary>

Without it, a request to a hanging server waits forever and blocks the test run.

</details>

<details><summary>2. What does `json=payload` do in `requests.post`?</summary>

Converts the dict to a JSON body and sets the Content-Type header to application/json.

</details>

<details><summary>3. What does JSON schema validation catch that value checks may miss?</summary>

Structural contract changes: missing required fields, wrong data types, renamed fields, unexpected nesting.

</details>

<details><summary>4. Why create test data in a fixture with teardown?</summary>

Each test gets its own fresh data and cleans up after itself, so tests are independent and the environment does not fill with junk.

</details>

<details><summary>5. What is an OpenAPI specification?</summary>

A machine-readable description of an API's endpoints, parameters, schemas, status codes and auth, used for documentation, code generation and test generation.

</details>

## 9. Interview questions with model answers

<details><summary>1. How have you automated API tests?</summary>

With Python Requests and Pytest: an API client class wrapping endpoints and auth, fixtures for tokens and test data with cleanup, assertions on status, body, headers and response time, JSON schema validation, parametrised data-driven tests, and reports in CI. I have also used Postman with Newman, and REST Assured in Java projects.

</details>

<details><summary>2. How do you use AI for API testing?</summary>

I give it the OpenAPI spec and my framework conventions, ask for scenarios and tests, and tell it to use only what the spec defines. I review for invented status codes or fields, missing timeouts and dependent tests, then run them. It is very effective because the spec is precise input.

</details>

<details><summary>3. What is contract testing?</summary>

Checking that a provider API and its consumers agree on the request and response structure. Schema validation against the OpenAPI spec is a simple form; tools such as Pact do consumer-driven contract testing.

</details>

## 10. Recap

1. Requests + Pytest = fast, readable API tests; always set timeouts.
2. Wrap endpoints in a client class; manage tokens and data in fixtures.
3. Validate schemas to catch contract changes.
4. OpenAPI specs are ideal input for AI-generated tests.
5. Record unexpected API behaviour as findings, not as "expected".
