
# Password Strength Analyzer and Breach Checker

A Python-based cybersecurity utility that evaluates password strength and checks whether a password appears in the Pwned Passwords breach database.

## Features

- Five-point password strength assessment.
- Length and character-category checks.
- Password weakness feedback.
- SHA-1 hash-prefix breach lookup.
- Command-line interface.

## Technologies

- Python
- Regular expressions
- hashlib
- requests
- Pwned Passwords API

## Installation

```bash
git clone https://github.com/bhanutejabatchu/password-analyzer.git
cd password-analyzer
pip install -r requirements.txt
```

## Project Structure

- `password_checker.py`: command-line password assessment and breach lookup.
- `requirements.txt`: Python dependencies.

## Usage

```bash
python password_checker.py
```

Enter a password when prompted. Use only a disposable test password, never a real account password.

## Security Considerations

- Only the first five characters of the SHA-1 hash are sent to the breach-checking API.
- The script does not send the plaintext password.
- A negative breach result does not guarantee password safety.
- The current scoring system is educational, not a production password policy.

## Disclaimer

This project is intended for educational and defensive cybersecurity purposes.
