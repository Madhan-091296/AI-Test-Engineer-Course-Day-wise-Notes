# Day 26: API Testing Fundamentals

AI Test Engineer Course · Phase 5: API, Performance, Mobile and Visual Testing

📖 New word? Look it up in the [Glossary](../Glossary.md).

## Day at a glance

Most of an application's logic sits behind APIs, and API tests are faster and more stable than UI tests. Today you learn how REST APIs work (methods, status codes, headers, authentication, JSON) and test a public API in Postman, with collections, variables and test scripts.

| Block | Time | What happens |
| --- | --- | --- |
| Concepts | 45 min | Client-server, REST, HTTP methods, status codes, headers, auth, JSON, what to test in an API |
| Hands-on lab | 90 min | Test Restful Booker in Postman: collection, environment, tests |
| Recap and assignment | 15 min | Quiz review, assignment brief |

**Learning objectives.** After today you can:

1. Explain what an API is and how REST works.
2. Use GET, POST, PUT, PATCH and DELETE correctly.
3. Read status codes and headers.
4. Explain common authentication methods.
5. Build a Postman collection with environment variables and test scripts.

**Before you start.** Install Postman (https://www.postman.com/downloads) and create a free account.

## At work: where today's skill is used

> 🏢 **At work.** The mobile app, the website and the partner integrations all talk to the same backend through APIs. A bug there breaks all of them at once. API tests also run many times faster than UI tests and find bugs before a screen even exists. Most product companies expect testers to test APIs.

## 1. What an API is

![API request flow](../images/d28-api-flow.svg)

> 💡 **In plain words:** an API is a restaurant waiter. The app (the customer) does not go into the kitchen (the server); it gives an order in a fixed format, and the waiter brings back the food, or says the kitchen is out of it (an error code).

An **API (Application Programming Interface)** lets one program talk to another. When you click "Place order", the web page sends a request to the server's API, and the server sends a response.

```
Client (browser, mobile app, test)  --request-->  Server (API)  --> database
                                    <--response--
```

**REST** is the most common style: resources (bookings, users, orders) have URLs, and HTTP methods say what to do with them. Other styles you may meet: **GraphQL** (one endpoint, client asks for exact fields) and **SOAP** (older, XML-based).

## 2. Anatomy of a request and response

```
POST https://restful-booker.herokuapp.com/booking        ← method + URL (endpoint)
Content-Type: application/json                            ← headers
Accept: application/json

{                                                         ← body (JSON)
  "firstname": "Asha",
  "lastname": "Rao",
  "totalprice": 1500,
  "depositpaid": true,
  "bookingdates": {"checkin": "2027-01-10", "checkout": "2027-01-12"},
  "additionalneeds": "Breakfast"
}
```

```
HTTP/1.1 200 OK                                           ← status code
Content-Type: application/json; charset=utf-8             ← response headers

{"bookingid": 1234, "booking": { ... }}                   ← response body
```

URL parts: `https://api.example.com/v1/users/42?include=orders&page=2`
- Base URL: `https://api.example.com`
- Path: `/v1/users/42` (42 is a **path parameter**)
- Query parameters: `include=orders`, `page=2`

## 3. HTTP methods

![HTTP methods](../images/d28-http-methods.svg)

> 💡 **In plain words:** methods are the verbs of an order: **GET** = "show me the menu", **POST** = "place a new order", **PUT/PATCH** = "change my order", **DELETE** = "cancel my order".

| Method | Purpose | Example | Body? |
| --- | --- | --- | --- |
| GET | Read | `GET /booking/1` | No |
| POST | Create | `POST /booking` | Yes |
| PUT | Replace the whole resource | `PUT /booking/1` | Yes (all fields) |
| PATCH | Update some fields | `PATCH /booking/1` | Yes (changed fields) |
| DELETE | Delete | `DELETE /booking/1` | Usually no |

**Idempotent** means calling it many times has the same effect as once: GET, PUT and DELETE are idempotent; POST is not (two POSTs create two bookings).

## 4. Status codes

![Status codes](../images/d28-status-codes.svg)

> 💡 **In plain words:** status codes are the waiter's short answers: **2xx** "here you go", **4xx** "you ordered wrong" (404: no such dish, 401: who are you?), **5xx** "the kitchen had a problem".

| Range | Meaning | Common codes |
| --- | --- | --- |
| 2xx | Success | 200 OK, 201 Created, 204 No Content |
| 3xx | Redirect | 301 Moved Permanently, 304 Not Modified |
| 4xx | Client error (the request is wrong) | 400 Bad Request, 401 Unauthorized (not logged in), 403 Forbidden (logged in, not allowed), 404 Not Found, 405 Method Not Allowed, 409 Conflict, 422 Unprocessable Entity, 429 Too Many Requests |
| 5xx | Server error (the server failed) | 500 Internal Server Error, 502 Bad Gateway, 503 Service Unavailable, 504 Gateway Timeout |

A 500 in response to bad input is always a bug: the server should return a 4xx with a clear message.

## 5. Headers and authentication

> 💡 **In plain words:** headers are the notes on the envelope (language, format, who you are). An **auth token** is a wristband at an event: you show it with each request instead of logging in every time.

Common headers: `Content-Type` (format of the body you send), `Accept` (format you want back), `Authorization` (credentials), `Cookie`.

| Auth method | How it works |
| --- | --- |
| API key | A key in a header or query parameter: `x-api-key: abc123` |
| Basic auth | `Authorization: Basic <base64 of username:password>` |
| Bearer token | `Authorization: Bearer <token>`, usually a JWT from a login call |
| OAuth 2.0 | A token issued by an authorisation server after the user consents ("Login with Google") |
| Cookie / session | The server sets a cookie after login; the client sends it back |

Restful Booker uses a token from `POST /auth`, sent as a cookie: `Cookie: token=<token>`.

## 6. What to test in an API

| Area | Checks |
| --- | --- |
| Status code | Correct code for success and for every error |
| Body | Correct values, data types, required fields present |
| Schema | Structure matches the contract (Day 27) |
| Headers | Content-Type, caching, security headers |
| Negative | Missing fields, wrong types, invalid values, extra fields |
| Auth | No token → 401; wrong user → 403; expired token |
| Business rules | Checkout date after check-in; price not negative |
| Performance | Response time within limit (for example under 500 ms) |
| Idempotency | Repeating PUT or DELETE behaves correctly |
| CRUD flow | Create → read → update → read → delete → read gives 404 |

## 7. Postman essentials

- **Collection:** a folder of saved requests.
- **Environment:** a set of variables, for example `baseUrl` = `https://restful-booker.herokuapp.com`. Use them as `{{baseUrl}}/booking`.
- **Tests tab** (post-response scripts, JavaScript):

```javascript
pm.test("Status is 200", () => pm.response.to.have.status(200));

pm.test("Booking has the right first name", () => {
    const body = pm.response.json();
    pm.expect(body.booking.firstname).to.eql("Asha");
});

pm.test("Response time under 2000 ms", () => {
    pm.expect(pm.response.responseTime).to.be.below(2000);
});

// save a value for the next request
pm.environment.set("bookingId", pm.response.json().bookingid);
```

- **Collection runner:** runs every request in order, optionally with a CSV data file.
- **Newman:** runs collections from the command line (for CI): `npm install -g newman`, then `newman run collection.json -e env.json`.

## 8. Hands-on lab: test Restful Booker in Postman (90 min)

API docs: https://restful-booker.herokuapp.com/apidoc/index.html. Start with a warm-up on https://jsonplaceholder.typicode.com (`GET /posts/1`, `POST /posts`).

### Step 1: Set up (10 min)

Create an environment "Restful Booker" with `baseUrl` = `https://restful-booker.herokuapp.com`. Create a collection "Booking API".

### Step 2: Requests with tests (60 min)

Build these requests in order, each with tests:

1. `GET {{baseUrl}}/ping` → 201 (this API returns 201 for its health check: an example of an API with unusual codes).
2. `POST {{baseUrl}}/auth` with body `{"username": "admin", "password": "password123"}` → save `token`.
3. `POST {{baseUrl}}/booking` (body from section 2, header `Accept: application/json`) → 200, save `bookingId`, check first name.
4. `GET {{baseUrl}}/booking/{{bookingId}}` → 200, check the dates.
5. `PUT {{baseUrl}}/booking/{{bookingId}}` with header `Cookie: token={{token}}` and changed `totalprice` → 200, check the new price.
6. `PATCH {{baseUrl}}/booking/{{bookingId}}` with `{"additionalneeds": "Dinner"}` and the cookie → 200.
7. `DELETE {{baseUrl}}/booking/{{bookingId}}` with the cookie → 201 (another unusual code: note it).
8. `GET {{baseUrl}}/booking/{{bookingId}}` → 404.

### Step 3: Negative tests (20 min)

- PUT without the token → expect 403.
- POST with `totalprice` as text `"abc"` → what happens? Is it correct?
- POST with checkout before check-in → is it accepted? Should it be?
- GET `/booking/999999999` → 404?

Record every unexpected behaviour as a finding.

## 9. Assignment (due before Day 27)

1. Run the whole collection with the Collection Runner, then export it and run it with Newman.
2. Add a CSV data file with 5 bookings and run the POST request data-driven.
3. Write 10 API test scenarios (positive, negative, auth, business rules) for a "create order" API of an e-commerce site.

## 10. Quiz

<details><summary>1. What is the difference between PUT and PATCH?</summary>

PUT replaces the whole resource (send all fields); PATCH updates only the fields you send.

</details>

<details><summary>2. What is the difference between 401 and 403?</summary>

401: not authenticated (no or invalid credentials). 403: authenticated, but not allowed to do this.

</details>

<details><summary>3. Which methods are idempotent?</summary>

GET, PUT and DELETE (also HEAD and OPTIONS). POST is not.

</details>

<details><summary>4. A bad input returns 500. Is that a bug?</summary>

Yes. Invalid input should produce a 4xx with a clear message; 500 means the server failed to handle it.

</details>

<details><summary>5. What is a query parameter?</summary>

A key-value pair after `?` in the URL, such as `?page=2`, usually used for filtering, sorting or paging.

</details>

<details><summary>6. How do you pass a value from one Postman request to the next?</summary>

Save it in a test script with `pm.environment.set("name", value)` and use `{{name}}` in the next request.

</details>

## 11. Interview questions with model answers

<details><summary>1. What do you test in an API?</summary>

Status codes, response body values and types, schema, headers, negative inputs, authentication and authorisation, business rules, response time, and full CRUD flows, including that deleted data is really gone.

</details>

<details><summary>2. Why test at the API level instead of only the UI?</summary>

API tests are faster, more stable and find bugs closer to their source. They cover business logic and error handling that the UI may hide, and they can run before the UI exists.

</details>

<details><summary>3. Explain common status codes.</summary>

200 OK, 201 Created, 204 No Content, 400 Bad Request, 401 Unauthorized, 403 Forbidden, 404 Not Found, 409 Conflict, 422 validation error, 429 rate limit, 500 server error, 503 service unavailable.

</details>

<details><summary>4. How do you handle authentication in API tests?</summary>

Get a token from the auth endpoint at the start (or a fixture), store it in a variable, and send it in the Authorization header or cookie. Also test without a token, with an expired token and with a token for the wrong user.

</details>

## 12. Recap

1. APIs carry most business logic; test them directly.
2. Methods: GET read, POST create, PUT replace, PATCH update, DELETE remove.
3. 2xx success, 4xx client error, 5xx server error; 500 on bad input is a bug.
4. Test codes, body, schema, auth, negatives and business rules.
5. Postman collections, environments and tests make API checks repeatable.
