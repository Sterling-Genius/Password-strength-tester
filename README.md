# Password Strength Tester

## Overview
A Python tool to evaluate password strength based on length, character types, and common patterns. Demonstrates cybersecurity skills like programming and secure password principles.

**Skills**: Python, regex, password security.

## Technologies
- Python 3
- re module (built-in)

## Implementation
The script (`password_tester.py`) checks passwords for:
- Minimum 8 characters
- Uppercase, lowercase, numbers, special characters
- No common patterns (e.g., "password")

### Code Snippet
```python
def check_password_strength(password):
    if len(password) < 8:
        return "Weak: Too short (minimum 8 characters)."
    # ... (rest of function)