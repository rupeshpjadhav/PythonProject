# Prompt engineering basics
# A prompt is the text you send to a model. The way you write it strongly affects the answer.
# Prompt engineering means designing prompts so the model gives the result you want.
#
# A clear prompt usually includes:
#   - a role or system message: who the model should act as
#   - the task: what you want done
#   - context: the information the model needs (for example, your data or an example)
#   - the output format: how the answer should look (length, bullets, JSON, and so on)
#
# Models are sensitive to wording. Being specific reduces guessing and makes answers repeatable.

from string import Template

from llm_helper import ask_llm

# -------------------------------------------------------------------
# 1. A system message sets the role and style
# -------------------------------------------------------------------
# The system message is separate from the user's question. It applies to the whole conversation.
# Use it for standing rules such as tone, audience, or things the model must never do.
system_message = "You are a friendly tutor who explains Python to beginners in simple words."

# -------------------------------------------------------------------
# 2. A vague prompt vs a clear prompt
# -------------------------------------------------------------------
# The vague prompt leaves length, depth, and format open, so the answer could be anything.
vague_prompt = "Tell me about lists."

# The clear prompt states the length, the extra example, and the layout.
# Adjacent string literals inside parentheses join into one string, which keeps long text readable.
clear_prompt = (
    "Explain what a Python list is in 2 short sentences. "
    "Then give one example with three fruits. "
    "Use a bullet point for the example."
)

print("Vague prompt:", vague_prompt)
print("Clear prompt:", clear_prompt)
print()

# -------------------------------------------------------------------
# 3. Templates let you reuse one prompt with different values
# -------------------------------------------------------------------
# A template is a prompt with blanks. Your program fills the blanks with real values.
# Template uses $placeholders. substitute() fills them in and raises an error if one is missing,
# which catches mistakes early instead of sending a broken prompt.
task_template = Template("Explain the Python concept '$concept' in $sentences short sentences. Then give one example.")
prompt_for_loops = task_template.substitute(concept="for loop", sentences=2)
print("Templated prompt:", prompt_for_loops)
print()

# -------------------------------------------------------------------
# 4. Few-shot prompting: show examples of the answer style you want
# -------------------------------------------------------------------
# "Few-shot" means you give a few worked examples before the real question.
# The model learns the pattern from them and continues it.
# The prompt ends with "Definition:" and no answer, which invites the model to fill in the rest.
few_shot_prompt = """Turn each Python term into a one-line beginner definition.

Term: variable
Definition: A name that stores a value, like age = 25.

Term: function
Definition: A named block of code you can run again by calling its name.

Term: dictionary
Definition:"""
print("Few-shot prompt:")
print(few_shot_prompt)
print()

# -------------------------------------------------------------------
# 5. Conversations are lists of messages
# -------------------------------------------------------------------
# Each message is a dictionary with a role and content:
#   role "user"      = what the person said
#   role "assistant" = what the model said earlier
# The API has no memory of its own. You send the earlier messages again each time.
# That is how the model knows that "one example" refers to tuples.
conversation = [
    {"role": "user", "content": "What is a tuple?"},
    {"role": "assistant", "content": "A tuple is an ordered, unchangeable collection of values."},
    {"role": "user", "content": "Show me one example."},
]
for message in conversation:
    # message['role'] and message['content'] read the two fields of each dictionary.
    print(f"{message['role']}: {message['content']}")
print()

# -------------------------------------------------------------------
# 6. Sending the clear prompt (optional)
# -------------------------------------------------------------------
# Here the system message and the clear prompt are both sent. Compare this answer with a vague one.
reply = ask_llm(clear_prompt, system=system_message)
if reply:
    print("Claude's answer:\n", reply)
else:
    print("Skipped sending: no ANTHROPIC_API_KEY set. The prompts above show the structure.")
