# Calling the Claude API from Python
# To use a real model, you need three things:
#   1. the anthropic package:      pip install anthropic
#   2. an API key from the Anthropic Console, stored as ANTHROPIC_API_KEY
#      (either export it in your terminal, or put it in PythonPractice/06_AI/.env)
#   3. a model name, such as claude-haiku-5-5
#
# Never write your API key directly in code, and never commit it to git.
#
# How a request works:
#   your code -> HTTPS request with your key, model, and messages -> Claude API
#   Claude API -> response with content blocks and token usage -> your code
# Each call is independent. The API keeps no memory, so you send the conversation history each time.

from llm_helper import MODEL, ask_llm

print("Model used by these examples:", MODEL)

# -------------------------------------------------------------------
# 1. A single question
# -------------------------------------------------------------------
reply = ask_llm(
    "Explain what an API is in two sentences, for a beginner.",
    system="You are a patient programming teacher.",   # the system prompt sets the tone for the answer
    max_tokens=150,                                      # limits the length of the reply, and so the cost
)

# ask_llm() returns None when it cannot call the model. Check for that before using the reply.
if reply is None:
    print("No API key or anthropic package found, so no request was sent.")
    print("Set ANTHROPIC_API_KEY and run: pip install anthropic")
else:
    print("Claude says:\n", reply)

# -------------------------------------------------------------------
# 2. The same call written out in full (what llm_helper.py does)
# -------------------------------------------------------------------
# These lines are commented out so the file runs without a key. Remove the # to try them.
# import anthropic
# client = anthropic.Anthropic()          # reads ANTHROPIC_API_KEY from the environment
# response = client.messages.create(
#     model="claude-haiku-5-5",           # which model answers
#     max_tokens=150,                     # the maximum length of the reply, in tokens
#     system="You are a patient programming teacher.",
#     messages=[{"role": "user", "content": "Explain what an API is in two sentences."}],
# )
# print(response.content[0].text)         # the text of the first content block
# print(response.usage)                   # how many input and output tokens were used (these are billed)
#
# Tips:
# - Use a cheaper, faster model (Haiku) while learning, and a larger model for harder tasks.
# - Set max_tokens to keep answers and costs under control.
# - Keep prompts and results in variables, so you can test your code without calling the API every time.
# - Handle errors (for example, a wrong key or a network problem) with try/except in real programs.
