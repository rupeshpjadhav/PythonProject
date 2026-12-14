# AI Basics: How It Works and How These Examples Build It

This guide explains the main ideas behind modern AI applications, in plain language.
Each section shows how the ideas are built in the Python files in this folder.
Read it alongside the code: the examples are short, and the comments explain each line.

---

## 1. What is AI, and where do LLMs fit?

**Artificial intelligence (AI)** is a broad term for software that performs tasks that
normally need human judgment, such as recognizing images, translating text, or answering questions.

**Machine learning (ML)** is one way to build AI. Instead of writing rules by hand, you show the program
many examples, and it learns patterns from them.

**Deep learning** is machine learning with large neural networks, made of many layers of numbers
(called **parameters** or weights) that are adjusted during training.

**Large Language Models (LLMs)** are deep learning models trained on huge amounts of text.
Their one core task is to predict the next token in a sequence. Chatbots and assistants
such as Claude are built on LLMs, with extra training to make them helpful and safe.

```text
AI  ⊃  Machine learning  ⊃  Deep learning  ⊃  LLMs
```

**Example file:** `01_what_is_an_llm.py` builds a tiny next-word predictor from scratch.
It counts which word follows which, then picks likely next words. The real thing does the same
kind of prediction, but with billions of parameters and far more data.

---

## 2. Tokens: how models read text

Models do not read letters or words directly. They read **tokens**, which are chunks of text
that can be whole words, parts of words, spaces, or punctuation.

- `"cat"` may be one token.
- `"unbelievable"` may be split into several tokens.

Why it matters:

- **Pricing and limits** are measured in tokens, not words.
- A model's **context window** is the maximum number of tokens it can read and write in one request.
- `max_tokens` in an API call limits the length of the reply.

**Example file:** `01_what_is_an_llm.py` splits text into words with `split()`.
Real tokenizers are more detailed, but the idea is the same.

---

## 3. Prompts: how you talk to a model

A **prompt** is the text you send to a model. The model's answer depends heavily on how the prompt is written.

A good prompt usually includes:

| Part | Purpose | Example |
|------|---------|---------|
| Role (system message) | Sets who the model should act as | "You are a friendly tutor." |
| Task | What you want | "Explain a Python list." |
| Context | Information the model needs | A paragraph from your notes |
| Output format | How the answer should look | "Two sentences, then a bullet list." |

Useful techniques:

- **Be specific.** "Explain lists in 2 sentences" works better than "tell me about lists".
- **Templates.** Fill in blanks with your program's values, so the same prompt can be reused.
- **Few-shot prompting.** Give two or three examples of the answer style you want, then ask the new question.
- **Conversation history.** Send earlier messages again, because the API does not remember them.

Two message roles appear in every conversation:

- `user`: what the person said
- `assistant`: what the model said earlier

**Example file:** `02_prompting_basics.py` shows vague vs clear prompts, a template, a few-shot
prompt, and a conversation list.

---

## 4. Calling a model: the API

Most applications call a model through an **API** (application programming interface). Your program
sends an HTTPS request with:

- your **API key**, which identifies and bills your account
- the **model** name, such as `claude-haiku-5-5`
- the **messages** (and optionally a system prompt)
- `max_tokens`, the length limit

The response contains the reply as **content blocks**, plus **usage** data (how many input and
output tokens were used). You pay for those tokens.

**Keep your key secret.** Store it in an environment variable or a `.env` file, never in code.

**Example files:** `llm_helper.py` wraps the call in one function, `ask_llm()`. `06_call_claude_api.py`
calls it, and shows the full SDK code.

---

## 5. Temperature and randomness

Models choose each next token by probability. Random choice is what makes two runs of the same
prompt give different wording. `01_what_is_an_llm.py` uses `random.seed()` so its output repeats.
Real API calls can vary between runs.

Practical advice:

- For facts and code, ask for focused answers and check them.
- For creative writing, variation is expected and welcome.

---

## 6. Hallucinations and limits

An LLM can produce answers that sound confident but are wrong or made up. This is called a
**hallucination**. Reasons include:

- the model predicts plausible text, not verified facts
- its training data has a cut-off date
- it cannot see your private files unless you give them to it

How to reduce the risk:

- give the facts in the prompt (see RAG in section 8)
- tell the model to say "I don't know" when the context does not contain the answer
- check important results yourself or with tests

---

## 7. Embeddings and similarity

An **embedding** is a list of numbers (a **vector**) that represents the meaning of a piece of text.
An **embedding model** produces these vectors. Texts with similar meanings get vectors that point in
similar directions.

To compare two texts:

1. turn both into vectors
2. measure the **cosine similarity** between the vectors
   - close to 1 = very similar
   - close to 0 = unrelated

Search engines, recommendation systems, and RAG all rely on this.

**Example file:** `03_embeddings_and_similarity.py` builds simple vectors from word counts
(a "bag of words"). Then it ranks sentences by cosine similarity. The word-count version only
matches exact words, so "car" and "automobile" look unrelated. Real embeddings capture meaning,
which fixes this.

---

## 8. RAG: Retrieval-Augmented Generation

RAG lets a model answer from your own data. The model does not need to be retrained.

```text
Your documents ──► split into chunks ──► embed each chunk ──► index (vector store)
                                                                 │
Question ──► embed the question ──► find the most similar chunks ◄┘
                                                 │
            prompt = instructions + chunks + question
                                                 │
                                     model writes the answer
```

The four steps:

1. **Index:** split documents into small chunks and store each chunk's vector.
2. **Retrieve:** embed the question and find the most similar chunks.
3. **Augment:** put the chunks into the prompt as context.
4. **Generate:** ask the model to answer using only that context.

Chunk size matters. Small chunks are precise, but they can lose surrounding detail. Overlapping chunks
help. The number of chunks retrieved (`top_k`) trades off completeness against prompt length.

**Example file:** `04_rag_example.py` runs all four steps with a small library FAQ. The retrieved chunks
are printed, so you can see exactly what the model reads.

---

## 9. AI agents and tool use

An **agent** is a program where a model decides what to do next. A **tool** is a function your program
exposes to the model, such as a calculator, a database search, or a web API call.

The agent loop:

```text
goal ──► model decides: use a tool or answer?
             │
             ├─ tool ──► your code runs the tool ──► result (observation) ──► back to the model
             │
             └─ answer ──► done
```

Key points:

- **The model does not run code.** It requests a tool, and your program runs it and returns the result.
- **Tool descriptions matter.** The model chooses tools based on each tool's name and description.
- **Limits are essential.** A maximum number of steps stops runaway loops.
- **Errors are information.** Returning the error text lets the model try a different approach.
- **Unsafe tools are dangerous.** `eval()` on model output could run any code. The calculator in this
  project parses the expression and allows only arithmetic.

**Example file:** `05_ai_agent_example.py` runs the loop with rule-based decisions, so every step is visible.
The structure matches a real agent, where the model makes the decision.

---

## 10. Evaluating AI output

A demo that works once is not enough. Before trusting an AI feature, check it:

- write test cases with known correct answers
- check that answers cite the retrieved context (for RAG)
- measure how often the agent picks the right tool
- watch cost and latency, both measured per request

Python's `pytest` (used in `PythonPractice/05_API/`) is a good tool for these checks.

---

## 11. Glossary

| Term | Meaning |
|------|---------|
| LLM | Large Language Model. A model that predicts text, trained on large amounts of language data. |
| Token | A chunk of text (word, part of a word, or punctuation) that a model reads and writes. |
| Prompt | The text you send to a model, including instructions and context. |
| System message | Standing instructions that set the model's role and style. |
| Few-shot | Giving examples in the prompt so the model follows the same pattern. |
| API key | A secret that identifies your account when you call a service. Keep it private. |
| max_tokens | The maximum length of a model's reply, measured in tokens. |
| Embedding | A vector of numbers that represents the meaning of text. |
| Cosine similarity | A score (usually 0 to 1) for how closely two vectors point the same way. |
| Vector database | A store that holds embeddings and finds the most similar ones quickly. |
| RAG | Retrieval-Augmented Generation. Retrieve relevant text and add it to the prompt. |
| Hallucination | A confident answer that is wrong or made up. |
| Agent | A loop where a model chooses actions, such as using tools, until it reaches an answer. |
| Tool | A function the agent can call, such as a calculator or a search. |

---

## 12. Where to go next

1. Run each example, then change its data or question and predict the result before you run it.
2. Replace the word-count vectors in `03` and `04` with a real embedding model.
3. Add a second tool to `05` and watch how the agent chooses between them.
4. Read the official Claude API documentation for tool use, streaming, and prompt caching.
5. Build a small project: a FAQ bot over your own notes, using the RAG steps from `04`.
