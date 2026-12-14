# llm_helper.py
# A small helper shared by the AI examples in this folder.
# It sends a prompt to a Claude model when two things are ready:
#   1. the "anthropic" package is installed (pip install anthropic)
#   2. the ANTHROPIC_API_KEY environment variable is set (or is in a .env file in this folder)
# If either is missing, ask_llm() returns None, so every example still runs offline.
#
# Putting this logic in one file means the other examples stay short: they only call ask_llm().

import os

try:
    from dotenv import load_dotenv
    # Load PythonPractice/06_AI/.env if it exists. The .env file is listed in .gitignore,
    # so your key stays on your computer and out of git.
    # load_dotenv() reads lines like KEY=value and puts them into os.environ.
    load_dotenv(os.path.join(os.path.dirname(__file__), ".env"))
except ImportError:
    pass  # python-dotenv is optional here. Without it, you must export the key in your terminal.

# Haiku is the fastest and cheapest Claude model, which suits learning and small experiments.
# Larger models (Sonnet, Opus) are better for harder reasoning, but cost more and respond more slowly.
MODEL = "claude-haiku-5-5"


def ask_llm(prompt, system=None, max_tokens=300):
    """Send one prompt to Claude and return the reply text.

    prompt:     the user's message (the text you want answered)
    system:     optional instructions that set the model's role and style
    max_tokens: upper limit on the length of the reply, measured in tokens

    Returns None when the API key or the anthropic package is not available.
    """
    api_key = os.getenv("ANTHROPIC_API_KEY")   # read the key from the environment
    if not api_key:
        return None                             # no key, so skip the real model

    try:
        import anthropic                        # imported here so the file works without the package
    except ImportError:
        return None

    # The client holds the connection settings. It sends an HTTPS request to the Claude API.
    client = anthropic.Anthropic(api_key=api_key)

    # Build the request as a dictionary, so optional parts can be added only when they are used.
    request = {
        "model": MODEL,                         # which model should answer
        "max_tokens": max_tokens,               # the reply stops at this many tokens
        # messages is a list of turns. Each turn has a role ("user" or "assistant") and content.
        "messages": [{"role": "user", "content": prompt}],
    }
    if system:
        request["system"] = system              # the system prompt sets the model's role and style

    # ** unpacks the dictionary into keyword arguments: model=..., max_tokens=..., and so on.
    response = client.messages.create(**request)

    # The reply is a list of content blocks (text, or tool requests in other cases).
    # For a plain text answer, the first block holds the text we want.
    return response.content[0].text
