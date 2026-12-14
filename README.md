# Python Learning Project

A go-to project for learning Python, from the first `print()` to object-oriented
design, file handling, API testing, and data work. Every topic has small, commented
examples you can run, change, and experiment with.

The examples are written for beginners. Comments explain not only what the code does,
but also why it works that way and what mistakes to avoid.

## What you will learn

| Area | Folder | What is inside |
|------|--------|----------------|
| Basics | `PythonPractice/01_Basics/` | Data types, strings, lists, tuples, sets, dictionaries, conditional statements, loops, functions, built-in functions, file I/O, and a cheat sheet that ties everything together |
| Advanced | `PythonPractice/02_Advanced/` | Packing and unpacking, list and dictionary comprehensions, lambda functions, `*args` and `**kwargs`, and type hints. See its [README](PythonPractice/02_Advanced/README.md) |
| Core concepts | `PythonPractice/03_concepts/` | Control flow, functions, file handling, JSON and CSV, regular expressions, pandas DataFrames, and a first program |
| Modules | `PythonPractice/03_concepts/modules/` | Examples for `os`, `pathlib`, `shutil`, `math`, `random`, `string`, `datetime`, `time`, `sys`, and `logging` |
| Object-oriented programming | `PythonPractice/04_OOPS/` | Classes and objects, encapsulation, abstraction, inheritance, polymorphism, `super()`, and dunder methods |
| API testing | `PythonPractice/05_API/` | Automated tests for GET, POST, PUT, and DELETE requests with `pytest` and `requests` |
| AI basics | `PythonPractice/06_AI/` | How language models work, prompting, embeddings, RAG, AI agents, and calling the Claude API. Runs offline; see its [README](PythonPractice/06_AI/README.md) |
| Mini project | `PythonPractice/08_MiniProject/` | A command-line library management app that brings the OOP ideas together. See its [README](PythonPractice/08_MiniProject/README.md) |
| Practice programs | `PythonPractice/09_Programs/` | Classic exercises: Fibonacci, factorial, prime numbers, palindromes, bubble sort, star patterns, a calculator, and a guessing game |

## Where Python is used

Python is one language with many uses. This project covers the basics that all of them share.

- **General programming and scripting:** automate everyday tasks such as renaming files,
  processing text, and generating reports. The `os`, `pathlib`, and `shutil` examples
  show how.
- **Web and APIs:** call web services and read their JSON responses with `requests`.
  The `PythonPractice/05_API/` folder shows a small API client in use.
- **Test automation:** write tests with `pytest` and check API behavior automatically.
  The `05_API` folder includes a shared fixture in `conftest.py` and HTML test reports.
- **Data work:** read and write JSON and CSV files, and analyze tables with pandas.
  See `PythonPractice/03_concepts/DataFrameExample.py`.
- **Artificial intelligence and machine learning:** most AI work is done in Python.
  Libraries such as NumPy, pandas, scikit-learn, and PyTorch, plus the official SDKs for
  AI model APIs, are all Python packages. The `PythonPractice/06_AI/` folder covers the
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
python3 PythonPractice/01_Basics/LoopExamples.py
python3 PythonPractice/03_concepts/modules/math_examples.py
```

Some examples write a file to the folder you run them from. For example,
`PythonBasicsCheatSheet.py` creates `demo_file.txt`. The module examples use temporary
folders and clean up after themselves.

### 4. Run the API tests

The API tests need an API key. Create `PythonPractice/05_API/.env` with your key:

```text
MY_API_KEY=your_key_here
# Optional overrides
BASE_URL=https://reqres.in/api/collections/products/records
PROJECT_ID=50550
```

Then run the tests:

```bash
cd PythonPractice/05_API
pytest -v
```

Each run creates an HTML report in `PythonPractice/05_API/reports/`. Keep `.env` private.
It is listed in `.gitignore`, so it is not committed.

Run the mini project from the project root:

```bash
python3 PythonPractice/08_MiniProject/library_management.py
```

## Suggested learning path

The folders are numbered in the order to learn them:

1. **Basics (`01_Basics/`):** start with `PythonBasicsCheatSheet.py`, then work through the topic files in order.
2. **Advanced (`02_Advanced/`):** comprehensions, lambda, `*args`/`**kwargs`, packing, and type hints.
3. **Core concepts (`03_concepts/`):** read `ControlFlow.py` and `Functions.py`, then the file handling and data examples. Then learn the standard library in `modules/`.
4. **Object-oriented programming (`04_OOPS/`):** go from classes to polymorphism.
5. **API testing (`05_API/`):** read the tests and the `conftest.py` setup.
6. **AI basics (`06_AI/`):** start with `AI_BASICS.md`, then run the numbered examples.
7. **Mini project (`08_MiniProject/`):** build and run the library management app.
8. **Practice (`09_Programs/`):** solve the exercises and try changing them.

## Project structure

```text
PythonProject-master/
├── PythonPractice/
│   ├── 01_Basics/         # Fundamental data types, control flow, and functions
│   ├── 02_Advanced/       # Comprehensions, lambda, *args/**kwargs, packing, type hints
│   ├── 03_concepts/       # Core concepts, file handling, and the modules folder
│   │   └── modules/       # Examples for standard library modules
│   ├── 04_OOPS/           # Object-oriented programming
│   ├── 05_API/            # API tests with pytest and requests
│   ├── 06_AI/             # AI basics: LLMs, prompts, embeddings, RAG, agents
│   ├── 07_MyFileFolder/   # Sample file folder
│   ├── 08_MiniProject/    # Library management CLI
│   ├── 09_Programs/       # Practice exercises
│   └── 10_practice/       # Scratch practice file
├── reports/               # Generated test reports
├── requirements.txt
└── README.md
```

## Tips for learning

- Run each file and read the output before changing anything.
- Change one line at a time and predict the result before you run it.
- Break the code on purpose, such as by using an index that is out of range, to see the error message.
- Write your own small version of each example from memory.

Happy coding!
