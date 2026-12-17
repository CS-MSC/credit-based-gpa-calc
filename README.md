# Credit-Based GPA Calculator

A simple command-line Python program that calculates a **credit-weighted GPA on a 0-100 scale**. Enter the credits and grade for each class, and it returns your weighted average for the semester.

## How it works

Each class counts in proportion to its credits, so a 5-credit class affects your GPA more than a 2-credit one:

```
GPA = (sum of credits × grade) / (sum of credits)
```

The result is **truncated** (not rounded) to three decimal places.

## Example

```
Credit Based  GPA Calculator
==============================
How many classes did you take this semester? 2
==============================
Class #1:
Num of credits (Followed by a space) and grade for the Class: 4 90
Credits: 4, Grade: 90
==============================
Class #2:
Num of credits (Followed by a space) and grade for the Class: 3 85
Credits: 3, Grade: 85
==============================
Your GPA is (0-100): 87.857
```

The calculation for this example: (4 × 90 + 3 × 85) / (4 + 3) = 615 / 7 ≈ 87.857.

## Getting started

**Requirements:** Python 3 (standard library only, nothing to install).

```bash
git clone https://github.com/CS-MSC/credit-based-gpa-calc.git
cd credit-based-gpa-calc
python gpa_calc.py
```

## Usage

1. Enter how many classes you took.
2. For each class, type the number of credits and the grade on one line, separated by a space (for example `4 90`).
3. The program prints your weighted GPA.

## Project structure

| File | Purpose |
|------|---------|
| `gpa_calc.py` | The whole program: input loop, `gpa_calc()` calculation, and output |

## Known limitations

- Credits and grades must be **whole numbers** (decimals like `92.5` are not accepted).
- There is **no input validation** yet: entering text, a missing value, or extra values on a line will crash the program.
- Entering `0` classes causes a division-by-zero error.
- Because of floating-point arithmetic, the printed result can occasionally show extra trailing digits.

## Roadmap

- [ ] Validate input and re-prompt on mistakes
- [ ] Accept decimal grades
- [ ] Round instead of truncate (or make it optional)
- [ ] Support other grading scales (such as a 4.0 scale)
