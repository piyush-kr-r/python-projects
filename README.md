# Password Generator

A terminal-based password generator built in Python that creates secure passwords based on user preferences.

## What It Does

- Asks the user for a desired password length
- Lets the user choose whether to include:
  - Numbers (0-9)
  - Uppercase letters (A-Z)
  - Special characters (!@#$...)
- Generates a random password based on those choices
- Displays the final password

## How To Run

Make sure you have Python installed, then run:

```bash
python password_generator.py
```

## What I Learned

- How to use the `random` module, specifically `random.choice()` to pick random characters
- How to use the `string` module to access ready-made character sets like `string.ascii_lowercase`, `string.digits`, and `string.punctuation`
- How to build a character pool dynamically based on user input
- How loops and string concatenation work together to build output character by character
- Why password strength depends on pool size and length — a real cybersecurity concept

## Built As Part Of

My Python learning journey — Day 3 project.  
Goal: Building towards a career in cybersecurity.
