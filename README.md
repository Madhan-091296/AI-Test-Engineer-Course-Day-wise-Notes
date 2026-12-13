# AI Test Engineer Course

A 45-day, hands-on course that takes testers from software testing basics to building and testing AI systems: manual testing with AI, Python automation with Selenium and Playwright, API and performance testing, AI agents and MCP, LangChain and LangGraph, Amazon Bedrock, and evaluating LLM applications for hallucinations, quality and safety.

Everything is real and runnable: day-wise notes with diagrams, a working demo project for every phase, and an end-to-end capstone-style AI project.

## What's in this repository

| Folder | What it is | Start here |
| --- | --- | --- |
| [Day-wise Notes](Day-wise%20Notes/) | The syllabus and 45 days of notes, written so a complete beginner can follow: a real-job story each day, everyday comparisons for hard ideas, a [glossary](Day-wise%20Notes/Glossary.md), colourful diagrams, step-by-step labs with code, assignments, quizzes with answers and interview questions | [Syllabus](Day-wise%20Notes/README.md) |
| [Phase-wise Demos](Phase-wise%20Demos/) | One runnable demo project per phase, with a live demo script, "break it on purpose" exercises and student tasks | [Demos overview](Phase-wise%20Demos/README.md) |
| [AI-QA-Copilot-Project](AI-QA-Copilot-Project/) | A complete AI application for QA teams (RAG, test generation, agents, MCP, evals, web UI, CI), with a 13-module learning path | [Project README](AI-QA-Copilot-Project/README.md) |
| [Interview-Prep](Interview-Prep/) | Product-company interview track: 41 coding problems with tests, 12 system-scale test-design rounds, CS fundamentals with SQL practice, behavioural answers, an 8-week plan | [Interview prep](Interview-Prep/README.md) |

## Course at a glance

| Phase | Days | Focus | Demo |
| --- | --- | --- | --- |
| 1 | 1-7 | Testing basics and AI foundations | [Worked artifacts](Phase-wise%20Demos/Phase-1-Testing-Basics-Demo/README.md) |
| 2 | 8-14 | AI for manual testing | [Manual test pack with AI](Phase-wise%20Demos/Phase-2-Manual-Testing-with-AI-Demo/README.md) |
| 3 | 15-20 | Python, Selenium and Pytest | [Selenium framework](Phase-wise%20Demos/Phase-3-Selenium-Pytest-Framework/README.md) |
| 4 | 21-25 | AI-assisted automation with Playwright | [Playwright framework](Phase-wise%20Demos/Phase-4-Playwright-Framework/README.md) |
| 5 | 26-29 | API, performance, mobile, visual, accessibility, security | [API and non-functional tests](Phase-wise%20Demos/Phase-5-API-Performance-Visual/README.md) |
| 6 | 30-36 | AI agents, MCP, LangChain, LangGraph, Amazon Bedrock | [AI agents](Phase-wise%20Demos/Phase-6-AI-Agents/README.md) |
| 7 | 37-41 | Testing AI: hallucinations, LLM judges, evals, red teaming | [AI evals](Phase-wise%20Demos/Phase-7-AI-Evals/README.md) |
| 8 | 42-45 | CI/CD, capstone and career | [CI/CD and capstone](Phase-wise%20Demos/Phase-8-CICD-and-Capstone/README.md) |

Each day takes 2 to 3 hours: concepts, a hands-on lab, then recap and assignment. The full day-by-day plan, with what you learn and the lab for every day, is in the [syllabus](Day-wise%20Notes/README.md).

## The capstone-style project

![AI QA Copilot architecture](AI-QA-Copilot-Project/docs/architecture.svg)

The [AI QA Copilot](AI-QA-Copilot-Project/README.md) helps a QA team test the Sauce Demo store. It answers questions from product documents with citations, analyses requirements, explores any web application to record its real elements, generates test cases and Playwright code that is checked and run for real, runs plain-English tests with a browser agent, drafts bug reports and finds duplicates, and is exposed over MCP and a web UI. Quality is protected by unit tests with a fake model, offline tests of the real components, and an eval gate with LLM judges and red-team cases. It runs on the Claude API or Amazon Bedrock with one setting.

## Tools covered

| Area | Tools |
| --- | --- |
| AI assistants and models | Claude, ChatGPT, Gemini, GitHub Copilot, Claude API, Amazon Bedrock |
| Test management | Jira, TestRail, Zephyr, Xray |
| Automation | Python, Selenium, Playwright, Pytest, Postman and Newman, Requests, Locust, JMeter, Appium, axe-core |
| AI engineering | Streamlit, MCP and MCP Inspector, Playwright MCP, Playwright Test Agents, LangChain, LangGraph, Bedrock Agents, Chroma |
| AI evaluation | DeepEval, Ragas, promptfoo, LangSmith, Langfuse, LLM judges, end-to-end API and UI evals |
| Delivery | Git, GitHub Actions, Jenkins, Docker |

## How to use this repository

**Learners**

1. Read the [syllabus](Day-wise%20Notes/README.md) and follow the notes day by day. Open notes in VS Code's Markdown preview (Ctrl+Shift+V) or on GitHub to see the diagrams and collapsible answers.
2. Do each day's lab, then run the matching [phase demo](Phase-wise%20Demos/README.md) and its student exercises.
3. Work through the [AI QA Copilot learning path](AI-QA-Copilot-Project/docs/learning-path.md) as your capstone reference, and build your own capstone (Day 43).

**Instructors**

Each phase demo's README is a live demo script (what to run, show and say, plus failures to break on purpose). Run each lab once before teaching it: demo sites, tool versions and model names change.

## Getting started

Requirements: Python 3.10 or later, Google Chrome, Git, and Node.js 18+ (for Newman and the MCP Inspector).

```bash
git clone <this repository>
cd "<repository>/Phase-wise Demos/Phase-3-Selenium-Pytest-Framework"   # or any phase demo
python -m venv .venv
# Windows: .venv\Scripts\activate      macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
pytest -m smoke
```

Each demo and the copilot project has its own `requirements.txt` and setup steps in its README.

**AI labs (Day 30 onwards)** need Claude API access: run `ant auth login` or set the `ANTHROPIC_API_KEY` environment variable. **Day 36** optionally uses an AWS account with Amazon Bedrock model access; use a sandbox account and always run the cleanup script. Never commit keys: `.env` files are ignored by this repository's `.gitignore`.

## Applications under test

| App | URL | Used for |
| --- | --- | --- |
| Sauce Demo | https://www.saucedemo.com | Manual testing, Selenium, Playwright, agents, capstone |
| The Internet | https://the-internet.herokuapp.com | Waits, frames, alerts, windows |
| Restful Booker | https://restful-booker.herokuapp.com | API testing and a small load test |
| ShopEasy | built into the demos | Fictional store for RAG, hallucination and eval labs |

These are public demo sites: keep load tests tiny and test only what you are allowed to test.

## Verification status

- The Selenium, Playwright, API, visual and accessibility suites pass against the live demo sites.
- Every offline suite passes: the AI agents and tool development, MCP, LangChain/LangGraph, Bedrock request validation, AI evals (including the end-to-end API and UI evaluation of the chat app), the copilot project and the interview-prep code.
- Features that call the Claude API or AWS live are covered by tests with stand-ins for the model and AWS, and need one run with your own access before teaching.

### Before teaching: live checks still to run

These need your own Claude access (`ant auth login` or `ANTHROPIC_API_KEY`). Tick them off once they have run.

- [ ] Tool development agent, from `Phase-wise Demos/Phase-6-AI-Agents`:
  `python -m tool_dev.demo_agent`
- [ ] Tool-selection eval, from the same folder (target: 90% or more):
  `python -m tool_dev.eval_tool_selection`
- [ ] End-to-end eval against the real bot with the judge, from `Phase-wise Demos/Phase-7-AI-Evals`:
  `CHAT_BACKEND=rag E2E_JUDGE=1 pytest e2e_eval -o addopts=`
  (PowerShell: `$env:CHAT_BACKEND="rag"; $env:E2E_JUDGE="1"; pytest e2e_eval -o addopts=`)

## Repository structure

```
.
├── Day-wise Notes/                 syllabus (README) + 45 day files in 8 phase folders + images/
├── Phase-wise Demos/               8 phase demo projects, each with README, code, tests and requirements
├── AI-QA-Copilot-Project/          AI application: copilot/, app/, evals/, tests/, knowledge/, docs/, CI workflow
└── Interview-Prep/                 coding/, test-design/, cs-fundamentals/, behavioural/
```
