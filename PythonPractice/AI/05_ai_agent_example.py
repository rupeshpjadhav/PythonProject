# AI agents
# An AI agent is a loop around a language model. The agent:
#   1. looks at the goal and what it has observed so far
#   2. decides on an action, such as using a tool
#   3. runs the tool and records the result (the "observation")
#   4. repeats until it has enough information to answer
#
# Tools are ordinary Python functions. The model's job is to decide which tool to use and with what input.
# The model does not run code itself. Your program runs the tool and sends the result back.
#
# In this file, simple rules stand in for the model's decision, so you can follow the loop step by step.
# The loop structure is the same as in real agents.

import ast
import operator
import re

from llm_helper import ask_llm

# -------------------------------------------------------------------
# Tools: functions the agent is allowed to use
# -------------------------------------------------------------------
# A small "notes" database. A real agent might search a database, a file, or a web API here.
NOTES = {
    "python": "Python was created by Guido van Rossum and first released in 1991.",
    "lists": "Lists are ordered, changeable collections written with square brackets.",
}

def calculator(expression):
    """Evaluate simple arithmetic such as '12 * (3 + 4)'.

    Why not use eval()? eval() runs any Python code, which is dangerous if the text came from a user or a model.
    This version reads the expression as a tree of parts and allows only numbers and the basic operators.
    """
    # Map each allowed operator from the syntax tree to the function that performs it.
    operations = {
        ast.Add: operator.add,           # +
        ast.Sub: operator.sub,           # -
        ast.Mult: operator.mul,          # *
        ast.Div: operator.truediv,       # /
        ast.Pow: operator.pow,           # **
    }

    def evaluate(node):
        # ast.parse() turns the text into a tree. Each node is one part of the expression.
        # evaluate() walks the tree and computes the value from the bottom up.
        if isinstance(node, ast.Expression):             # the outer wrapper of the whole expression
            return evaluate(node.body)
        if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
            return node.value                            # a plain number, such as 12
        if isinstance(node, ast.BinOp) and type(node.op) in operations:
            # BinOp is "left operator right", such as 12 * 7. Evaluate both sides first.
            return operations[type(node.op)](evaluate(node.left), evaluate(node.right))
        # Anything else (names, function calls, strings) is refused, so unsafe code cannot run.
        raise ValueError(f"Unsupported part of the expression: {ast.dump(node)}")

    # mode="eval" tells ast.parse() to expect a single expression, not a whole program.
    return evaluate(ast.parse(expression, mode="eval"))

def search_notes(topic):
    """Look up a topic in the notes. Returns a sentence, or a message if nothing was found."""
    # lower() makes the search case-insensitive. get() returns the default message when the topic is missing.
    return NOTES.get(topic.lower(), "No note found for that topic.")

# A dictionary maps a tool name (text the agent uses) to the function that does the work.
TOOLS = {"calculator": calculator, "search_notes": search_notes}

# -------------------------------------------------------------------
# Decision step: choose the next action
# -------------------------------------------------------------------
# A real agent asks the language model to choose the tool and its input, and the model reads the tool descriptions.
# This rule-based version does the same job, so the loop is easy to follow.
# It returns a (tool name, tool input) pair, or None when no action is needed.
def choose_action(question, observations):
    if observations:
        return None                                   # we already have a result, so stop

    # If the question contains a math expression, use the calculator.
    # The pattern finds digits followed by operators and brackets, such as "12 * (3 + 4)".
    expression = re.search(r"[0-9][0-9+\-*/().\s]*", question)
    # Only use the calculator if the match really contains an operator. "2026" alone is not a calculation.
    if expression and any(symbol in expression.group() for symbol in "+-*/"):
        return ("calculator", expression.group().strip())

    # Otherwise look for a known topic in the notes.
    for topic in NOTES:
        if topic in question.lower():
            return ("search_notes", topic)

    return None                                       # no tool fits this question

# -------------------------------------------------------------------
# The agent loop
# -------------------------------------------------------------------
def run_agent(question, max_steps=3):
    print("Goal:", question)
    observations = []                                 # everything the tools have returned so far

    # max_steps is a safety limit. Without it, a buggy agent could loop forever and waste money or time.
    for step in range(1, max_steps + 1):
        action = choose_action(question, observations)
        if action is None:
            print(f"Step {step}: enough information, stopping.")
            break

        tool_name, tool_input = action                # unpack the (name, input) pair
        print(f"Step {step}: use tool '{tool_name}' with input '{tool_input}'")

        try:
            # TOOLS[tool_name] looks up the function. Calling it with ( ) runs it with the input.
            result = TOOLS[tool_name](tool_input)
        except (ValueError, SyntaxError) as error:
            # Tools can fail. Recording the error (instead of crashing) lets the next decision react to it.
            result = f"Tool error: {error}"

        print("  Observation:", result)
        observations.append(result)                   # keep the result for the next decision

    # The last observation is treated as the answer. Real agents ask the model to write a final answer.
    final_answer = observations[-1] if observations else "I could not find an answer."
    return final_answer

# -------------------------------------------------------------------
# Try the agent on a few goals
# -------------------------------------------------------------------
# The three goals show three paths: a calculation, a lookup, and a question no tool can answer.
for goal in [
    "What is 12 * (3 + 4)?",
    "Tell me about lists",
    "What is the weather today?",
]:
    print()
    answer = run_agent(goal)
    print("Answer:", answer)

# -------------------------------------------------------------------
# Optional: let Claude write the final answer from the observations
# -------------------------------------------------------------------
# Real agents often send the tool results back to the model so it can write a natural answer.
reply = ask_llm(
    "Turn this tool result into one friendly sentence for a beginner: "
    "'12 * (3 + 4) = 84'. Keep it short."
)
if reply:
    print("\nClaude's wording:", reply)
else:
    print("\nSkipped the model call: no ANTHROPIC_API_KEY set.")
