# AI Test Engineer Course: Syllabus and Day-wise Notes (45 Days)

Manual testing and automation testing with AI tools, from basics to pro, plus testing AI systems themselves.

| | |
| --- | --- |
| **Duration** | 45 days, 2 to 3 hours per day (about 45 to 60 minutes of concepts, 90 to 120 minutes of hands-on lab, 15 minutes of recap and assignment) |
| **Audience** | Beginners and working testers. No coding is needed for Phases 1 and 2; Python is taught from Day 15 |
| **Outcome** | Every learner builds an AI-assisted test framework, AI agents, an eval suite and a capstone project, and can use AI at every stage of the testing life cycle and test AI applications |
| **Applications used** | Sauce Demo (web), The Internet (practice), Restful Booker (API), ShopEasy (fictional store for AI testing) |
| **Companion material** | [Phase-wise demos](../Phase-wise%20Demos/README.md) (runnable code per phase) and the [AI QA Copilot project](../AI-QA-Copilot-Project/README.md) (end-to-end capstone-style project) |

## Tools used across the course

| Area | Tools |
| --- | --- |
| AI assistants and models | Claude, ChatGPT, Gemini, GitHub Copilot; Claude API; Amazon Bedrock |
| Manual testing and management | Jira, TestRail, Zephyr, Xray |
| Automation | Python, Selenium WebDriver, Playwright, Pytest, Postman and Newman, Python Requests, Locust, JMeter (overview), Appium (overview), axe-core |
| AI engineering | Streamlit, MCP and the MCP Inspector, Playwright MCP, Playwright Test Agents, LangChain, LangGraph, Bedrock Agents, Chroma |
| AI evaluation | DeepEval, Ragas, promptfoo, LangSmith, Langfuse, custom LLM judges |
| Delivery | Git and GitHub, GitHub Actions, Jenkins, Docker, Kubernetes and cloud (overview) |

## Course map

| Phase | Days | Focus | Number of days |
| --- | --- | --- | --- |
| 1 | 1-7 | Testing Basics and AI Foundations | 7 |
| 2 | 8-14 | AI for Manual Testing | 7 |
| 3 | 15-20 | Python, Selenium and Pytest Essentials | 6 |
| 4 | 21-25 | AI-Assisted Automation | 5 |
| 5 | 26-29 | API, Performance, Mobile and Visual Testing | 4 |
| 6 | 30-36 | Building AI Agents | 7 |
| 7 | 37-41 | Testing AI Systems and Evals | 5 |
| 8 | 42-45 | CI/CD, Capstone and Career | 4 |

Total: 45 days. Bug reporting and test documentation share one day (Day 13), and so do web fundamentals and Selenium basics (Day 17), which leaves room for LangChain and LangGraph (Day 35) and Amazon Bedrock and Bedrock Agents (Day 36). Day 32 includes a detailed MCP Inspector section.

> Tool versions and model names change. Run each lab yourself once before teaching it.

## How each day is organised

Every day's notes follow the same structure:

1. **Day at a glance:** timing, learning objectives, what you need before you start.
2. **At work:** a short real-job story showing where that day's skill is used, set in a different industry each day (food delivery, banking, travel, hospitals, e-commerce...).
3. **Concepts:** the theory, with tester-friendly examples. Before each hard idea, an **In plain words** box explains it with an everyday comparison (an API is a restaurant waiter, a fixture is a theatre's stage crew, RAG is an open-book exam).
4. **Hands-on lab:** step-by-step, with working code from Phase 3 onwards.
5. **Assignment:** what to submit before the next day.
6. **Quiz:** 8 to 10 questions with hidden answers.
7. **Interview questions:** with model answers.
8. **Recap:** the five things to remember.

New to the field? Every unfamiliar word is explained simply in the [Glossary](Glossary.md) (135 terms, each linked to the day that teaches it). No technical background is assumed: Day 1 starts from "what is testing?".

Every day has colourful diagrams (75 in total, in the [images](images/) folder) that explain the key ideas at a glance. To change a diagram, edit `images/_generate_diagrams.py` and run `python images/_generate_diagrams.py`.

Answers are inside collapsible `<details>` blocks. Open the files in VS Code's Markdown preview (Ctrl+Shift+V) or on GitHub to see them collapsed.

## Demo applications used across the course

Using the same applications every day means each phase builds on the last.

| App | URL | Used for |
| --- | --- | --- |
| Sauce Demo (e-commerce) | https://www.saucedemo.com | Manual testing, Selenium, Playwright, capstone |
| The Internet (test playground) | https://the-internet.herokuapp.com | Waits, frames, alerts, windows, dropdowns |
| Restful Booker (API) | https://restful-booker.herokuapp.com | API testing and automation |
| JSONPlaceholder (API) | https://jsonplaceholder.typicode.com | First API calls |

Sauce Demo login: user `standard_user`, password `secret_sauce`. Other users (`locked_out_user`, `problem_user`, `performance_glitch_user`) behave badly on purpose, which makes them useful for testing practice.

## Day-wise syllabus

Click a topic to open that day's full notes.

### Phase 1: Testing Basics and AI Foundations (Days 1-7)

| Day | Topic | What you learn | Hands-on lab |
| --- | --- | --- | --- |
| 1 | [Software Testing Fundamentals](Phase-1-Testing-Basics-and-AI-Foundations/Day-01-Software-Testing-Fundamentals.md) | What testing is and why it matters; error, defect, failure; 7 principles; SDLC and STLC; QA roles | Explore Sauce Demo and list 25+ risks by impact |
| 2 | [Testing Types and Levels](Phase-1-Testing-Basics-and-AI-Foundations/Day-02-Testing-Types-and-Levels.md) | Test levels and the pyramid; functional vs non-functional; smoke, sanity, regression, retesting; black/white/grey box | Classify 20 real scenarios by level and type |
| 3 | [Test Design Techniques](Phase-1-Testing-Basics-and-AI-Foundations/Day-03-Test-Design-Techniques.md) | Equivalence partitioning, boundary values, decision tables, state transitions, error guessing | Design tests by hand for a login form and a hotel booking form |
| 4 | [Bug Life Cycle and Agile](Phase-1-Testing-Basics-and-AI-Foundations/Day-04-Bug-Life-Cycle-and-Agile.md) | Bug life cycle; severity vs priority; good bug reports; Scrum roles and events; user stories and Gherkin | Raise 5 real bugs in Jira and peer-review them |
| 5 | [How AI and LLMs Work (Tester View)](Phase-1-Testing-Basics-and-AI-Foundations/Day-05-How-AI-and-LLMs-Work.md) | How LLMs produce text; tokens and context window; why answers vary; hallucination; AI strengths and limits | Ask three AI tools the same testing questions and score the answers |
| 6 | [Prompt Engineering for Testers](Phase-1-Testing-Basics-and-AI-Foundations/Day-06-Prompt-Engineering-for-Testers.md) | Prompt pattern RCTFC; few-shot and step-by-step prompting; templates; iterating on prompts | Build and test a personal library of 10 QA prompts |
| 7 | [Responsible AI Use in QA](Phase-1-Testing-Basics-and-AI-Foundations/Day-07-Responsible-AI-Use-in-QA.md) | Data privacy and masking; verifying AI output; bias; prompt injection basics | Phase 1 test: written test + practical |

### Phase 2: AI for Manual Testing (Days 8-14)

| Day | Topic | What you learn | Hands-on lab |
| --- | --- | --- | --- |
| 8 | [Requirement Analysis with AI](Phase-2-AI-for-Manual-Testing/Day-08-Requirement-Analysis-with-AI.md) | Testable requirements; ambiguity patterns; AI-assisted requirement review without invented rules | Turn a vague requirement into a prioritised question list |
| 9 | [Test Scenario Generation](Phase-2-AI-for-Manual-Testing/Day-09-Test-Scenario-Generation.md) | Scenarios vs test cases; sources of scenarios; AI generation; pruning; coverage matrix | Checkout scenarios: AI list vs human list, then merge |
| 10 | [Test Case Writing with AI](Phase-2-AI-for-Manual-Testing/Day-10-Test-Case-Writing-with-AI.md) | Anatomy of a test case; writing rules; AI output as CSV/Excel; review checklist; traceability | 30 reviewed test cases for a payment module in Excel |
| 11 | [Test Data Generation](Phase-2-AI-for-Manual-Testing/Day-11-Test-Data-Generation.md) | Data categories; synthetic vs masked data; diverse AI-generated data; validating data with formulas | Datasets with edge cases for 3 forms |
| 12 | [Negative, Edge and Exploratory Testing with AI](Phase-2-AI-for-Manual-Testing/Day-12-Negative-Edge-and-Exploratory-Testing.md) | Negative and edge testing; charters and session-based exploratory testing; SFDIPOT; AI attack ideas | One 45-minute AI-assisted exploratory session with notes |
| 13 | [Bug Reporting, Triage and Test Documentation with AI](Phase-2-AI-for-Manual-Testing/Day-13-Bug-Reporting-Triage-and-Test-Documentation.md) | Notes to bug reports with AI; severity suggestions; duplicates; log summaries; triage; test plan, RTM, metrics, summary report | Improve poor bug reports, summarise a stack trace, review an AI test plan, build an RTM and summary |
| 14 | [AI Tools for Manual Testers (Mini Project)](Phase-2-AI-for-Manual-Testing/Day-14-AI-Tools-for-Manual-Testers.md) | AI features in Jira, TestRail, Zephyr, Xray, Testim; judging built-in AI tools | Mini project: complete manual test pack for Sauce Demo with an AI usage log |

### Phase 3: Python, Selenium and Pytest Essentials (Days 15-20)

| Day | Topic | What you learn | Hands-on lab |
| --- | --- | --- | --- |
| 15 | [Python Basics for Testers](Phase-3-Python-Selenium-Pytest/Day-15-Python-Basics-for-Testers.md) | Python setup, variables and types, strings, lists, dictionaries, conditions, loops; AI explaining code | Small testing scripts: boundary values, sort checks, mobile validation, result summary |
| 16 | [Python Functions, OOP and Files](Phase-3-Python-Selenium-Pytest/Day-16-Python-Functions-OOP-and-Files.md) | Functions, classes and inheritance, modules, exceptions; reading CSV, JSON and Excel | A reusable test data reader utility |
| 17 | [Web Fundamentals and Selenium WebDriver Basics](Phase-3-Python-Selenium-Pytest/Day-17-Web-Fundamentals-and-Selenium-WebDriver.md) | HTML, DOM, DevTools, CSS selectors, XPath, locator strategy; Selenium architecture, setup, actions, assertions | Locate Sauce Demo elements and compare with AI; first login, invalid login and add-to-cart scripts |
| 18 | [Waits, Frames, Alerts, Windows and Dropdowns](Phase-3-Python-Selenium-Pytest/Day-18-Waits-Frames-Alerts-Windows-Dropdowns.md) | Implicit, explicit and fluent waits; dropdowns; alerts; frames; windows and tabs; mouse actions | Exercises on the-internet.herokuapp.com and a multi-window flow |
| 19 | [Pytest](Phase-3-Python-Selenium-Pytest/Day-19-Pytest.md) | Pytest discovery, assertions, fixtures, conftest.py, parametrize, markers, HTML reports | Convert scripts into a Pytest suite with failure screenshots |
| 20 | [Page Object Model and Framework Design](Phase-3-Python-Selenium-Pytest/Day-20-Page-Object-Model-and-Framework-Design.md) | Page Object Model, BasePage, framework layers, config, logging, data-driven tests | Build the framework skeleton; Phase 3 review |

### Phase 4: AI-Assisted Automation (Days 21-25)

| Day | Topic | What you learn | Hands-on lab |
| --- | --- | --- | --- |
| 21 | [AI-Assisted Coding and Test Generation](Phase-4-AI-Assisted-Automation/Day-21-AI-Assisted-Coding-and-Test-Generation.md) | AI coding assistants; giving AI framework context; reviewing AI code; breaking tests on purpose | Automate 10 manual cases with AI and log time saved and flaws |
| 22 | [Debugging and Flaky Tests with AI](Phase-4-AI-Assisted-Automation/Day-22-Debugging-and-Flaky-Tests-with-AI.md) | Failure triage; reading stack traces; Selenium exceptions; flaky test causes and fixes; AI-assisted debugging | Fix 5 intentionally broken tests and prove the fixes |
| 23 | [Playwright Basics (Python)](Phase-4-AI-Assisted-Automation/Day-23-Playwright-Basics.md) | Why Playwright; role and test-id locators; auto-waiting; expect assertions; codegen; browsers | First Playwright suite on Sauce Demo |
| 24 | [Playwright Advanced](Phase-4-AI-Assisted-Automation/Day-24-Playwright-Advanced.md) | Contexts, saved login, mobile emulation, network mocking, tracing, video, parallel runs | Mock an API, reuse login, investigate a failure in the trace viewer |
| 25 | [Hybrid Framework with AI Help](Phase-4-AI-Assisted-Automation/Day-25-Hybrid-Framework-with-AI-Help.md) | Hybrid framework design; Allure reports; AI code review for naming, duplication and security | Mini project: Framework v1; Phase 4 assessment |

### Phase 5: API, Performance, Mobile and Visual Testing (Days 26-29)

| Day | Topic | What you learn | Hands-on lab |
| --- | --- | --- | --- |
| 26 | [API Testing Fundamentals](Phase-5-API-Performance-Mobile-Visual/Day-26-API-Testing-Fundamentals.md) | REST, HTTP methods, status codes, headers, authentication; Postman collections, variables, tests, Newman | Test Restful Booker in Postman, including negative tests |
| 27 | [API Automation with AI](Phase-5-API-Performance-Mobile-Visual/Day-27-API-Automation-with-AI.md) | Requests + Pytest, API client class, fixtures with cleanup, JSON Schema, AI tests from OpenAPI | Automate 15 API checks |
| 28 | [Performance and Mobile Testing Overview](Phase-5-API-Performance-Mobile-Visual/Day-28-Performance-and-Mobile-Testing.md) | Load, stress, spike, soak tests; percentiles; Locust and JMeter; mobile apps, Appium, device clouds | A small Locust load test, AI interpretation of results, Appium walkthrough |
| 29 | [Visual, Accessibility and Security Basics with AI](Phase-5-API-Performance-Mobile-Visual/Day-29-Visual-Accessibility-and-Security.md) | Visual regression; accessibility (WCAG, axe-core, keyboard); OWASP Top 10 basics; SQL for testers | Visual check, accessibility scan and a database check; Phase 5 review |

### Phase 6: Building AI Agents (Days 30-36)

| Day | Topic | What you learn | Hands-on lab |
| --- | --- | --- | --- |
| 30 | [LLM APIs and a Test Generator App](Phase-6-Building-AI-Agents/Day-30-LLM-APIs-and-Test-Generator-App.md) | LLM APIs, keys, messages, structured output, tool calling, cost and rate limits | Streamlit app: requirement in, test cases out as Excel |
| 31 | [Agent Fundamentals and Your First Testing Agent](Phase-6-Building-AI-Agents/Day-31-Agent-Fundamentals.md) | The agent loop; tools; memory; stop conditions; guardrails; agentic vs scripted testing; tool development (contracts, safe actions, one definition for Claude, MCP, Bedrock and LangChain, tool tests and evals) | A Python agent that explores a site with Playwright and proposes test cases; two production-quality tools with 33 tests |
| 32 | [MCP (Model Context Protocol) for Testers](Phase-6-Building-AI-Agents/Day-32-MCP-for-Testers.md) | MCP hosts, clients and servers; Playwright MCP; security; testing servers with the MCP Inspector | Drive a browser in plain English; build and inspect a test-runner MCP server |
| 33 | [Browser Agents and Plain-English Tests](Phase-6-Building-AI-Agents/Day-33-Browser-Agents-and-Plain-English-Tests.md) | Plain-English test runners; browser agents; self-healing locators; Playwright Test Agents (planner, generator, healer) from a user story | Run English test cases end to end; add a verified self-healing locator; story → plan → tests → healing with Playwright Test Agents |
| 34 | [Multi-Agent Systems and Agent Frameworks](Phase-6-Building-AI-Agents/Day-34-Multi-Agent-Systems.md) | Multi-agent patterns; frameworks overview; human approval; guardrails; cost and latency | Planner → approval → executor → reporter regression pipeline |
| 35 | [LangChain and LangGraph](Phase-6-Building-AI-Agents/Day-35-LangChain-and-LangGraph.md) | LangChain blocks, LCEL, structured output, retrievers and RAG, tools and agents; LangGraph state, edges, checkpointers, interrupts | LCEL chains, RAG, a tool agent and a LangGraph workflow with human approval; offline tests with fake models |
| 36 | [Amazon Bedrock and Bedrock Agents](Phase-6-Building-AI-Agents/Day-36-Amazon-Bedrock-and-Bedrock-Agents.md) | Amazon Bedrock, Converse API, Anthropic SDK on Bedrock, Knowledge Bases, Guardrails, Bedrock Agents, AgentCore | Converse tool loop; create, invoke, trace and clean up a Bedrock Agent; Phase 6 review |

### Phase 7: Testing AI Systems and Evals (Days 37-41)

| Day | Topic | What you learn | Hands-on lab |
| --- | --- | --- | --- |
| 37 | [Testing AI Applications](Phase-7-Testing-AI-Systems-and-Evals/Day-37-Testing-AI-Applications.md) | Why LLM output varies; how test strategy changes; golden datasets; metrics for chatbots, RAG apps and agents | Build a 30-case golden dataset for a support chatbot and score a bot |
| 38 | [Hallucinations and RAG Testing](Phase-7-Testing-AI-Systems-and-Evals/Day-38-Hallucinations-and-RAG-Testing.md) | Hallucination types and causes; detection; grounding and citations; RAG metrics; embeddings and Chroma | Build a small RAG bot, seed hallucination traps, measure how often it falls for them |
| 39 | [LLM-as-a-Judge](Phase-7-Testing-AI-Systems-and-Evals/Day-39-LLM-as-a-Judge.md) | Rubrics; scoring vs pairwise; judge prompts; judge biases; calibration against human labels | Build a judge and measure agreement with your own ratings |
| 40 | [Eval Tools and Regression Evals](Phase-7-Testing-AI-Systems-and-Evals/Day-40-Eval-Tools-and-Regression-Evals.md) | DeepEval, Ragas, promptfoo, LangSmith, Langfuse; metrics and thresholds; evals in Pytest; end-to-end evaluation of an AI app through its UI and API | An eval suite that fails the build on a worse prompt; an automated API + UI eval of a chat app with layered scoring |
| 41 | [Testing Agents and AI Safety](Phase-7-Testing-AI-Systems-and-Evals/Day-41-Testing-Agents-and-AI-Safety.md) | Agent metrics and trajectories; prompt injection; jailbreaks; red teaming; bias; PII leakage; guardrail testing | Red-team the bot and the pipeline; findings report; Phase 7 review |

### Phase 8: CI/CD, Capstone and Career (Days 42-45)

| Day | Topic | What you learn | Hands-on lab |
| --- | --- | --- | --- |
| 42 | [Git and CI/CD](Phase-8-CICD-Capstone-and-Career/Day-42-Git-and-CICD.md) | Git workflow; CI/CD; GitHub Actions and Jenkins; Docker; Kubernetes and cloud basics; eval gates | Run the framework and eval suite in a GitHub Actions pipeline |
| 43 | [Capstone Build](Phase-8-CICD-Capstone-and-Career/Day-43-Capstone-Build.md) | Capstone options: AI-assisted framework, plain-English agent, or test generator with evals | Full day of guided capstone work |
| 44 | [Capstone Finish and Presentations](Phase-8-CICD-Capstone-and-Career/Day-44-Capstone-Presentations.md) | Presenting technical work: story, demo, metrics, limitations; peer review | Capstone presentations |
| 45 | [Career and Interview Preparation](Phase-8-CICD-Capstone-and-Career/Day-45-Career-and-Interview-Preparation.md) | AI-era QA roles; resume and GitHub portfolio; interview rounds and question bank; the product-company track ([Interview-Prep](../Interview-Prep/README.md)) | Mock interview, final exam and certificates |

## Assessment plan

| Component | Details | Weight |
| --- | --- | --- |
| Daily work | Short quiz and assignment | 10% |
| Phase tests | End of Phases 1 to 7 | 30% |
| Mini projects | Day 14 manual test pack, Day 25 framework | 20% |
| Capstone | Days 43 and 44 | 30% |
| Final exam and interview | Day 45 | 10% |

## Teaching tips

- Run every AI lab in the pattern **prompt, run, verify, improve**. Learners must check AI output and never trust it blindly.
- Give each day its notes page and a GitHub folder; learners commit their lab work daily.
- Use the same demo applications throughout so every phase builds on the last.
- Keep API keys out of code (environment variables or `ant auth login`) from the first API lab; use an AWS sandbox account for Day 36 and always run the cleanup script.
- Run each lab yourself before teaching it: tool versions, demo sites and model names change.
- Use the phase-wise demos for live sessions and the AI QA Copilot project as the reference capstone.

## Setup checklist (before Day 15)

- Python 3.10 or later, and VS Code with the Python extension.
- Google Chrome (latest).
- Git, and a GitHub account.
- From Day 30: Claude API access (`ant auth login`, or an `ANTHROPIC_API_KEY` environment variable). Keep keys out of code.
- For Day 36 (optional): an AWS account (sandbox recommended), the AWS CLI configured, and Bedrock model access in your region.
