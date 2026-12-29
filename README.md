# Python Modular Bank

A command-line banking application in Python, organized into separate modules with reusable helper functions. This project is a modular version of a single-file bank program: shared tasks such as input handling and the welcome banner live in their own functions so they can be imported and reused.

---

## Features

- Welcome banner shown when the program starts
- Reusable amount input helper that validates user input
- Rejects non-numeric input with a clear message
- Rejects zero and negative amounts with a clear message
- Returns `None` on invalid input, so the calling code can easily skip the transaction

**[EDIT: add the features of your other modules here, for example deposit, withdraw, balance check and transaction history]**

---

## Concepts Practiced

- Splitting code into reusable functions and modules
- Separation of concerns: input handling and display kept apart from banking logic
- Input validation
- Exception handling (`try` / `except ValueError`)
- Using `None` as a return value to signal invalid input
- Formatted console output with string repetition (`"=" * 40`)

**[EDIT: add any other concepts used in the rest of the project, such as classes or custom exceptions]**

---

## Helper Functions

| Function | Purpose |
|----------|---------|
| `display_welcome()` | Prints the "Python Modular Bank" welcome banner |
| `get_amount()` | Asks the user for an amount and returns it as a `float`, or `None` if the input is invalid |

### How `get_amount()` behaves

| Input | Result |
|-------|--------|
| `500` | Returns `500.0` |
| `0` or `-50` | Prints "Amount must be greater than zero." and returns `None` |
| `abc` | Prints "Invalid input. Enter a numeric amount." and returns `None` |

### Example usage

```python
amount = get_amount()

if amount is not None:
    # continue with the transaction
    print(f"Processing Rs. {amount:.2f}")
```

---

## Project Structure

**[EDIT: replace with your actual file names]**

```
python-modular-bank/
|-- main.py        # program entry point and menu
|-- helpers.py     # get_amount(), display_welcome()
|-- README.md
```

---

## How to Run

1. Make sure Python 3 is installed:
   ```bash
   python --version
   ```
2. Clone this repository or download the files.
3. Run the main file:
   ```bash
   python main.py
   ```
   *(Replace the filename with your actual entry file.)*

No external libraries are required.

---

## Sample Output

**Welcome banner**

```
========================================
       PYTHON MODULAR BANK
========================================
```

**Amount validation**

```
Enter amount: abc
Invalid input. Enter a numeric amount.

Enter amount: -100
Amount must be greater than zero.
```

---

## Possible Improvements

- Let the user retry immediately instead of returning to the menu after invalid input
- Add a maximum transaction limit check
- Use the `decimal` module for accurate money calculations
- Save account data to a file
- Add unit tests for the helper functions

---

## Tech

- **Language:** Python 3
- **Type:** Command-line application

---

## Author

**Dhruv Mahajan**
- GitHub: [Dhruv0450](https://github.com/Dhruv0450)
- LinkedIn: [Dhruv Mahajan](https://www.linkedin.com/in/dhruv-mahajan-0a15213a0/)

---

If you found this useful, consider giving the repo a star.
