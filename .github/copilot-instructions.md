# How to work in this repo
- This is a practice position-sizing library in Python 3.12. Code is in
risk.py, tests are in tests/.
- Every change to risk.py needs a pytest test in tests/test_risk.py. Run
`python -m pytest -q` before you finish.
- Use type hints and a one-line docstring on every function.
- Raise ValueError with a clear message for bad inputs. Never return a zero
or negative share count silently.
- Don't edit anything under .github/ and don't add dependencies.
- Keep pull requests small: one issue, one change.