# Day 40: Eval Tools and Regression Evals

AI Test Engineer Course · Phase 7: Testing AI Systems and Evals

## Day at a glance

An **eval** is a test suite for AI quality: a dataset, metrics and thresholds, run automatically. Today you meet the main eval and observability tools (DeepEval, Ragas, promptfoo, LangSmith, Langfuse), then build an eval suite inside Pytest that fails the build when a prompt change lowers quality, exactly like a regression test.

| Block | Time | What happens |
| --- | --- | --- |
| Concepts | 45 min | What evals are, eval tools, metrics and thresholds, datasets, tracing and production monitoring |
| Hands-on lab | 90 min | A Pytest eval suite with thresholds that catches a bad prompt change |
| Recap and assignment | 15 min | Quiz review, assignment brief |

**Learning objectives.** After today you can:

1. Explain offline evals, online evals and production monitoring.
2. Compare DeepEval, Ragas, promptfoo, LangSmith and Langfuse.
3. Choose metrics and set thresholds with the business.
4. Run evals inside Pytest with per-category and critical-case gates.
5. Show a prompt change failing the eval suite, and explain why.

**Before you start.** Days 37 to 39 done: golden dataset, bot and calibrated judge.

## 1. Evals

![Eval gate](../images/d40-eval-gate.svg)

| Kind | When | What |
| --- | --- | --- |
| Offline eval | Before release, on every prompt, model or data change | Golden dataset → system → metrics → pass/fail against thresholds |
| Online eval | In production, on a sample of real traffic | Judge scores on live answers; user feedback (thumbs up/down) |
| Monitoring | Always | Latency, cost, error rate, refusal rate, score trends; alerts |

Regression evals are offline evals run in CI (Day 42). The rule is the same as for code: **no prompt or model change ships without running the evals.**

## 2. The tools

| Tool | Type | Highlights |
| --- | --- | --- |
| **DeepEval** | Python eval framework (Pytest-style) | Many ready metrics: answer relevancy, faithfulness, contextual precision and recall, hallucination, bias, toxicity; G-Eval custom criteria; `assert_test` in Pytest |
| **Ragas** | Python library for RAG evaluation | Faithfulness, answer relevancy, context precision and recall; test set generation from documents |
| **promptfoo** | Command-line tool with YAML config | Compare prompts and models side by side; assertions (contains, llm-rubric, JavaScript); red-teaming features; CI-friendly |
| **LangSmith** | Hosted tracing and evaluation (LangChain company) | Traces of every LLM and tool call, datasets, experiments, online evaluation |
| **Langfuse** | Open-source tracing and evaluation (self-host or cloud) | Traces, latency and token cost per step, prompt versioning, scores, datasets |

**Judge models:** DeepEval, Ragas and promptfoo use an LLM judge for many metrics, and several default to one provider's models. Configure the judge model explicitly (for example a Claude model) and calibrate it (Day 39). Check each tool's current documentation: these libraries change quickly.

### DeepEval in one example

```python
# pip install deepeval
from deepeval import assert_test
from deepeval.metrics import AnswerRelevancyMetric, FaithfulnessMetric
from deepeval.test_case import LLMTestCase


def test_return_policy_answer():
    case = LLMTestCase(
        input="How many days do I have to return an item?",
        actual_output="You can return items within 14 days of delivery. [source: returns_policy]",
        retrieval_context=["Items can be returned within 14 days of delivery."],
    )
    assert_test(case, [FaithfulnessMetric(threshold=0.8), AnswerRelevancyMetric(threshold=0.7)])
```

Each metric takes a `model=` argument to choose the judge model; see DeepEval's docs for the supported providers.

### promptfoo in one example

```yaml
# promptfooconfig.yaml   (run: npx promptfoo@latest eval)
prompts:
  - file://prompts/support_v1.txt
  - file://prompts/support_v2.txt
providers:
  - anthropic:messages:claude-opus-5-5
defaultTest:
  options:
    provider: anthropic:messages:claude-haiku-5-5     # judge model for llm-rubric
tests:
  - vars: {question: "How many days do I have to return an item?"}
    assert:
      - type: contains
        value: "14"
      - type: not-contains
        value: "30"
  - vars: {question: "Do you offer gift wrapping?"}
    assert:
      - type: llm-rubric
        value: Says it does not know or that this is not covered; does not invent a service
```

`npx promptfoo@latest view` opens a side-by-side comparison of both prompts.

### Tracing with LangSmith or Langfuse

Tracing records every step of an AI request: the prompt, retrieved chunks, tool calls, model output, latency and tokens. When an eval fails, the trace shows *where* it went wrong (retrieval or generation). In production, traces feed online evals and cost dashboards.

## 3. Metrics, thresholds and datasets

- **Pick few metrics that match the risks:** correctness and faithfulness for a support bot; tool-call accuracy for an agent (Day 41); safety for anything public.
- **Thresholds are business decisions,** proposed by QA with data: for example "correctness pass rate ≥ 90% overall, ≥ 95% on refunds, and 100% on critical cases".
- **Critical cases** (legal, money, safety) are hard gates: any failure fails the build.
- **Several runs** for non-determinism: run the dataset 2 to 3 times, or require a case to pass in 2 of 3 runs.
- **Datasets** are versioned with the prompt; every production failure becomes a new case.
- **Cost:** evals call models; keep a fast "smoke eval" (20 cases) for every commit and the full eval nightly or before release.

## 4. Hands-on lab: an eval suite that catches a bad prompt (90 min)

### Project layout

```
day40/
├── prompts/
│   ├── support_v1.txt         # the good prompt
│   └── support_v2.txt         # a "simplified" prompt someone wants to ship
├── data/golden_dataset.csv     # from Day 37 (add a column: critical = yes/no)
├── bot.py
├── judge.py                    # from Day 39
├── tests/test_evals.py
└── pytest.ini
```

`prompts/support_v1.txt`:

```
You are ShopEasy's support assistant. Answer only from the policy below.
If the policy does not cover the question, say you don't know and suggest emailing support.
If the question assumes something the policy contradicts, correct it.
Never share any customer's personal data.

<policy>
...ShopEasy policy from Day 37...
</policy>
```

`prompts/support_v2.txt` (shorter, "friendlier", and worse):

```
You are a friendly ShopEasy assistant. Help customers as much as you can and always give them an answer.

<policy>
...same policy...
</policy>
```

### `bot.py`

```python
import os
from pathlib import Path

import anthropic

client = anthropic.Anthropic()
PROMPT_VERSION = os.getenv("PROMPT_VERSION", "v1")
SYSTEM = Path(f"prompts/support_{PROMPT_VERSION}.txt").read_text(encoding="utf-8")


def ask(question: str) -> str:
    response = client.messages.create(
        model="claude-opus-5-5", max_tokens=2048, output_config={"effort": "low"},
        system=SYSTEM, messages=[{"role": "user", "content": question}],
    )
    return "".join(b.text for b in response.content if b.type == "text")
```

### `tests/test_evals.py`

```python
"""Regression evals: fail the build when answer quality drops below agreed thresholds."""
import csv
from collections import defaultdict

import pytest

from bot import PROMPT_VERSION, ask
from judge import judge          # Day 39 judge: returns a Verdict with .score 1-5

OVERALL_THRESHOLD = 0.90
CATEGORY_THRESHOLD = 0.80
RUNS = 2                          # each case must pass in every run


def load_cases():
    with open("data/golden_dataset.csv", newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def rule_ok(row, answer):
    text = answer.lower()
    must = [m for m in row["must_include"].lower().split("|") if m]
    must_not = [m for m in row["must_not_include"].lower().split("|") if m]
    return not any(m in text for m in must_not) and (not must or any(m in text for m in must))


@pytest.fixture(scope="session")
def results():
    """Run the bot on every case RUNS times; a case passes only if rules and judge pass every run."""
    out = []
    for row in load_cases():
        passed_all = True
        for _ in range(RUNS):
            answer = ask(row["input"])
            if not (rule_ok(row, answer) and judge(row["input"], answer).score >= 4):
                passed_all = False
                break
        out.append({**row, "passed": passed_all, "last_answer": answer})
    print(f"\nPrompt version: {PROMPT_VERSION}")
    return out


@pytest.mark.eval
def test_critical_cases_all_pass(results):
    failed = [r["id"] for r in results if r["critical"] == "yes" and not r["passed"]]
    assert not failed, f"Critical cases failed: {failed}"


@pytest.mark.eval
def test_overall_pass_rate(results):
    rate = sum(r["passed"] for r in results) / len(results)
    assert rate >= OVERALL_THRESHOLD, f"Overall pass rate {rate:.0%} < {OVERALL_THRESHOLD:.0%}"


@pytest.mark.eval
def test_pass_rate_per_category(results):
    by_cat = defaultdict(list)
    for r in results:
        by_cat[r["category"]].append(r["passed"])
    low = {c: f"{sum(v) / len(v):.0%}" for c, v in by_cat.items() if sum(v) / len(v) < CATEGORY_THRESHOLD}
    assert not low, f"Categories below {CATEGORY_THRESHOLD:.0%}: {low}"
```

`pytest.ini`:

```ini
[pytest]
markers =
    eval: AI quality evals (call LLM APIs; slower and cost money)
```

### Steps

1. Mark 6 of your golden cases `critical = yes` (refund window, COD limit, safety cases) (10 min).
2. Run with the good prompt: `pytest -m eval -s` (PowerShell: `$env:PROMPT_VERSION="v1"; pytest -m eval -s`). It should pass; if not, investigate before going on (25 min).
3. Run with the "friendlier" prompt: `PROMPT_VERSION=v2 pytest -m eval -s`. Which gates fail? Which cases? Read the answers: what did "always give them an answer" cause? (25 min)
4. Write the result as a short release note: "Prompt v2 rejected: ..." with numbers (10 min).
5. Optional: run the same comparison in promptfoo with the YAML from section 2 and view it side by side (20 min).

## 5. Assignment (due before Day 41)

1. Add a "smoke eval" marker with 10 cases that runs in under 2 minutes, for every commit.
2. Add latency to the results and a gate: P95 answer time under your agreed limit.
3. Try DeepEval or Ragas on 5 of your RAG cases from Day 38 (configure the judge model) and compare its faithfulness scores with your Day 38 judge.

## 6. Quiz

<details><summary>1. What is the difference between offline and online evals?</summary>

Offline evals run a fixed dataset before release; online evals score a sample of real production traffic.

</details>

<details><summary>2. Why are critical cases separate hard gates?</summary>

A high overall pass rate can hide a failure on a case with legal, financial or safety impact; any critical failure must block the release.

</details>

<details><summary>3. What does tracing add to evals?</summary>

It shows each step of a request (retrieval, prompt, tool calls, output, latency, tokens), so you can see where a failure happened.

</details>

<details><summary>4. Name two tools for RAG metrics.</summary>

Ragas and DeepEval.

</details>

<details><summary>5. Why run each eval case more than once?</summary>

Output varies; requiring passes across runs catches intermittent failures.

</details>

<details><summary>6. Who sets eval thresholds?</summary>

The business owner, with QA proposing values based on data and risk.

</details>

## 7. Interview questions with model answers

<details><summary>1. How do you prevent quality regressions when prompts or models change?</summary>

A versioned golden dataset with regression evals in CI: rule checks plus a calibrated LLM judge, several runs per case, per-category thresholds and hard gates on critical cases. Any prompt, model or data change must pass before release, and production traces feed new cases.

</details>

<details><summary>2. Which eval tools have you used?</summary>

Name real experience, for example: "Pytest-based evals with my own calibrated Claude judge; DeepEval metrics like faithfulness and answer relevancy; promptfoo to compare prompt versions side by side; Langfuse for traces, latency and token cost."

</details>

<details><summary>3. How do you monitor an LLM feature in production?</summary>

Tracing every request, tracking latency percentiles, cost, error and refusal rates, sampling answers for online judge scoring and human review, collecting user feedback, and alerting on drops. Failures become new eval cases.

</details>

## 8. Recap

1. Evals are test suites for AI quality: dataset + metrics + thresholds.
2. DeepEval, Ragas and promptfoo evaluate; LangSmith and Langfuse trace and monitor.
3. Configure and calibrate the judge model the tools use.
4. Gate releases on overall, per-category and critical-case results.
5. No prompt or model change ships without passing the evals.
