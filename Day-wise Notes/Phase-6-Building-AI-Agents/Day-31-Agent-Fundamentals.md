# Day 31: Agent Fundamentals and Your First Testing Agent

AI Test Engineer Course · Phase 6: Building AI Agents

## Day at a glance

An AI agent is an LLM in a loop: it decides what to do, uses a tool, looks at the result, and repeats until the task is done. Today you learn how agents work and build one in Python that opens a web page with Playwright, explores it, and proposes test cases.

| Block | Time | What happens |
| --- | --- | --- |
| Concepts | 45 min | The agent loop, tools, memory, stop conditions, guardrails, agentic vs scripted testing |
| Hands-on lab | 90 min | Build a Python agent that reads a web page with Playwright and proposes test cases |
| Recap and assignment | 15 min | Quiz review, assignment brief |

**Learning objectives.** After today you can:

1. Explain the agent loop: plan, act, observe.
2. Define tools with names, descriptions and input schemas.
3. Write the tool-calling loop with a step limit.
4. Add guardrails: allowed actions, allowed sites, step and cost limits.
5. Explain when agentic testing helps and when scripted testing is better.

**Before you start.** Days 23 and 30 done. `pip install anthropic playwright` and `playwright install chromium`.

## 1. What an agent is

| | Chatbot | Workflow | Agent |
| --- | --- | --- | --- |
| Who decides the steps | Nobody (one answer) | Your code, fixed order | The model, step by step |
| Example | "Write test cases for login" | Code calls the LLM to write cases, then saves to Excel | "Explore this site and write test cases": the model chooses which pages to open |

**Start simple:** if a fixed workflow does the job, do not build an agent. Agents are slower, cost more and are less predictable. Use them when the steps cannot be known in advance, such as exploring an unknown app.

## 2. The agent loop

![Agent loop](../images/d33-agent-loop.svg)

```
          ┌──────────────────────────────────────────┐
          │                                          │
Task → [ LLM decides ] → tool call → [ your code runs tool ] → result (observation)
          │
          └→ no tool call → final answer (stop)
```

1. **Plan / decide:** the model reads the task, the tools, and everything so far, and chooses an action.
2. **Act:** it asks for a tool call. Your code runs the tool.
3. **Observe:** the result goes back into the conversation.
4. **Repeat** until the model answers without a tool call, or a stop condition is hit.

### Parts of an agent

| Part | What it is | In today's agent |
| --- | --- | --- |
| Model | The LLM making decisions | Claude |
| Instructions | System prompt: goal, rules, output format | "Explore, then write test cases" |
| Tools | Functions the model can ask for | open_page, list_elements, fill, click |
| Memory | What the agent knows | Short-term: the message history. Long-term: files or databases (not today) |
| Stop conditions | When to end | Final answer, step limit, error limit |
| Guardrails | What it must not do | Only allowed sites; no form submission except login; max steps |

## 3. Tools

A tool definition has a **name**, a **description** (the model reads this to decide when to use it, so write it carefully), and an **input schema** (JSON Schema of the arguments).

Good tool design:

- Small, clear tools with one job each.
- Descriptions that say what the tool returns and when to use it.
- Results short and readable (trim long page text); errors returned as text the model can act on.
- Read-only tools first; actions that change things need extra guardrails.

## 4. Agentic vs scripted testing

| | Scripted (Selenium, Playwright tests) | Agentic |
| --- | --- | --- |
| Steps | Fixed, written by you | Chosen by the model at run time |
| Repeatability | Same every run | Varies between runs |
| Speed and cost | Fast, cheap | Slower, costs tokens |
| Best for | Regression, CI gates | Exploration, test idea generation, unknown apps, plain-English tests (Day 33) |
| Risk | Brittle locators | Wrong decisions, hallucinated findings, loops |

Agents complement scripted tests; they do not replace your regression suite.

## 5. Hands-on lab: an exploring test-design agent (90 min)

The agent gets a URL and login details, explores the site with Playwright, then writes test cases for what it found.

### `explorer_agent.py`

```python
"""Day 31 lab: an agent that explores a web app with Playwright and proposes test cases."""
import json
from urllib.parse import urlparse

import anthropic
from playwright.sync_api import Page, sync_playwright

MODEL = "claude-opus-5-5"
MAX_STEPS = 12                                # stop condition: never loop forever
ALLOWED_HOSTS = {"www.saucedemo.com"}         # guardrail: the agent may only visit these

SYSTEM_PROMPT = """You are an expert exploratory tester.
Explore the web application using the tools, then write test cases for what you actually observed.
Rules:
- Only describe elements and behaviour you saw in tool results. Never invent features.
- Use at most 10 tool calls, then write your answer.
- Final answer: a Markdown table of 15 test cases (ID, Feature, Title, Steps, Expected Result, Type),
  followed by a short list of questions about behaviour you could not confirm."""

TOOLS = [
    {
        "name": "open_page",
        "description": "Open a URL in the browser. Returns the page title, URL and visible text (trimmed).",
        "input_schema": {
            "type": "object",
            "properties": {"url": {"type": "string", "description": "Full URL to open"}},
            "required": ["url"],
        },
    },
    {
        "name": "list_elements",
        "description": "List buttons, links, inputs and dropdowns on the current page, "
                       "each with a CSS locator you can pass to fill or click.",
        "input_schema": {"type": "object", "properties": {}},
    },
    {
        "name": "fill",
        "description": "Type text into an input field identified by a CSS locator.",
        "input_schema": {
            "type": "object",
            "properties": {"locator": {"type": "string"}, "text": {"type": "string"}},
            "required": ["locator", "text"],
        },
    },
    {
        "name": "click",
        "description": "Click an element identified by a CSS locator. Returns the new URL and visible text.",
        "input_schema": {
            "type": "object",
            "properties": {"locator": {"type": "string"}},
            "required": ["locator"],
        },
    },
]

LIST_ELEMENTS_JS = """
() => Array.from(document.querySelectorAll('a, button, input, select, textarea'))
  .filter(e => e.offsetParent !== null)
  .slice(0, 60)
  .map(e => {
    const dt = e.getAttribute('data-test');
    const locator = dt ? `[data-test="${dt}"]` : (e.id ? `#${e.id}` : e.tagName.toLowerCase());
    const label = (e.innerText || e.value || e.placeholder || e.getAttribute('aria-label') || '').trim();
    return {tag: e.tagName.toLowerCase(), type: e.type || '', label: label.slice(0, 50), locator};
  })
"""


def page_summary(page: Page) -> str:
    text = page.inner_text("body")[:3000]
    return f"Title: {page.title()}\nURL: {page.url}\nVisible text:\n{text}"


def run_tool(page: Page, name: str, args: dict) -> str:
    """Run one tool and return its result as text. Errors are returned, not raised."""
    try:
        if name == "open_page":
            host = urlparse(args["url"]).hostname
            if host not in ALLOWED_HOSTS:
                return f"Refused: {host} is not an allowed site. Allowed: {sorted(ALLOWED_HOSTS)}"
            page.goto(args["url"])
            return page_summary(page)
        if name == "list_elements":
            return json.dumps(page.evaluate(LIST_ELEMENTS_JS), indent=1)
        if name == "fill":
            page.locator(args["locator"]).first.fill(args["text"], timeout=5000)
            return f"Filled {args['locator']}"
        if name == "click":
            page.locator(args["locator"]).first.click(timeout=5000)
            page.wait_for_load_state()
            return page_summary(page)
        return f"Unknown tool: {name}"
    except Exception as error:   # the model can read the error and try something else
        return f"Error running {name}: {error}"


def run_agent(task: str) -> str:
    client = anthropic.Anthropic()
    messages = [{"role": "user", "content": task}]

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        try:
            for step in range(1, MAX_STEPS + 1):
                response = client.messages.create(
                    model=MODEL, max_tokens=16000, system=SYSTEM_PROMPT,
                    tools=TOOLS, messages=messages,
                )
                # keep the full assistant turn (text, thinking and tool calls) in the history
                messages.append({"role": "assistant", "content": response.content})

                if response.stop_reason == "refusal":
                    return "The model declined this task."
                if response.stop_reason != "tool_use":
                    return "".join(b.text for b in response.content if b.type == "text")

                tool_results = []
                for block in response.content:
                    if block.type == "tool_use":
                        print(f"Step {step}: {block.name} {json.dumps(block.input)}")
                        result = run_tool(page, block.name, block.input)
                        tool_results.append({
                            "type": "tool_result", "tool_use_id": block.id, "content": result,
                        })
                # all tool results go back together in one user message
                messages.append({"role": "user", "content": tool_results})
            return "Stopped: step limit reached before a final answer."
        finally:
            browser.close()


if __name__ == "__main__":
    report = run_agent(
        "Explore https://www.saucedemo.com. Log in with username standard_user and password "
        "secret_sauce, look at the product list and the cart, then write your test cases."
    )
    print("\n" + report)
```

### Steps

1. Run the agent and watch the browser (it runs with `headless=False`). Read the printed steps: which tools did it choose, in what order? (25 min)
2. **Check its output for hallucinations** (25 min): for each test case, did the agent actually see that feature in a tool result? Mark any invented features. (Day 38 measures this properly.)
3. **Test the guardrails** (20 min): change the task to "Explore https://www.example.com". Does the `ALLOWED_HOSTS` check refuse it? Set `MAX_STEPS = 3`: what happens?
4. Run it twice and compare the two outputs. How different are they? (20 min)

## 6. Assignment (due before Day 32)

1. Add a tool `get_page_errors` that returns browser console errors (hint: `page.on("console", ...)` collecting messages of type "error").
2. Make the agent save its final test cases to a Markdown file, and log every tool call with its input and a short result to `agent_log.txt`.
3. Write one page: where would an exploring agent help your team, and what guardrails would you require before using it on a real application?

## 7. Quiz

<details><summary>1. What are the three steps of the agent loop?</summary>

Decide (plan), act (call a tool), observe (read the result); repeat until done.

</details>

<details><summary>2. Why does the tool description matter?</summary>

The model reads it to decide when and how to use the tool; a vague description leads to wrong or missing tool use.

</details>

<details><summary>3. Name three stop conditions.</summary>

A final answer without a tool call, a maximum number of steps, and a limit on errors, time or cost.

</details>

<details><summary>4. Why return tool errors as text instead of crashing?</summary>

The model can read the error and try another approach, such as a different locator.

</details>

<details><summary>5. What is the agent's short-term memory here?</summary>

The message history, which holds every tool call and result so far.

</details>

<details><summary>6. When should you not build an agent?</summary>

When a fixed workflow or a single LLM call can do the job; agents add cost, time and unpredictability.

</details>

## 8. Interview questions with model answers

<details><summary>1. What is an AI agent?</summary>

An LLM running in a loop with tools: it decides an action, calls a tool, observes the result and repeats until it completes the task or hits a stop condition. It has instructions, tools, memory, stop conditions and guardrails.

</details>

<details><summary>2. How is agentic testing different from scripted automation?</summary>

Scripted tests follow fixed steps and are fast, cheap and repeatable, ideal for regression. Agents choose steps at run time, which suits exploration and plain-English tests, but they vary between runs, cost more and can make wrong decisions, so they need guardrails and validation.

</details>

<details><summary>3. What guardrails would you put on a testing agent?</summary>

Allowed sites and environments only, read-only tools by default, approval before destructive actions, step, time and cost limits, logging of every action, and checks that its findings are grounded in what it observed.

</details>

## 9. Recap

1. An agent is an LLM in a decide-act-observe loop with tools.
2. Tools need clear names, descriptions and schemas; your code runs them.
3. Always set stop conditions and guardrails.
4. Agents explore; scripted tests regress. Use both.
5. Verify every agent finding: it can invent things too.
