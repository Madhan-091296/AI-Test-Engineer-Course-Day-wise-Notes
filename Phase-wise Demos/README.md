# Phase-wise Real-Time Demos

One demo project per phase. Each demo is a **real, working example** that covers every concept taught in that phase, on the same applications used throughout the course. The instructor runs it live; students follow along, then copy the project and extend it as their own.

| Phase | Demo | Type | Covers days |
| --- | --- | --- | --- |
| 1 | [Testing basics and AI foundations](Phase-1-Testing-Basics-Demo/README.md) | Worked artifacts (no code) | 1-7 |
| 2 | [AI for manual testing](Phase-2-Manual-Testing-with-AI-Demo/README.md) | Complete manual test pack + prompts | 8-14 |
| 3 | [Python, Selenium and Pytest](Phase-3-Selenium-Pytest-Framework/README.md) | Runnable Selenium framework | 15-20 |
| 4 | [AI-assisted automation with Playwright](Phase-4-Playwright-Framework/README.md) | Runnable Playwright framework | 21-25 |
| 5 | [API, performance, visual, accessibility](Phase-5-API-Performance-Visual/README.md) | Runnable API, Locust, visual, a11y and SQL tests | 26-29 |
| 6 | [Building AI agents](Phase-6-AI-Agents/README.md) | Test generator app, agents, MCP server + MCP Inspector, pipeline, LangChain/LangGraph, Amazon Bedrock + Bedrock Agents | 30-36 |
| 7 | [Testing AI systems](Phase-7-AI-Evals/README.md) | RAG bot, golden dataset, judge, eval gate, red team | 37-41 |
| 8 | [CI/CD and capstone starter](Phase-8-CICD-and-Capstone/README.md) | GitHub Actions, Docker, Jenkins, capstone template | 42-45 |

## How each demo is organised

Every demo folder has a `README.md` that works as a **demo script**:

1. **What you will build** and which concepts it covers (a concept → file map).
2. **Setup** commands.
3. **Live demo steps:** what to run, what to show, what to point out, the expected output.
4. **Break it on purpose:** failures to show live, so students see real debugging.
5. **Student exercises:** how to extend the project into their own.

## Applications under test

| App | URL | Used in |
| --- | --- | --- |
| Sauce Demo (e-commerce) | https://www.saucedemo.com | Phases 1-4, 8 |
| The Internet (test playground) | https://the-internet.herokuapp.com | Phase 3 |
| Restful Booker (API) | https://restful-booker.herokuapp.com | Phase 5 |
| ShopEasy (fictional store policies, built in the demos) | local | Phases 6-7 |

Sauce Demo login: `standard_user` / `secret_sauce`. These are public demo sites: keep load tiny and never run performance tests against them beyond the small settings in Phase 5.

## One-time setup for Phases 3 to 8

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate      macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt          # inside each phase folder
```

Phases 6 and 7 call the Claude API: run `ant auth login` (a Claude Console account) or set the `ANTHROPIC_API_KEY` environment variable first. Keys never go into code.

> Demo sites and libraries change. Run each demo once before class.
