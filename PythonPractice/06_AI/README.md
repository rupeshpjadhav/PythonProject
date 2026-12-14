# AI Examples

Small, commented Python examples for the core ideas behind AI applications:
how language models work, how to write prompts, how text is compared by meaning,
how RAG adds your own data to a model's answers, and how AI agents use tools.

Every example runs **without an API key**. If you add one, the examples also call a real Claude model.

New to AI? Read [AI_BASICS.md](AI_BASICS.md) first. It explains tokens, prompts, embeddings, RAG,
agents, and hallucinations, and shows which example file demonstrates each idea.

## Files

| File | What it teaches |
|------|-----------------|
| `llm_helper.py` | A shared helper that calls Claude when a key is set. Returns `None` otherwise. |
| `01_what_is_an_llm.py` | How a language model predicts the next word, built from scratch in a few lines |
| `02_prompting_basics.py` | System messages, clear vs vague prompts, templates, few-shot examples, and conversation history |
| `03_embeddings_and_similarity.py` | Turning text into vectors and comparing them with cosine similarity |
| `04_rag_example.py` | Retrieval-Augmented Generation: index, retrieve, augment, and generate |
| `05_ai_agent_example.py` | An agent loop that chooses tools, runs them safely, and records observations |
| `06_call_claude_api.py` | How to call the Claude API from Python, with the full SDK code shown |

Work through the files in order. Each one builds on the ideas in the one before.

## Run the examples

From the project root:

```bash
python3 PythonPractice/06_AI/01_what_is_an_llm.py
python3 PythonPractice/06_AI/04_rag_example.py
```

Run them from any folder, as each file imports `llm_helper.py` from its own folder.

## Use a real Claude model (optional)

1. Install the SDK:

   ```bash
   pip install anthropic
   ```

2. Get an API key from the Anthropic Console and make it available in one of two ways:
   - export it in your terminal: `export ANTHROPIC_API_KEY=your_key_here`
   - or create `PythonPractice/06_AI/.env` with the line `ANTHROPIC_API_KEY=your_key_here`

The `.env` file is listed in `.gitignore`, so the key stays out of git. Never paste a key into code.

## Key ideas at a glance

- **LLM:** a model that predicts text one token at a time. Prompts control what it produces.
- **Prompt:** the instructions and context you send. Clear roles, tasks, and output formats give better answers.
- **Embedding:** a list of numbers that represents the meaning of text. Similar meanings give similar vectors.
- **RAG:** retrieve relevant chunks of your own data, add them to the prompt, and ask the model to answer from them.
- **Agent:** a loop where the model picks a tool, the tool runs, and the result guides the next step.

## Going further

The examples use simple word counts and rule-based decisions so you can see every step.
In real projects, you would typically use:

- an embedding model for vectors, and a vector database to store and search them
- a framework or the SDK's tool-use feature so the model chooses tools itself
- evaluation to check that answers are correct, not just plausible
