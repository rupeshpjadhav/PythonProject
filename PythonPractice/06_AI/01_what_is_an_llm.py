# What is an LLM?
# A Large Language Model (LLM) is a program that predicts the next piece of text,
# based on the text it has learned from. Chatbots such as Claude are built on LLMs.
# This file builds a tiny "language model" from scratch so you can see the core idea.
#
# The big picture:
#   - An LLM does not look up answers in a database. It generates text one token at a time.
#   - Each new token is a prediction: "given everything so far, what usually comes next?"
#   - Training means adjusting billions of numbers (parameters) so these predictions get better.
# Our toy version does the same kind of prediction with simple counting.

import random

from llm_helper import ask_llm

# -------------------------------------------------------------------
# 1. Text is split into tokens
# -------------------------------------------------------------------
# Real LLMs split text into tokens, which can be whole words, parts of words, or punctuation.
# For example, "unbelievable" might become ["un", "believ", "able"].
# A token is the unit the model reads and writes. API prices and length limits are counted in tokens.
# Here we use simple words so the idea is easy to see.
training_text = "the cat sat on the mat the cat ate the fish the dog sat on the rug"
tokens = training_text.split()          # split() with no argument breaks text at every space
print("Tokens:", tokens[:6], "...")     # [:6] shows only the first six tokens

# -------------------------------------------------------------------
# 2. Learning: record which word follows which
# -------------------------------------------------------------------
# Training, in this toy version, means counting patterns in the text.
# zip(tokens, tokens[1:]) pairs each word with the word after it: (the, cat), (cat, sat), ...
# tokens[1:] is the list without its first item, so the two lists line up one step apart.
next_words = {}                         # dictionary: word -> list of words that followed it
for current_word, following_word in zip(tokens, tokens[1:]):
    # setdefault(key, default) returns the list for this word.
    # If the word is new, it first stores an empty list. Then append() adds the following word.
    next_words.setdefault(current_word, []).append(following_word)

# "the" is followed by "cat" twice, "mat", "fish", "dog", and "rug".
# Repeated words in the list mean they are more likely to be picked.
# So "cat" has a higher probability after "the" than "rug" does.
print("Words that follow 'the':", next_words["the"])

# -------------------------------------------------------------------
# 3. Predicting: pick the next word from the learned options
# -------------------------------------------------------------------
# seed() sets the starting point of the random number generator.
# The same seed gives the same "random" choices every run, so the output is repeatable.
random.seed(7)
word = "the"                           # the starting word
generated = [word]                     # keep every word we produce in a list
for _ in range(8):                     # generate up to 8 more words
    options = next_words.get(word)     # get() returns None if the word is not in the dictionary
    if not options:                    # stop if there is no known follower for this word
        break
    word = random.choice(options)      # pick one of the likely next words
    generated.append(word)             # remember it, and it becomes the new "current" word

print("Generated text:", " ".join(generated))   # join() glues the words back together with spaces
print("A real LLM does the same job, but with billions of learned parameters and far more text.")

# Notice that the output can repeat ("the cat sat on the cat sat on the").
# Real models also repeat or drift, which is one reason their answers must be checked.

# -------------------------------------------------------------------
# 4. Asking a real model (optional)
# -------------------------------------------------------------------
# ask_llm() returns None when no API key is set, so this part is skipped safely.
reply = ask_llm("In one sentence, what is a large language model?")
if reply:
    print("\nClaude says:", reply)
else:
    print("\nSkipped the real model: no ANTHROPIC_API_KEY set. See 06_call_claude_api.py.")
