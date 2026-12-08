# Python Learning Project

A go-to project for learning Python, from the first `print()` to object-oriented
design, file handling, API testing, and data work. Every topic has small, commented
examples you can run, change, and experiment with.

The examples are written for beginners. Comments explain not only what the code does,
but also why it works that way and what mistakes to avoid.

## What you will learn

| Area | Folder | What is inside |
|------|--------|----------------|
| Basics | `PythonPractice/Basics/` | Data types, strings, lists, tuples, sets, dictionaries, conditional statements, loops, functions, built-in functions, file I/O, and a cheat sheet that ties everything together |
| Core concepts | `PythonPractice/concepts/` | Control flow, functions, file handling, JSON and CSV, regular expressions, pandas DataFrames, and a first program |
| Modules | `PythonPractice/concepts/modules/` | Examples for `os`, `pathlib`, `shutil`, `math`, `random`, `string`, `datetime`, `time`, `sys`, and `logging` |
| Object-oriented programming | `PythonPractice/OOPS/` | Classes and objects, encapsulation, abstraction, inheritance, polymorphism, `super()`, and dunder methods |
| Practice programs | `PythonPractice/Programs/` | Classic exercises: Fibonacci, factorial, prime numbers, palindromes, bubble sort, star patterns, a calculator, and a guessing game |
| Mini project | `PythonPractice/MiniProject/` | A command-line library management app that brings the OOP ideas together. See its [README](PythonPractice/MiniProject/README.md) |
| API testing | `PythonPractice/API/` | Automated tests for GET, POST, PUT, and DELETE requests with `pytest` and `requests` |
| AI basics | `PythonPractice/AI/` | How language models work, prompting, embeddings, RAG, AI agents, and calling the Claude API. Runs offline; see its [README](PythonPractice/AI/README.md) |

## Where Python is used

Python is one language with many uses. This project covers the basics that all of them share.

- **General programming and scripting:** automate everyday tasks such as renaming files,
  processing text, and generating reports. The `os`, `pathlib`, and `shutil` examples
  show how.
- **Web and APIs:** call web services and read their JSON responses with `requests`.
  The `PythonPractice/API/` folder shows a small API client in use.
- **Test automation:** write tests with `pytest` and check API behavior automatically.
  The `API` folder includes a shared fixture in `conftest.py` and HTML test reports.
- **Data work:** read and write JSON and CSV files, and analyze tables with pandas.
  See `PythonPractice/concepts/DataFrameExample.py`.
- **Artificial intelligence and machine learning:** most AI work is done in Python.
  Libraries such as NumPy, pandas, scikit-learn, and PyTorch, plus the official SDKs for
  AI model APIs, are all Python packages. The `PythonPractice/AI/` folder covers the
  core ideas (LLMs, prompts, embeddings, RAG, and agents) with examples that run
  offline and call Claude when an API key is set.

## Getting started

### 1. Requirements

- Python 3.9 or newer. The project's virtual environment uses Python 3.9.
  Some examples are shown with comments for newer syntax, such as the `match` statement
  in Python 3.10+, but the code runs on 3.9.

### 2. Set up a virtual environment

From the project root:

```bash
python3 -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
pip install pytest pytest-html pandas
```

`requirements.txt` installs `requests` and `python-dotenv`. The API tests also need
`pytest-html` for their reports, and the DataFrame example needs `pandas`.

### 3. Run an example

Run any file directly:

```bash
python3 PythonPractice/Basics/LoopExamples.py
python3 PythonPractice/concepts/modules/math_examples.py
```

Some examples write a file to the folder you run them from. For example,
`PythonBasicsCheatSheet.py` creates `demo_file.txt`. The module examples use temporary
folders and clean up after themselves.

### 4. Run the API tests

The API tests need an API key. Create `PythonPractice/API/.env` with your key:

```text
MY_API_KEY=your_key_here
# Optional overrides
BASE_URL=https://reqres.in/api/collections/products/records
PROJECT_ID=50550
```

Then run the tests:

```bash
cd PythonPractice/API
pytest -v
```

Each run creates an HTML report in `PythonPractice/API/reports/`. Keep `.env` private.
It is listed in `.gitignore`, so it is not committed.

Run the mini project from the project root:

```bash
python3 PythonPractice/MiniProject/library_management.py
```

## Suggested learning path

1. **Basics:** start with `PythonBasicsCheatSheet.py`, then work through the topic files in order.
2. **Core concepts:** read `concepts/ControlFlow.py` and `concepts/Functions.py`, then the file handling and data examples.
3. **Modules:** learn the standard library in `concepts/modules/`.
4. **Object-oriented programming:** go through `OOPS/` from classes to polymorphism.
5. **Practice:** solve the exercises in `Programs/` and try changing them.
6. **Projects:** run the mini project, then read the API tests and extend them.

## Project structure

```text
PythonProject-master/
├── PythonPractice/
│   ├── Basics/          # Fundamental data types, control flow, and functions
│   ├── concepts/        # Core concepts, file handling, and the modules folder
│   │   └── modules/     # Examples for standard library modules
│   ├── OOPS/            # Object-oriented programming
│   ├── Programs/        # Practice exercises
│   ├── MiniProject/     # Library management CLI
│   ├── API/             # API tests with pytest and requests
│   └── AI/              # AI basics: LLMs, prompts, embeddings, RAG, agents
├── reports/             # Generated test reports
├── requirements.txt
└── README.md
```

## Tips for learning

- Run each file and read the output before changing anything.
- Change one line at a time and predict the result before you run it.
- Break the code on purpose, such as by using an index that is out of range, to see the error message.
- Write your own small version of each example from memory.

Happy coding!
