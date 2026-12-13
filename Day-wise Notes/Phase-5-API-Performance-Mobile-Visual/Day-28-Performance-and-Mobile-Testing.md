# Day 28: Performance and Mobile Testing Overview

AI Test Engineer Course · Phase 5: API, Performance, Mobile and Visual Testing

📖 New word? Look it up in the [Glossary](../Glossary.md).

## Day at a glance

Today is a broad overview of two specialist areas every test engineer should understand: performance testing (does it stay fast under load?) and mobile testing (does it work on real phones?). You will run a small load test with Locust and ask AI to interpret the results, and see how Appium and device clouds work.

| Block | Time | What happens |
| --- | --- | --- |
| Concepts | 45 min | Performance test types and metrics, Locust and JMeter, mobile app types, Appium, device clouds |
| Hands-on lab | 90 min | A small load test with Locust; AI interprets the results; Appium walkthrough |
| Recap and assignment | 15 min | Quiz review, assignment brief |

**Learning objectives.** After today you can:

1. Name the types of performance tests and when to use each.
2. Explain the key metrics: response time percentiles, throughput, error rate, resource use.
3. Write and run a basic Locust load test.
4. Use AI to interpret load test results, and check its interpretation.
5. Explain native, hybrid and mobile web apps, Appium, and device clouds.

**Before you start.** Day 27 done. `pip install locust`.

## At work: where today's skill is used

> 🏢 **At work.** A sale starts at 8 p.m. and 50,000 people will hit the site at once. Last year it crashed at 8:02. This year you run a load test a week before, find the slow database query and fix it. In the same team, someone must also check the app on a cheap Android phone with a weak network, because that is what many customers actually use.

## Part 1: Performance testing

### 1. Types of performance tests

![Performance test types](../images/d30-perf-types.svg)

> 💡 **In plain words:** **load** test: a normal busy Saturday in a shop. **Stress** test: Black Friday, until something breaks. **Spike** test: a bus full of tourists arriving at once. **Soak** test: staying open for 48 hours straight to see what wears out.

| Type | Question | Shape of load |
| --- | --- | --- |
| Load | Does it meet targets at expected traffic? | Ramp up to normal peak, hold |
| Stress | Where does it break, and how does it recover? | Increase until failure |
| Spike | Can it handle a sudden jump? | Sudden burst (a sale starts) |
| Soak / endurance | Does it degrade over time (memory leaks)? | Normal load for hours |
| Scalability | Does adding servers add capacity? | Load at different infrastructure sizes |
| Volume | Does it cope with large data? | Big database, large files |

### 2. Key metrics

> 💡 **In plain words:** **P95 response time** means 95 of every 100 customers were served within this time; it shows the experience of the unlucky ones, which an average hides.

| Metric | Meaning | Why it matters |
| --- | --- | --- |
| Response time | Time from request to full response | User experience |
| Percentiles (P50, P90, P95, P99) | P95 = 95% of requests were faster than this | Averages hide slow outliers; targets use P95 or P99 |
| Throughput (RPS) | Requests handled per second | Capacity |
| Error rate | % of failed requests | Stability under load |
| Concurrent users | Users active at the same time | Load level |
| CPU, memory, DB connections | Server resource use | Where the bottleneck is |

Example target (SLA): "At 500 concurrent users, P95 response time under 800 ms and error rate under 1%."

**Why percentiles?** If 95 requests take 200 ms and 5 take 10 seconds, the average is about 690 ms, which looks fine, but 1 user in 20 waits 10 seconds. P95 or P99 shows that.

### 3. Tools

| Tool | Notes |
| --- | --- |
| **Locust** | Python; tests are code; web UI with live charts; easy to start |
| **JMeter** | Java GUI tool; very widely used; test plans in XML; thread groups, samplers, listeners |
| k6 | JavaScript tests; command-line; good for CI |
| Gatling | Scala/Java/Kotlin; strong reports |
| Browser tools | Lighthouse and DevTools Performance tab for front-end speed |

**JMeter basics you should recognise:** Test Plan → Thread Group (users, ramp-up, loops) → Samplers (HTTP Request) → Config elements (CSV data, HTTP header manager) → Assertions → Listeners (Summary Report, Aggregate Report). Run large tests in non-GUI mode: `jmeter -n -t plan.jmx -l results.jtl -e -o report/`.

### 4. Rules for load testing

- **Only load test systems you own or have written permission to test.** A load test against someone else's site can look like an attack.
- Test in a production-like environment, never production without approval.
- Start small, increase step by step, and watch the server metrics, not only the client.
- Think time: real users pause between clicks; add waits so the load is realistic.

## Part 2: Mobile testing

### 5. Types of mobile apps

| Type | What it is | Example |
| --- | --- | --- |
| Native | Built for one platform (Kotlin/Java for Android, Swift for iOS) | Most banking apps |
| Hybrid | Web content inside a native shell | Ionic, some Cordova apps |
| Mobile web | A website opened in the phone's browser | m.example.com |
| Cross-platform | One codebase compiled for both | Flutter, React Native |

### 6. What is different about mobile testing

- Many devices, screen sizes, OS versions (Android fragmentation).
- Interruptions: calls, notifications, low battery, switching apps.
- Network changes: Wi-Fi to 4G, offline, airplane mode.
- Permissions: camera, location, notifications.
- Gestures: swipe, pinch, long press; orientation changes.
- Installation, update, uninstall; app store rules.
- Battery, memory and data usage.

### 7. Appium

![Appium architecture](../images/d30-appium.svg)

> 💡 **In plain words:** Appium is the Selenium of phones: a remote control that taps, swipes and types in mobile apps.

**Appium** is the standard open-source tool for automating native, hybrid and mobile web apps, using the same WebDriver protocol as Selenium.

```
Test (Python) → Appium client → Appium server → driver (UiAutomator2 for Android, XCUITest for iOS) → device or emulator
```

Example (Android, Appium 2 with the Python client):

```python
from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy

options = UiAutomator2Options()
options.platform_name = "Android"
options.device_name = "emulator-5554"
options.app = "/path/to/app.apk"

driver = webdriver.Remote("http://127.0.0.1:4723", options=options)
driver.find_element(AppiumBy.ACCESSIBILITY_ID, "username").send_keys("standard_user")
driver.quit()
```

Inspect mobile elements with **Appium Inspector**. Prefer accessibility ids as locators (the mobile equivalent of data-test attributes).

### 8. Device clouds

Buying every phone is impossible. **Device clouds** provide real devices and emulators remotely: BrowserStack, Sauce Labs, LambdaTest, AWS Device Farm, Firebase Test Lab. You point your Appium or Selenium test at their URL with your credentials and the device you want. They also give videos, logs and network simulation.

## 9. Hands-on lab (90 min)

### Part A: A small load test with Locust (50 min)

Target: Restful Booker (a public demo API). **Keep the load tiny (5 users at most, 1 minute)**: it is a shared free service. For bigger tests, use your own application in your own environment.

```python
# locustfile.py
from locust import HttpUser, between, task


class BookingUser(HttpUser):
    host = "https://restful-booker.herokuapp.com"
    wait_time = between(1, 3)          # think time between tasks, in seconds

    @task(3)                           # weight: runs 3 times as often as the task below
    def list_bookings(self):
        self.client.get("/booking", name="GET /booking")

    @task(1)
    def get_one_booking(self):
        with self.client.get("/booking/1", name="GET /booking/{id}", catch_response=True) as r:
            if r.status_code == 404:
                r.success()            # booking ids change on this demo; 404 is acceptable here
            elif r.elapsed.total_seconds() > 2:
                r.failure("Too slow: over 2 seconds")
```

Run headless for one minute:

```bash
locust -f locustfile.py --headless -u 5 -r 1 -t 1m --csv results
```

- `-u 5`: 5 users; `-r 1`: start 1 user per second; `-t 1m`: run for 1 minute.
- Results: `results_stats.csv` (per request: count, failures, median, P90, P95, P99, RPS).

Or run `locust -f locustfile.py` and open http://localhost:8089 to watch live charts.

### Part B: AI interprets the results (20 min)

```
Here are the results of a 1-minute load test with 5 users (Locust CSV).
1. Summarise performance per endpoint: median, P95, P99, error rate, throughput.
2. Say whether it meets this target: P95 under 1000 ms, errors under 1%.
3. Point out anything suspicious (large gap between median and P99, errors).
4. List what extra data you would need to find a bottleneck (server metrics etc.).
Do not guess causes that the data cannot support.
<results> ...paste results_stats.csv... </results>
```

Check every number the AI quotes against the CSV. AI often misreads columns in tables.

### Part C: Mobile walkthrough (20 min)

As a class: the instructor demonstrates Appium Inspector on an emulator (or a device cloud free trial) with a sample app. Then each learner writes 15 mobile-specific test scenarios for the Sauce Labs sample mobile app (or any shopping app): interruptions, network, permissions, orientation, gestures.

## 10. Assignment (due before Day 29)

1. Add a POST /booking task to the Locust file with realistic data and run it again (still 5 users max). Compare P95 of GET and POST.
2. Write a performance test plan (one page) for a flash sale on an e-commerce site: test types, load profile, targets, metrics, environment, risks.
3. List 20 mobile test scenarios for a food delivery app, grouped by: functional, interruptions, network, device, permissions.

## 11. Quiz

<details><summary>1. What is the difference between load and stress testing?</summary>

Load testing checks behaviour at expected traffic against targets; stress testing pushes beyond it to find the breaking point and recovery behaviour.

</details>

<details><summary>2. Why use P95 instead of the average response time?</summary>

The average hides slow outliers. P95 shows the time that 95% of requests beat, revealing how slow it is for the unluckiest users.

</details>

<details><summary>3. What is think time?</summary>

A pause between user actions in a load test that imitates real users, so the load is realistic.

</details>

<details><summary>4. What is a soak test for?</summary>

Finding problems that appear over time under steady load, such as memory leaks or connection exhaustion.

</details>

<details><summary>5. What is the difference between native and hybrid apps?</summary>

Native apps are built for one platform with its own technology; hybrid apps show web content inside a native container.

</details>

<details><summary>6. Why use a device cloud?</summary>

To test on many real devices and OS versions without buying them, with logs, videos and network simulation.

</details>

## 12. Interview questions with model answers

<details><summary>1. How would you plan a performance test?</summary>

Agree targets (for example P95 and error rate at given load), identify critical journeys, build a realistic load model with think time and data, use a production-like environment, ramp up in steps, monitor server resources as well as response times, analyse bottlenecks, retest after fixes and report against targets.

</details>

<details><summary>2. Which performance tools have you used?</summary>

Locust (Python, code-based) and JMeter (thread groups, samplers, listeners, non-GUI runs for real tests). I know k6 and Gatling exist for CI-friendly scripting.

</details>

<details><summary>3. What is Appium, and how does it work?</summary>

An open-source tool to automate native, hybrid and mobile web apps using the WebDriver protocol. The test talks to the Appium server, which uses a platform driver (UiAutomator2 for Android, XCUITest for iOS) to control the device or emulator.

</details>

<details><summary>4. What is special about mobile testing?</summary>

Device and OS fragmentation, interruptions, network changes, permissions, gestures, orientation, battery and memory, installation and updates, and app store requirements.

</details>

## 13. Recap

1. Performance tests: load, stress, spike, soak, scalability, volume.
2. Judge with percentiles, throughput and error rate, not averages.
3. Locust and JMeter are the common tools; only test what you are allowed to.
4. AI can summarise results; check every number it quotes.
5. Mobile testing adds devices, interruptions, network and permissions; Appium and device clouds handle the automation.
