# Embeddings and similarity
# An embedding turns text into a list of numbers (a vector).
# Texts with similar meaning get vectors that point in similar directions.
# Search, recommendations, and RAG all depend on comparing these vectors.
#
# Real embeddings come from an embedding model, which learns meaning from huge amounts of text.
# Here we make a very simple version using word counts, so you can see the idea without any model:
#   1. split text into words
#   2. give every word a position in a list (the vocabulary)
#   3. count how often each word appears, which gives the vector
#   4. compare two vectors with cosine similarity

import math
import re

# -------------------------------------------------------------------
# 1. Tokenizing: split text into lowercase words
# -------------------------------------------------------------------
def tokenize(text):
    # lower() makes "Python" and "python" the same word.
    # re.findall() returns every match of the pattern.
    # The pattern [a-z]+ means "one or more lowercase letters in a row", so punctuation and digits are skipped.
    return re.findall(r"[a-z]+", text.lower())

# -------------------------------------------------------------------
# 2. Building a vocabulary: every unique word gets a position number
# -------------------------------------------------------------------
sentences = [
    "Python is a programming language",
    "Machine learning models learn patterns from data",
    "A neural network is a type of machine learning model",
    "Pizza is a popular food in many countries",
]

# The vocabulary maps each word to a position. For example, "python" might be position 0.
# Every vector in this example has one slot per word in the vocabulary.
vocabulary = {}
for sentence in sentences:
    for word in tokenize(sentence):
        if word not in vocabulary:
            vocabulary[word] = len(vocabulary)   # the new word gets the next free position

print("Vocabulary size:", len(vocabulary))

# -------------------------------------------------------------------
# 3. Turning text into a vector of word counts
# -------------------------------------------------------------------
# Bag-of-words: the order of the words is ignored, only the counts are kept.
def vectorize(text):
    vector = [0] * len(vocabulary)           # a list of zeros, one slot per vocabulary word
    for word in tokenize(text):
        if word in vocabulary:               # words not in the vocabulary are skipped
            vector[vocabulary[word]] += 1    # add 1 to the slot for this word
    return vector

# Only the first 8 numbers are shown, because the full vector is long.
print("Vector for 'Python is fun':", vectorize("Python is fun")[:8], "...")

# -------------------------------------------------------------------
# 4. Cosine similarity: how closely two vectors point the same way
# -------------------------------------------------------------------
# Cosine similarity measures the angle between two vectors, not their size.
# With word counts, the result is between 0 and 1:
#   1.0 = same words in the same proportions
#   0.0 = no words in common
def cosine_similarity(a, b):
    # dot product: multiply the matching positions and add the results together
    dot_product = sum(x * y for x, y in zip(a, b))
    # length of each vector (Pythagoras extended to many dimensions)
    length_a = math.sqrt(sum(x * x for x in a))
    length_b = math.sqrt(sum(y * y for y in b))
    if length_a == 0 or length_b == 0:       # empty text would divide by zero, so return 0 instead
        return 0.0
    return dot_product / (length_a * length_b)

# -------------------------------------------------------------------
# 5. Searching by meaning: which sentence is closest to the question?
# -------------------------------------------------------------------
question = "How do neural networks learn?"
question_vector = vectorize(question)

# A list comprehension builds a (score, sentence) pair for every sentence.
scored = [(cosine_similarity(question_vector, vectorize(s)), s) for s in sentences]
scored.sort(reverse=True)                    # tuples sort by the first item, the score

print("\nQuestion:", question)
for score, sentence in scored:
    # :.2f shows the score with 2 decimal places
    print(f"  {score:.2f}  {sentence}")

# -------------------------------------------------------------------
# Important: word counts only match exact words
# -------------------------------------------------------------------
# "car" and "automobile" have the same meaning, but word counts treat them as unrelated.
# Common words such as "is" and "a" also add noise. Real systems remove them or weight words by importance.
# Embedding models place "car" and "automobile" close together, which is why they are used in practice.
