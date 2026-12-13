# Day 43: Capstone Build

AI Test Engineer Course · Phase 8: CI/CD, Capstone and Career

📖 New word? Look it up in the [Glossary](../Glossary.md).

## Day at a glance

Today is a full day of guided work on your capstone project, which is worth 30% of the course grade together with Day 44. You choose one of three projects, each of which brings together the whole course. The goal is a working, presentable project in a public GitHub repository: your strongest interview asset.

| Block | Time | What happens |
| --- | --- | --- |
| Kick-off | 15 min | Choose a project, confirm scope with the instructor |
| Build sprint 1 | 60 min | Core functionality |
| Check-in | 15 min | Show progress; unblock |
| Build sprint 2 | 60 min | Tests, evals, CI, metrics |
| Wrap-up | 15 min | Plan what remains for Day 44 |

**Learning objectives.** By the end of Day 44 you can:

1. Deliver a complete testing project end to end, independently.
2. Combine automation, AI assistance and AI testing in one design.
3. Measure and present results with real numbers.
4. Explain your design decisions and trade-offs.

## At work: where today's skill is used

> 🏢 **At work.** In your first months in a new job you will be asked to build something real on your own, with a deadline and a demo at the end. The capstone is your rehearsal: a real project, built with what you learnt, that you can show in interviews.

## 1. Choose one project

![Capstone options](../images/d43-capstone.svg)

> 💡 **In plain words:** pick the project you can explain proudly in an interview, not the biggest one. A small project that works and is well tested beats a large one that half works.

### Option A: AI-assisted hybrid framework for a web app

A production-style framework for Sauce Demo (or another approved demo app), built with AI help and reviewed carefully.

**Must have:**

- Playwright or Selenium, Pytest, Page Object Model (Days 20, 23 to 25).
- At least 30 UI tests: login (data-driven), sorting, cart, checkout (positive and negative), logout, plus visual and accessibility checks (Day 29).
- At least 10 API tests on Restful Booker with schema validation (Day 27).
- Test cases generated with AI from requirements (Day 30 app or prompts), reviewed, and traced to automated tests.
- Reports with screenshots or traces; logging; parallel runs.
- GitHub Actions CI with artifacts and a nightly schedule (Day 42).
- An AI usage log: what AI generated, what you kept, fixed or deleted, and time saved.

**Metrics to present:** number of tests, run time (serial vs parallel), pass rate over 5 runs (flakiness), requirement coverage, time saved with AI.

### Option B: Plain-English Playwright agent with self-healing

A runner that executes English test cases with a browser agent (Days 31 to 33).

**Must have:**

- At least 15 English test cases in a file, including at least 3 that must fail.
- Agent with tools, step limits, allowed-site guardrails and a verdict tool; no verdict = error (Day 33).
- Grounded checks (`check_text` or similar) for expected results.
- Self-healing locator helper with verification and a healing log.
- A report (HTML or Markdown) per run: status, reason, steps, time, tokens, screenshot.
- Reliability study: every test run 3 times; false passes and false fails counted.
- Comparison with the same checks as scripted Playwright tests (time, cost, stability).
- CI workflow (manual trigger is enough because it costs money).

**Metrics to present:** verdict accuracy, false pass rate, consistency across runs, average steps, P50/P95 time, tokens and cost per test, number of heals and how many were correct.

### Option C: AI test generator plus an eval suite with an LLM judge

A tool that generates test cases from requirements, and an eval suite that measures how good those test cases are (Days 30, 37 to 40).

**Must have:**

- Generator: Streamlit app or command-line tool; structured output; Excel/CSV export (Day 30).
- Golden dataset: at least 8 requirements, each with an expert-written reference list of key test conditions (for example "boundary 17/18/60/61", "locked account after 3 failures").
- Metrics: coverage of reference conditions, invented-rule rate (test cases that use rules not in the requirement), duplicate rate, format validity.
- An LLM judge for coverage and invented rules, calibrated against your own labels (agreement and kappa, Day 39).
- A Pytest eval suite with thresholds and critical cases, run on two prompt versions; one version must fail the gate (Day 40).
- Red-team cases: requirements containing injected instructions (Day 41).
- CI workflow with the eval gate.

**Metrics to present:** coverage and invented-rule rate per prompt version, judge-human agreement, eval pass or fail per version, cost per requirement.

## 2. Required for every project

- Public GitHub repository with a clear `README.md`: problem, design (a simple diagram), how to install and run, results, limitations.
- No secrets in the repository; keys from environment variables or CI secrets.
- A `docs/results.md` with your measured numbers.
- A 2-minute demo video or GIF (optional, but strongly recommended for your portfolio).

## 3. Milestones for today

| By | Milestone |
| --- | --- |
| +15 min | Project chosen; repository created; scope written in README |
| +75 min | Core working: tests run / agent runs English tests / generator produces cases |
| +90 min | Check-in: demo the core to the instructor |
| +150 min | Measurements running; CI workflow added |
| +165 min | List of remaining work for Day 44 |

## 4. Working tips

- **Make it work, then make it good.** A small project that runs beats a big one that does not.
- **Commit often** with clear messages; your Git history shows how you work.
- **Use AI, and log it.** Note prompts, what you kept and what you fixed: interviewers ask about this.
- **Measure early.** Start collecting numbers today, not 10 minutes before the presentation.
- **Write down decisions and trade-offs** as you make them ("chose Playwright for auto-waiting and tracing").

## 5. Capstone marking (30% of the course grade)

| Area | Points (of 30) |
| --- | --- |
| Working solution covering the "must have" list | 10 |
| Quality: structure, readable code, no secrets, independent tests | 5 |
| Measurement: real numbers, honest analysis, limitations | 6 |
| CI and documentation | 4 |
| Presentation and answers to questions (Day 44) | 5 |
