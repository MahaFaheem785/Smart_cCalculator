# Agent Guidance for SmartCalculator_UI

## Project overview
- Simple Python CLI calculator application.
- Entrypoint is `main.py`.
- Functional modules:
  - `arithmatic.py` for arithmetic operations.
  - `bmi.py` for BMI calculation and category output.
  - `temperature1.py` for Celsius/Fahrenheit conversion.
  - `length.py` for length conversion utilities.

## What agents should know
- This repository has no package metadata or tests yet.
- The code is intended to run with Python 3 using `python main.py`.
- `main.py` reads console input and delegates to helper modules.
- Most helper functions currently print results directly, but improvements should favor returning values and leaving presentation to the calling script.
- There is no existing build or CI configuration; keep changes simple and easy to run locally.

## Recommended conventions for edits
- Preserve or improve the modular separation between `main.py` and helper modules.
- Add `if __name__ == "__main__"` guards when creating new runnable modules.
- Use clear function names and avoid spelling mistakes unless renaming files consistently (for example, `arithmatic.py` is the existing module name).
- Validate user input in `main.py` before conversion and arithmetic operations.
- Prefer small, testable functions in modules and move input/output logic to the CLI layer.

## Useful notes
- Do not assume external dependencies; none are declared.
- Keep the UI simple and terminal-based.
- If adding new features, follow the existing CLI menu pattern.

## Suggested next customization
- Add a lightweight skill or task-specific instructions for code quality improvements, e.g., `create-skill` to detect and fix console-input validation and modular returns.
