# Day 15: Python Basics for Testers

AI Test Engineer Course · Phase 3: Python, Selenium and Pytest Essentials

📖 New word? Look it up in the [Glossary](../Glossary.md).

## Day at a glance

Automation starts with a programming language, and Python is the easiest to learn and the most used for testing and AI. Today you learn the basics (variables, data types, conditions and loops) through testing examples, and you use AI to explain code line by line.

| Block | Time | What happens |
| --- | --- | --- |
| Concepts | 45 min | Setup, variables, data types, strings, lists, dictionaries, conditions, loops |
| Hands-on lab | 90 min | Small testing scripts; AI explains code line by line |
| Recap and assignment | 15 min | Quiz review, assignment brief |

**Learning objectives.** After today you can:

1. Install Python and VS Code and run a script.
2. Use variables and the main data types.
3. Work with strings, lists and dictionaries.
4. Write `if`/`elif`/`else` conditions and `for`/`while` loops.
5. Ask AI to explain code, and check the explanation.

**Before you start.** Install Python 3.10+ (https://www.python.org/downloads, tick "Add python.exe to PATH" on Windows) and VS Code with the Python extension.

## At work: where today's skill is used

> 🏢 **At work.** Every morning a tester spends 40 minutes copying test results from a report into a spreadsheet and counting passes and fails. A 20-line Python script does it in two seconds, every day, without mistakes. You do not need to become a developer; a little Python turns boring repeated jobs into one command.

## 1. Setup

Check the install in a terminal:

```bash
python --version
```

Create a folder `day16`, open it in VS Code, create `hello.py`:

```python
print("Hello, tester!")
```

Run it with `python hello.py`, or the Run button in VS Code.

## 2. Variables and data types

![Python data types](../images/d16-data-types.svg)

> 💡 **In plain words:** a variable is a labelled box. You put something in it (`price = 29.99`) and use the label later. The **data type** is what kind of thing is in the box: a number, some text, true/false.

A variable is a name for a value. Python works out the type itself.

```python
username = "standard_user"      # str (text)
attempts = 3                    # int (whole number)
price = 29.99                   # float (decimal)
is_logged_in = False            # bool (True or False)
discount = None                 # NoneType (no value)

print(type(price))              # <class 'float'>
```

Type conversion is common in testing, because web pages give you text:

```python
price_text = "$29.99"
price = float(price_text.replace("$", ""))   # 29.99
count = int("3")                             # 3
print(str(42) + " items")                    # "42 items"
```

## 3. Strings

```python
message = "Epic sadface: Username is required"

print(len(message))                    # 34 (length)
print(message.lower())                 # all lowercase
print("required" in message)           # True (contains)
print(message.startswith("Epic"))      # True
print(message.split(": ")[1])          # "Username is required"
print(message.strip())                 # removes spaces at both ends

name = "Asha"
print(f"Welcome, {name}!")             # f-string: Welcome, Asha!
```

## 4. Lists

> 💡 **In plain words:** a list is a shopping list: items in order, you can add, remove and go through them one by one.

A list is an ordered collection.

```python
products = ["Backpack", "Bike Light", "Bolt T-Shirt"]

print(products[0])          # Backpack (index starts at 0)
print(products[-1])         # Bolt T-Shirt (last item)
products.append("Onesie")   # add to the end
products.remove("Bike Light")
print(len(products))        # 3
print(sorted(products))     # alphabetical copy

prices = [29.99, 9.99, 15.99]
print(min(prices), max(prices), sum(prices))
print(prices == sorted(prices))   # False: is the list already sorted ascending?
```

That last line is exactly how you will test the "sort by price" feature in Selenium.

## 5. Dictionaries

> 💡 **In plain words:** a dictionary is a phone book: you look up a **key** (a name) to get its **value** (a number), instantly, without reading the whole book.

A dictionary stores key-value pairs, like a row of test data.

```python
user = {"username": "standard_user", "password": "secret_sauce", "valid": True}

print(user["username"])           # standard_user
user["password"] = "wrong"        # update
print(user.get("email", "none"))  # "none" if the key does not exist

for key, value in user.items():
    print(key, "=", value)
```

A list of dictionaries is a dataset:

```python
test_users = [
    {"username": "standard_user", "password": "secret_sauce", "expect": "success"},
    {"username": "locked_out_user", "password": "secret_sauce", "expect": "locked"},
    {"username": "", "password": "secret_sauce", "expect": "username required"},
]
```

## 6. Conditions

```python
expected = "Products"
actual = "Products"

if actual == expected:
    print("PASS")
else:
    print(f"FAIL: expected {expected!r}, got {actual!r}")

age = 17
if age < 18:
    print("Reject: under age")
elif age <= 60:
    print("Accept")
else:
    print("Reject: over age")
```

Comparison operators: `==`, `!=`, `<`, `<=`, `>`, `>=`. Logical: `and`, `or`, `not`.

## 7. Loops

> 💡 **In plain words:** a loop is telling a helper "for every parcel in this pile, check the address". You write the instruction once; the computer repeats it for each item.

```python
# for loop over a list
for user in test_users:
    print("Testing login for:", user["username"] or "<empty>")

# range: 0, 1, 2
for attempt in range(3):
    print("Attempt", attempt + 1)

# while loop: repeat until a condition is false
retries = 0
while retries < 3:
    print("Retrying...")
    retries += 1
```

`break` leaves a loop early; `continue` skips to the next item.

## 8. Using AI to learn code

Ask AI to explain code line by line:

```
Explain this Python code line by line for a beginner tester.
For each line, say what it does and what the value of each variable is after it runs.
<code>
...
</code>
```

Then **check the explanation by running the code** and printing values. If the AI says a variable is 3 and your print shows 4, trust the print.

## 9. Hands-on lab (90 min)

Write each script yourself first. Then ask AI to explain your code and to suggest one improvement.

### Script 1: Boundary value generator (20 min)

Given a minimum and maximum, print the 3-value boundary values.

```python
minimum = 18
maximum = 60

boundaries = [minimum - 1, minimum, minimum + 1, maximum - 1, maximum, maximum + 1]
for value in boundaries:
    status = "valid" if minimum <= value <= maximum else "invalid"
    print(value, status)
```

### Script 2: Is the list sorted? (20 min)

```python
prices = [7.99, 9.99, 15.99, 15.99, 29.99, 49.99]

if prices == sorted(prices):
    print("PASS: prices are sorted low to high")
else:
    print("FAIL: prices are not sorted")

names = ["Test.allTheThings() T-Shirt (Red)", "Sauce Labs Onesie", "Sauce Labs Backpack"]
print("Z to A sorted:", names == sorted(names, reverse=True))
```

### Script 3: Validate a mobile number (25 min)

Rules from Day 11: 10 digits, first digit 6 to 9.

```python
numbers = ["9876543210", "5876543210", "98765", "98765abcde", "98765432101", ""]

for number in numbers:
    if len(number) != 10:
        print(number, "-> Reject: must be 10 digits")
    elif not number.isdigit():
        print(number, "-> Reject: digits only")
    elif number[0] not in "6789":
        print(number, "-> Reject: must start with 6-9")
    else:
        print(number, "-> Accept")
```

### Script 4: Test result summary (25 min)

```python
results = ["pass", "pass", "fail", "pass", "blocked", "fail", "pass"]

passed = results.count("pass")
failed = results.count("fail")
blocked = results.count("blocked")
executed = passed + failed

print(f"Executed: {executed}, Passed: {passed}, Failed: {failed}, Blocked: {blocked}")
print(f"Pass rate: {passed / executed * 100:.1f}%")
```

## 10. Assignment (due before Day 16)

1. Write a script that checks a password against the Day 3 rules (8 to 20 characters, at least one digit and one capital letter) for a list of 10 passwords, printing Accept or Reject with the reason.
2. Write a script that takes a list of dictionaries (test cases with `id` and `status`) and prints the failed IDs.
3. Ask AI to explain one of your scripts line by line; note one place it was wrong or unclear, if any.

## 11. Quiz

<details><summary>1. What does `products[-1]` return?</summary>

The last item of the list.

</details>

<details><summary>2. How do you convert "$29.99" into the number 29.99?</summary>

`float("$29.99".replace("$", ""))`

</details>

<details><summary>3. What does `"required" in message` return?</summary>

`True` if the text "required" appears in the string, otherwise `False`.

</details>

<details><summary>4. How do you check that a list is sorted in descending order?</summary>

`my_list == sorted(my_list, reverse=True)`

</details>

<details><summary>5. What is the difference between a list and a dictionary?</summary>

A list is ordered and accessed by index number. A dictionary stores key-value pairs and is accessed by key.

</details>

<details><summary>6. What does `range(3)` produce?</summary>

0, 1, 2.

</details>

## 12. Interview questions with model answers

<details><summary>1. Why is Python popular for test automation?</summary>

Simple, readable syntax; strong libraries (Selenium, Playwright, Pytest, Requests); fast to write; and it is the main language for AI and data tools, which matters more and more for testers.

</details>

<details><summary>2. What are Python's main data types?</summary>

int, float, str, bool, None, and collections: list, tuple, set and dict.

</details>

<details><summary>3. Write code to find duplicates in a list.</summary>

```python
items = ["a", "b", "a", "c", "b"]
seen, duplicates = set(), set()
for item in items:
    if item in seen:
        duplicates.add(item)
    seen.add(item)
print(duplicates)   # {'a', 'b'}
```

</details>

<details><summary>4. What is the difference between a list and a tuple?</summary>

A list is mutable (can change); a tuple is immutable (cannot change after creation). Tuples are used for fixed data such as a locator `(By.ID, "login-button")`.

</details>

## 13. Recap

1. Variables hold values; Python infers the type.
2. Strings, lists and dictionaries are the testers' everyday tools.
3. Conditions decide pass or fail; loops run the same check over many inputs.
4. Convert page text to numbers before comparing.
5. Use AI to explain code, then verify by running it.
