# Password Strength Checker

A command-line tool that checks the strength of a password and generates secure passwords.

## Features

- Scores passwords from 1–6 based on complexity rules
- Gives specific feedback on how to improve weak passwords
- Detects commonly used passwords
- Generates cryptographically random strong passwords
- Clean interactive menu

## Usage

```bash
python password_checker.py
```

## Scoring Criteria

| Criteria | Points |
|---|---|
| At least 8 characters | +1 |
| At least 12 characters | +1 |
| Contains uppercase letter | +1 |
| Contains lowercase letter | +1 |
| Contains a number | +1 |
| Contains a special character | +1 |

## Strength Levels

| Score | Strength |
|---|---|
| 0–2 | Weak |
| 3–4 | Moderate |
| 5 | Strong |
| 6 | Very Strong |

## Tech

- Python 3
- `re` module for pattern matching
- `random` and `string` for password generation