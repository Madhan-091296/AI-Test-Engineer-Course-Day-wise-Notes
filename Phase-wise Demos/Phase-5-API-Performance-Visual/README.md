# Phase 5 Demo: API, Performance, Mobile, Visual, Accessibility and Security (Days 26-29)

Everything a tester checks beyond the UI happy path, in one runnable project: a Postman collection, an automated API suite with schema validation, a small load test with a pass/fail target, visual regression, an accessibility scan, SQL data checks, security probes, and an Appium walkthrough.

## Concept → code map

| Day | Concept | Where to show it |
| --- | --- | --- |
| 26 | REST, methods, status codes, headers, auth, Postman collections, variables, tests, Newman | [postman/](postman/) |
| 27 | Requests + Pytest, API client, fixtures with cleanup, JSON Schema, findings | [api/booking_client.py](api/booking_client.py), [schemas/](schemas/), [tests/api/](tests/api/) |
| 27 | AI-generated API tests from an OpenAPI spec | Step 3 below (Petstore spec) |
| 28 | Load test, think time, weights, percentiles, targets | [performance/locustfile.py](performance/locustfile.py), [performance/summarise_results.py](performance/summarise_results.py) |
| 28 | Mobile: Appium architecture, accessibility ids, device clouds | [mobile/appium_example.py](mobile/appium_example.py) |
| 29 | Visual regression, accessibility (axe, keyboard), SQL checks, OWASP probes | [tests/ui/](tests/ui/), [sql/db_check.py](sql/db_check.py), Step 7 below |

## Setup

```bash
cd "Phase-5-API-Performance-Visual"
python -m venv .venv
# Windows: .venv\Scripts\activate      macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
playwright install chromium
```

Postman desktop app for Step 1; Node.js for Newman (`npx newman`).

## Live demo steps

### 1. Postman (Day 26, 23 min)

1. Import `postman/restful-booker.postman_collection.json` and `postman/restful-booker.postman_environment.json`. Select the environment.
2. Send the requests in order. Show the request parts (method, URL, headers, JSON body) and the response (status, headers, body, time).
3. Open the **Tests** tab of "02 Auth" and "03 Create": assertions, and `pm.environment.set` passing `token` and `bookingId` to later requests.
4. Point out the API's quirks: `/ping` returns 201, DELETE returns 201. Real APIs have quirks; tests document them.
5. Run the whole collection with the Collection Runner, then from the command line (this is how CI runs it):

```bash
cd postman
npx newman run restful-booker.postman_collection.json -e restful-booker.postman_environment.json
```

Expected: 9 requests, 15 assertions, 0 failed.

### 2. The same checks as Python code (Day 27, 23 min)

```bash
pytest tests/api -v
```

Walk through: `BookingClient` (one place for URLs, auth, timeouts), the `booking_id` fixture (creates data, yields, deletes it: independent tests), `validate(..., schema=...)`, the parametrised test. Expected: 16 passed.

Then show the two `finding` tests: they pass **because the bugs exist** (bad credentials return 200 instead of 401; a missing field returns 500 instead of 400). Discuss: we report these as bugs and keep the tests so we notice when they are fixed.

### 3. AI-generated API tests from a spec (Day 27, 14 min)

Open https://petstore3.swagger.io and its spec (https://petstore3.swagger.io/api/v3/openapi.json). Paste the `/pet` part into an AI tool with the Day 27 prompt (use only status codes in the spec; record unknown behaviour with a comment). Review the result: timeouts present? invented status codes? tests independent? Run them.

### 4. Load test (Day 28, 18 min)

```bash
mkdir reports
locust -f performance/locustfile.py --headless -u 5 -r 1 -t 1m --csv reports/load
python performance/summarise_results.py reports/load_stats.csv
```

Keep it at 5 users at most: it is a shared free service. The script prints median, P95, P99 and error rate per endpoint, then **MET / NOT MET** against the target (P95 < 1500 ms, errors < 1%) and exits non-zero when not met, so it can gate a pipeline.

Real example from a trial run: median 220 ms but P95 7,878 ms (probably the free server waking up). That is exactly why targets use percentiles, not averages. Then ask an AI tool to interpret the CSV and check every number it quotes against the file.

For a live chart, run `locust -f performance/locustfile.py` and open http://localhost:8089.

### 5. Visual regression (Day 29, 14 min)

```bash
pytest tests/ui/test_visual.py      # first run: creates visual/baseline/inventory.png (skipped)
pytest tests/ui/test_visual.py      # second run: compares
```

`test_visual_bugs_are_detected` logs in as `visual_user` (deliberate layout bugs) and proves the comparison catches them. Open `visual/baseline/inventory.png` and `visual/actual/inventory_visual_user.png` side by side and spot the differences; upload both to an AI chat with vision and compare its list with yours.

Baselines depend on the machine (fonts, screen scaling): create them on the machine that runs the tests, and in CI use the same container every time.

### 6. Accessibility (Day 29, 10 min)

```bash
pytest tests/ui/test_accessibility.py -s
```

The scan gates on WCAG A/AA rules and prints best-practice findings (on the login page: `page-has-heading-one` and `region`). Open `reports/a11y-login.txt`, then ask AI to explain each finding in plain words and suggest the fix. The keyboard-only test logs in without a mouse.

### 7. SQL and security (Day 29, 14 min)

```bash
python sql/db_check.py
```

Six queries find a duplicate order, a zero total and an orphan order: typical data bugs behind a working UI.

Security probes to show live (on sites you are allowed to test):

| OWASP | Probe | Where |
| --- | --- | --- |
| A01 Access control | Open `/inventory.html` after logout | Phase 3 `test_inventory_not_reachable_after_logout` |
| A01 Access control | PUT without a token → 403 | `test_update_without_token_is_forbidden` |
| A03 Injection | `<script>alert(1)</script>` as first name at checkout: no pop-up | Manual, Sauce Demo |
| A05 Misconfiguration | Missing field → 500 instead of 400 | `test_finding_missing_field_returns_500` |
| A07 Auth failures | Wrong password → 200 instead of 401 | `test_finding_bad_credentials_return_200` |

### 8. Mobile walkthrough (Day 28, 10 min)

Read through [mobile/appium_example.py](mobile/appium_example.py): Appium server, UiAutomator2 driver, accessibility ids. Demo it on an emulator or a device-cloud free trial if available.

## Break it on purpose

| Break | What students see |
| --- | --- |
| Change `"totalprice": {"type": "integer"}` to `"string"` in the schema | Schema validation fails with the exact path |
| Remove `cookies=` from `BookingClient.update` | Update tests get 403 |
| Set `TOLERANCE = 0.0` in `test_visual.py` | Baseline test may fail on tiny rendering noise: why tolerance exists |
| Set `P95_TARGET_MS = 100` | The load test summary reports NOT MET |

## Student exercises (make it your own)

1. Add API tests for https://petstore3.swagger.io: CRUD on `/pet` with schema validation.
2. Add a POST weight change to the Locust file and compare P95 for GET and POST.
3. Scan the inventory and checkout pages for accessibility and write up the findings.
4. Write 5 more SQL checks for an order flow (for example, cancelled orders with no refund date).
