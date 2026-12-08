# RAG: Retrieval-Augmented Generation
# A language model only knows what it learned during training. It does not know your private notes,
# and its knowledge can be out of date. RAG fixes this by finding relevant text at question time
# and giving it to the model along with the question. The steps are:
#   1. Index:    split your documents into small chunks and convert each chunk to a vector
#   2. Retrieve: find the chunks most similar to the question
#   3. Augment:  put those chunks into the prompt as context
#   4. Generate: ask the model to answer using only that context
#
# This file shows each step with a tiny document set. Word-count vectors stand in for an embedding model.

import math
import re

from llm_helper import ask_llm

# -------------------------------------------------------------------
# Step 1: the documents, split into small chunks
# -------------------------------------------------------------------
# Imagine these are sentences from your own notes or company documents.
# Each chunk is one short, self-contained fact. Small chunks make retrieval more precise,
# because a search can match one fact instead of a whole page.
chunks = [
    "The library opens at 9 AM on weekdays and closes at 6 PM.",
    "Members can borrow up to five books at a time for two weeks.",
    "Late returns cost 20 cents per day for each book.",
    "The library is closed on public holidays.",
    "Wi-Fi in the reading room is free for all visitors.",
    "Study rooms must be booked one day in advance.",
]

# The same tokenize and vectorize approach as 03_embeddings_and_similarity.py, in compact form.
def tokenize(text):
    return re.findall(r"[a-z]+", text.lower())

# Build the vocabulary from all chunks. setdefault adds a word only the first time it appears.
vocabulary = {}
for chunk in chunks:
    for word in tokenize(chunk):
        vocabulary.setdefault(word, len(vocabulary))

def vectorize(text):
    vector = [0] * len(vocabulary)
    for word in tokenize(text):
        if word in vocabulary:
            vector[vocabulary[word]] += 1
    return vector

def cosine_similarity(a, b):
    # Measures how closely two vectors point the same way: 1 is the same, 0 is nothing in common.
    dot_product = sum(x * y for x, y in zip(a, b))
    length_a = math.sqrt(sum(x * x for x in a))
    length_b = math.sqrt(sum(y * y for y in b))
    if length_a == 0 or length_b == 0:
        return 0.0
    return dot_product / (length_a * length_b)

# The index stores each chunk together with its vector. In a real system this is a vector database.
index = [(chunk, vectorize(chunk)) for chunk in chunks]

# -------------------------------------------------------------------
# Step 2: retrieve the most relevant chunks
# -------------------------------------------------------------------
def retrieve(question, top_k=2):
    """Return the top_k chunks most similar to the question.

    top_k sets how many chunks to keep. Keeping only a few keeps the prompt short and focused.
    """
    question_vector = vectorize(question)
    # Score every chunk against the question.
    scored = [(cosine_similarity(question_vector, vector), chunk) for chunk, vector in index]
    scored.sort(reverse=True)                # highest similarity first
    # The "if score > 0" part drops chunks that share no words with the question.
    return [chunk for score, chunk in scored[:top_k] if score > 0]

# -------------------------------------------------------------------
# Step 3: build the augmented prompt
# -------------------------------------------------------------------
def build_prompt(question, context_chunks):
    # Turn the list of chunks into a bulleted list. Each chunk gets its own line starting with "- ".
    context = "\n".join(f"- {chunk}" for chunk in context_chunks)
    # The instruction tells the model to stay within the context. Without it, the model may answer from memory,
    # which can be wrong or out of date. Asking it to admit "I don't know" reduces made-up answers.
    return (
        "Answer the question using only the context below. "
        "If the answer is not in the context, say you do not know.\n\n"
        f"Context:\n{context}\n\n"
        f"Question: {question}"
    )

# -------------------------------------------------------------------
# Step 4: generate the answer
# -------------------------------------------------------------------
question = "How long can I keep a borrowed book?"
found = retrieve(question)               # step 2: retrieve

print("Question:", question)
print("\nRetrieved context:")
for chunk in found:
    print("  -", chunk)

prompt = build_prompt(question, found)   # step 3: augment
print("\nPrompt sent to the model:\n" + prompt)

answer = ask_llm(prompt)                 # step 4: generate (skipped when no API key is set)
if answer:
    print("\nAnswer:", answer)
else:
    print("\nNo API key set, so the model was not called. The retrieved context above is what it would read.")
