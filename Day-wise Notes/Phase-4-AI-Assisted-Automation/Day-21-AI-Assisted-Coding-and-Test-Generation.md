# Day 21: AI-Assisted Coding and Test Generation

AI Test Engineer Course · Phase 4: AI-Assisted Automation

📖 New word? Look it up in the [Glossary](../Glossary.md).

## Day at a glance

Today you use AI coding assistants (GitHub Copilot, Claude, ChatGPT) to generate, explain, refactor and debug test code, and you convert your Day 10 manual test cases into Selenium and Pytest scripts. The rule for the whole phase: **always run, read and understand generated code before you keep it.**

| Block | Time | What happens |
| --- | --- | --- |
| Concepts | 45 min | Types of AI coding tools, prompting for code, context, reviewing generated code, common AI code flaws |
| Hands-on lab | 90 min | Automate 10 manual test cases with AI; measure time saved; list the flaws |
| Recap and assignment | 15 min | Quiz review, assignment brief |

**Learning objectives.** After today you can:

1. Use inline completion (Copilot) and chat assistants for test code.
2. Give AI the right context: framework structure, page objects, conventions.
3. Convert manual test cases into automated tests that fit your framework.
4. Review AI code with a checklist and spot its typical flaws.
5. Measure the time AI saves honestly.

**Before you start.** Day 20 framework working. VS Code with GitHub Copilot (free tier available) and/or access to Claude or ChatGPT.

## At work: where today's skill is used

> 🏢 **At work.** A tester uses an AI assistant to write a Playwright test in 2 minutes instead of 30. It runs green. In review, a colleague notices it never actually checks the result, so it would pass even if the feature was broken. AI makes you faster only if you can review its code; today teaches both.

## 1. Kinds of AI coding help

> 💡 **In plain words:** AI coding tools are a very fast junior pair-programmer: good at drafts, boilerplate and explanations; it still needs a senior (you) to check every line.

| Tool type | Examples | Best for |
| --- | --- | --- |
| Inline completion | GitHub Copilot, Gemini Code Assist | Finishing the line or function you are typing |
| Chat in the editor | Copilot Chat, Claude in VS Code | Explaining, generating a file, refactoring selected code |
| Chat apps | Claude, ChatGPT, Gemini | Larger generation, design discussions, debugging |
| Coding agents | Claude Code, Copilot agent mode | Multi-file changes, running tests and fixing failures |

Tasks AI does well for testers:

- **Generate:** test functions from a test case, page objects from HTML, parametrise data.
- **Explain:** an unfamiliar framework, a regular expression, a stack trace.
- **Refactor:** move repeated code into a fixture or BasePage, rename for clarity.
- **Debug:** suggest causes of a failure from the error and the code.
- **Convert:** manual steps to code, Selenium to Playwright (Day 23), Java to Python.

## 2. Give the AI context

AI writes code that fits *your* framework only if it sees your framework. Include:

- The folder structure.
- The relevant page objects and `conftest.py` fixtures.
- Conventions: "use page objects, no locators in tests", "explicit waits only", "use fixtures `inventory` and `login_page`".
- The manual test case, exactly.

```
You are an SDET working in this Pytest + Selenium framework (Page Object Model).

Rules:
- Tests must use the existing page objects and fixtures; no locators or driver calls in tests.
- If a page method is missing, write it in the page class, using BasePage methods
  (click, type, text_of, find_all, is_present). Explicit waits only; never time.sleep.
- One test per test case; name tests test_<behaviour>. Assert the expected result exactly.

Existing code:
<conftest.py> ... </conftest.py>
<pages/base_page.py> ... </pages/base_page.py>
<pages/checkout_page.py> ... </pages/checkout_page.py>

Manual test case to automate:
TC-CHK-04: Checkout fails without postal code
Preconditions: logged in as standard_user, Sauce Labs Backpack in cart
Steps: 1. Open cart 2. Click Checkout 3. Enter first name "Asha", last name "Rao", leave postal code empty 4. Click Continue
Expected: Error "Error: Postal Code is required" is shown; user stays on the checkout information page.
```

## 3. Reviewing AI-generated test code

![AI code review steps](../images/d23-ai-code-review.svg)

> 💡 **In plain words:** a test that cannot fail is like a smoke alarm without a battery: it looks reassuring and protects nothing. Always ask "would this test fail if the feature were broken?"

### Common flaws in AI test code

| Flaw | Example |
| --- | --- |
| Outdated API | `find_element_by_id`, old Playwright syntax |
| Invented methods or locators | `page.click_and_wait()`, `#postalCode` when the id is `postal-code` |
| `time.sleep` | Instead of explicit waits |
| Weak or no assertions | Only `assert True`, or checking that an element exists instead of its text |
| Ignoring the framework | Locators and `driver` calls written straight into the test |
| Over-broad `try/except` | Swallows the failure so the test always passes |
| Hard-coded data and URLs | Instead of config and fixtures |
| Tests depending on each other | Test 2 assumes Test 1 left an item in the cart |

### Review checklist

- [ ] It runs, and it fails when the feature is broken (break it on purpose to check).
- [ ] Every locator exists (checked in DevTools).
- [ ] It follows the framework: page objects, fixtures, no sleeps.
- [ ] The assertion matches the expected result exactly.
- [ ] I can explain every line.

**"Make the test fail on purpose" is the most important check.** A test that passes even when the feature is broken is worse than no test, because it gives false confidence.

## 4. Measuring time saved

Track honestly: time to write manually vs time to prompt, review and fix.

| Test case | Manual time (min) | AI: prompt + review + fix (min) | Flaws found in AI code |
| --- | --- | --- | --- |

Typical result: big savings on repetitive tests and page objects; little or none on tricky waits or unusual flows.

## 5. Hands-on lab: automate 10 manual cases with AI (90 min)

Use 10 of your Day 10 Sauce Demo checkout test cases (or the list below).

1. TC-CHK-01: Complete checkout with one item shows "Thank you for your order!"
2. TC-CHK-02: Checkout with two items lists both on the overview page
3. TC-CHK-03: First name required
4. TC-CHK-04: Postal code required
5. TC-CHK-05: Last name required
6. TC-CHK-06: Cancel on the information page returns to the cart
7. TC-CHK-07: Cancel on the overview page returns to the inventory page
8. TC-CHK-08: Item total equals the sum of item prices
9. TC-CHK-09: Total equals item total plus tax
10. TC-CHK-10: Cart is empty after the order is complete

### Step 1 (10 min)

Write TC-CHK-01 yourself, without AI, and time it.

### Step 2 (50 min)

Generate TC-CHK-02 to 10 with AI, using the context prompt from section 2. For each: run it, apply the checklist, break it on purpose, fix it, and log time and flaws.

Hint for TC-CHK-08 and 09: the overview page shows labels like "Item total: $29.99", "Tax: $2.40", "Total: $32.39". Parse the numbers and compare with `round(..., 2)`; never compare floats exactly without rounding.

### Step 3 (20 min)

Ask AI to refactor: "Find duplication in these tests and suggest fixtures or page methods to remove it." Apply the good suggestions.

### Step 4 (10 min)

Share your time and flaw table with the class. Which flaw type was most common?

## 6. Assignment (due before Day 22)

1. Finish all 10 tests, all passing, each one checked by breaking it on purpose.
2. Submit your time and flaw table with a half-page conclusion: where did AI save time, and where did it cost time?
3. Ask AI to generate a page object for https://the-internet.herokuapp.com/login from its HTML, and fix whatever is wrong.

## 7. Quiz

<details><summary>1. Why paste your page objects and conftest into the prompt?</summary>

So the AI uses your existing methods and fixtures instead of inventing its own and putting locators in the tests.

</details>

<details><summary>2. What is the single most important check for a generated test?</summary>

Break the feature or expected value on purpose and confirm the test fails. A test that cannot fail is useless.

</details>

<details><summary>3. Name four common flaws in AI test code.</summary>

Any four of: outdated APIs, invented methods or locators, time.sleep, weak assertions, ignoring the framework, broad try/except, hard-coded data, dependent tests.

</details>

<details><summary>4. Why round when comparing prices?</summary>

Floating-point arithmetic is imprecise (0.1 + 0.2 is 0.30000000000000004), so compare rounded values.

</details>

<details><summary>5. Is it acceptable to commit AI-generated code you do not fully understand?</summary>

No. You must be able to explain every line; you own the code and its failures.

</details>

## 8. Interview questions with model answers

<details><summary>1. How do you use AI tools like Copilot in test automation?</summary>

For generating tests and page objects from manual cases, explaining code and errors, refactoring duplication and converting between frameworks. I give it my framework context and conventions, then run, read and break every generated test before committing.

</details>

<details><summary>2. What risks come with AI-generated test code?</summary>

False confidence from tests that cannot fail, outdated or invented APIs, brittle locators, sleeps, security issues such as hard-coded credentials, and code nobody understands. I mitigate with review checklists, mutation-style checks (break it on purpose) and code review.

</details>

<details><summary>3. How much faster are you with AI?</summary>

Give real numbers from your log, for example: "About 40 to 60% faster for repetitive UI tests and page objects; little gain on complex synchronisation problems, where I still debug myself."

</details>

## 9. Recap

1. AI generates, explains, refactors, debugs and converts test code.
2. Give it your framework context and rules, or it invents its own.
3. Run, read and understand every line before keeping it.
4. Break each test on purpose: it must fail when it should.
5. Measure time saved honestly, including review and fixes.
