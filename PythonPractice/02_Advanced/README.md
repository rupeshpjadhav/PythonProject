# Advanced Python Examples

These files cover Python features that build on the basics in `PythonPractice/01_Basics/`.
Work through the basics first. Each file explains its topic with commented examples.

## Files

| File | Topic |
|------|-------|
| `PackingUnpackingExamples.py` | Packing values into tuples, unpacking them, star unpacking (`first, *rest = ...`), and unpacking into function calls |
| `ComprehensionExamples.py` | List, dictionary, and set comprehensions, with filters and nested loops |
| `LambdaExamples.py` | Small unnamed functions, and using them with `sorted()`, `map()`, and `filter()` |
| `ArgsKwargsExamples.py` | `*args` and `**kwargs` for functions that accept any number of arguments |
| `TypeHintsExamples.py` | Type hints for variables, functions, and collections, and what they do and do not enforce |

## Suggested order

1. `ComprehensionExamples.py`, since it builds on the list and dictionary basics
2. `LambdaExamples.py`
3. `PackingUnpackingExamples.py`
4. `ArgsKwargsExamples.py`
5. `TypeHintsExamples.py`

## Run an example

From the project root:

```bash
python3 PythonPractice/02_Advanced/ComprehensionExamples.py
```

The examples in this folder use only the standard library. Type hints need Python 3.9 or newer.
