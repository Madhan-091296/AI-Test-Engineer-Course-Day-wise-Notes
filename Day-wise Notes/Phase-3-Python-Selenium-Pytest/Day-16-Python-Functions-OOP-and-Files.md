# Day 16: Python Functions, OOP and Files

AI Test Engineer Course · Phase 3: Python, Selenium and Pytest Essentials

📖 New word? Look it up in the [Glossary](../Glossary.md).

## Day at a glance

Real test frameworks are built from functions, classes and modules, and they read test data from files. Today you learn all four, plus exception handling, and you build a reusable data reader that loads test data from CSV, JSON and Excel. You will use it in your framework on Day 20.

| Block | Time | What happens |
| --- | --- | --- |
| Concepts | 45 min | Functions, classes and objects, modules, exceptions, reading CSV, JSON and Excel |
| Hands-on lab | 90 min | Build a data reader utility |
| Recap and assignment | 15 min | Quiz review, assignment brief |

**Learning objectives.** After today you can:

1. Write functions with parameters, default values and return values.
2. Create classes with attributes and methods, and explain inheritance.
3. Split code into modules and import them.
4. Handle errors with `try`/`except`/`finally`.
5. Read CSV, JSON and Excel files into Python lists and dictionaries.

**Before you start.** Day 15 done. Install the Excel library: `pip install openpyxl`.

## At work: where today's skill is used

> 🏢 **At work.** Your test scripts have grown to 15 files, each with its own copy of the login code. The login page changes and you must fix 15 places. Functions and classes let you write it once and reuse it everywhere, and reading test data from CSV or Excel lets non-programmers add test cases without touching code.

## 1. Functions

> 💡 **In plain words:** a function is a recipe with a name. Write "how to make tea" once, then just say `make_tea()` whenever you need tea, optionally with options like `make_tea(sugar=2)`.

A function is a named, reusable block of code.

```python
def is_valid_mobile(number):
    """Return True if number is 10 digits starting with 6-9."""
    return len(number) == 10 and number.isdigit() and number[0] in "6789"

print(is_valid_mobile("9876543210"))   # True
print(is_valid_mobile("12345"))        # False
```

Default and keyword arguments:

```python
def login_data(username, password="secret_sauce", remember=False):
    return {"username": username, "password": password, "remember": remember}

print(login_data("standard_user"))
print(login_data("locked_out_user", remember=True))
```

Rules for good functions: one job, a clear name (verb + noun), a short docstring, and return values instead of printing when the result is used elsewhere.

## 2. Classes and objects (OOP)

> 💡 **In plain words:** a **class** is a blueprint for a house; an **object** is an actual house built from it. Many houses (objects) can come from one blueprint, each with its own paint colour (data).

A **class** is a blueprint; an **object** is one thing made from it. In test automation, classes model pages (Day 20), users and API clients.

```python
class User:
    def __init__(self, username, password):
        self.username = username        # attribute
        self.password = password

    def credentials(self):              # method
        return (self.username, self.password)

    def __repr__(self):
        return f"User({self.username!r})"

standard = User("standard_user", "secret_sauce")
print(standard.credentials())   # ('standard_user', 'secret_sauce')
print(standard)                  # User('standard_user')
```

### The four OOP ideas, in testing terms

![OOP ideas](../images/d17-oop.svg)

| Idea | Meaning | Testing example |
| --- | --- | --- |
| Encapsulation | Keep data and the code that uses it together; hide details | A `LoginPage` class hides its locators; tests call `login(user)` |
| Inheritance | A class reuses another class's code | `LoginPage(BasePage)` gets `click()` and `type()` from `BasePage` |
| Polymorphism | Different classes, same method name | `ChromeDriverFactory.create()` and `FirefoxDriverFactory.create()` |
| Abstraction | Expose what something does, not how | Tests say `cart.item_count()`, not the XPath |

Inheritance example:

```python
class BasePage:
    def __init__(self, name):
        self.name = name

    def open(self):
        print(f"Opening {self.name}")

class LoginPage(BasePage):
    def login(self, username, password):
        print(f"Logging in as {username}")

page = LoginPage("Login page")
page.open()                         # inherited from BasePage
page.login("standard_user", "x")    # its own method
```

## 3. Modules and packages

A **module** is a `.py` file; a **package** is a folder of modules (with an optional `__init__.py`).

```
day17/
├── utils/
│   ├── __init__.py
│   └── validators.py      # contains is_valid_mobile()
└── main.py
```

```python
# main.py
from utils.validators import is_valid_mobile
print(is_valid_mobile("9876543210"))
```

Install third-party packages with `pip install <name>`, and record them in `requirements.txt`:

```
selenium
pytest
openpyxl
```

Then anyone can install everything with `pip install -r requirements.txt`. Use a virtual environment per project: `python -m venv .venv`, then activate it (`.venv\Scripts\activate` on Windows, `source .venv/bin/activate` on macOS/Linux).

## 4. Exceptions

> 💡 **In plain words:** an exception is the program shouting "I can't do this!" (file missing, wrong number). Handling it is like a waiter saying "sorry, that dish is finished, can I offer this instead?" rather than the restaurant shutting down.

When something goes wrong, Python raises an exception. Handle the ones you expect:

```python
def read_price(text):
    try:
        return float(text.replace("$", ""))
    except ValueError:
        print(f"Could not read a price from {text!r}")
        return None
    finally:
        print("Price check done")   # always runs

read_price("$29.99")
read_price("free")
```

Raise your own exceptions for clear failures:

```python
def check_status(code):
    if code != 200:
        raise AssertionError(f"Expected status 200, got {code}")
```

Do not catch everything with a bare `except:`; it hides real bugs.

## 5. Reading files

### CSV

```python
import csv

with open("users.csv", newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))    # each row becomes a dict keyed by the header
print(rows[0]["username"])
```

### JSON

```python
import json

with open("config.json", encoding="utf-8") as f:
    config = json.load(f)
print(config["base_url"])
```

### Excel

```python
from openpyxl import load_workbook

wb = load_workbook("testdata.xlsx", read_only=True)
sheet = wb["Login"]
rows = list(sheet.iter_rows(values_only=True))
header, data = rows[0], rows[1:]
records = [dict(zip(header, row)) for row in data]
```

The `with` statement closes the file automatically, even if an error happens.

## 6. Hands-on lab: data reader utility (90 min)

Build a module that reads test data from CSV, JSON or Excel and always returns a list of dictionaries.

### Step 1: Create test data files (15 min)

`data/users.csv`. The expected messages contain commas, so they must be in double quotes; without the quotes the row splits into too many columns:

```
username,password,expected
standard_user,secret_sauce,success
locked_out_user,secret_sauce,"Epic sadface: Sorry, this user has been locked out."
,secret_sauce,"Epic sadface: Username is required"
```

`data/config.json`:

```json
{
  "base_url": "https://www.saucedemo.com",
  "browser": "chrome",
  "timeout": 10
}
```

`data/users.xlsx`: create it in Excel with a sheet named `Login` and the same three columns and rows as the CSV.

### Step 2: Write the reader (`utils/data_reader.py`) (40 min)

```python
"""Read test data from CSV, JSON or Excel into a list of dictionaries."""
import csv
import json
from pathlib import Path

from openpyxl import load_workbook


class DataReader:
    def __init__(self, base_dir="data"):
        self.base_dir = Path(base_dir)

    def read(self, file_name, sheet=None):
        path = self.base_dir / file_name
        if not path.exists():
            raise FileNotFoundError(f"Test data file not found: {path}")

        suffix = path.suffix.lower()
        if suffix == ".csv":
            return self._read_csv(path)
        if suffix == ".json":
            return self._read_json(path)
        if suffix in (".xlsx", ".xlsm"):
            return self._read_excel(path, sheet)
        raise ValueError(f"Unsupported file type: {suffix}")

    def _read_csv(self, path):
        with open(path, newline="", encoding="utf-8") as f:
            return list(csv.DictReader(f))

    def _read_json(self, path):
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
        return data if isinstance(data, list) else [data]

    def _read_excel(self, path, sheet):
        wb = load_workbook(path, read_only=True)
        ws = wb[sheet] if sheet else wb.active
        rows = list(ws.iter_rows(values_only=True))
        wb.close()
        if not rows:
            return []
        header = [str(h) for h in rows[0]]
        return [
            {key: ("" if value is None else value) for key, value in zip(header, row)}
            for row in rows[1:]
        ]
```

### Step 3: Use it (`main.py`) (15 min)

```python
from utils.data_reader import DataReader

reader = DataReader()

for row in reader.read("users.csv"):
    print("CSV:", row)

print("JSON:", reader.read("config.json"))

for row in reader.read("users.xlsx", sheet="Login"):
    print("Excel:", row)

try:
    reader.read("missing.csv")
except FileNotFoundError as error:
    print("Handled:", error)
```

### Step 4: Ask AI to review (20 min)

Paste `data_reader.py` into AI: "Review this test data reader for bugs, edge cases and readability. List issues only; do not rewrite the whole file." Decide which suggestions to accept. Possible ones: empty CSV file, Excel cells with numbers (a postal code 560001 becomes an int), an empty username coming back as `None` instead of `""` (the code above already handles this).

## 7. Assignment (due before Day 17)

1. Add a method `read_filtered(file_name, **filters)` that returns only rows matching the filters, for example `read_filtered("users.csv", expected="success")`.
2. Write a `TestResult` class with `test_id`, `status` and `duration`, and a function that takes a list of them and returns the pass rate.
3. Add a `requirements.txt` to your project.

## 8. Quiz

<details><summary>1. What is the difference between a class and an object?</summary>

A class is a blueprint; an object is an instance created from it.

</details>

<details><summary>2. What does `self` refer to in a method?</summary>

The object the method is called on.

</details>

<details><summary>3. Why use `with open(...)`?</summary>

It closes the file automatically, even if an error occurs.

</details>

<details><summary>4. What does `csv.DictReader` return for each row?</summary>

A dictionary keyed by the CSV header.

</details>

<details><summary>5. Why avoid a bare `except:`?</summary>

It catches every error, including real bugs and keyboard interrupts, and hides them.

</details>

<details><summary>6. Why must a CSV value containing a comma be quoted?</summary>

Otherwise the comma is read as a column separator and the row splits into too many columns.

</details>

## 9. Interview questions with model answers

<details><summary>1. Explain the OOP concepts you use in automation.</summary>

Encapsulation: page objects hide locators behind methods. Inheritance: page classes extend a BasePage with common actions. Polymorphism: different browser factories with the same `create()` method. Abstraction: tests call business actions like `login()`, not low-level clicks.

</details>

<details><summary>2. How do you handle test data in your framework?</summary>

External files (CSV, JSON, Excel) read by a utility that returns a list of dictionaries, used for data-driven tests with Pytest parametrisation. Configuration such as URLs and timeouts is in a separate config file, and secrets come from environment variables.

</details>

<details><summary>3. What is the difference between `try/except` and `finally`?</summary>

`except` runs only when a matching error happens. `finally` always runs, error or not, so it is used for cleanup like closing a browser.

</details>

## 10. Recap

1. Functions do one job and return results.
2. Classes bundle data and behaviour; inheritance shares common code.
3. Modules and `requirements.txt` keep projects organised and reproducible.
4. Handle expected exceptions; never hide all of them.
5. Test data lives in files, read into lists of dictionaries.
