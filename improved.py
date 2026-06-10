"""(2) Improved prompting -- STUDENT VERSION.

Run with:
    uv run main.py --method improved
"""

import json

from naive import SYSTEM

def _dumps(obj):  # you may use this to check JSON validity.
    return json.dumps(obj, ensure_ascii=False)


# TODO modify the instruction to achieve high accuracy.
INSTRUCTION = "Extract the following information from the announcement and give it as JSON: when, where, items, task, teacher."


def build_messages(text):
    return [
        {"role": "system", "content": SYSTEM},
        {
            "role": "user",
            "content": INSTRUCTION + "\n\n" + text,
        },
    ]

def run(text, runner, max_new_tokens=256):
    return runner.chat(build_messages(text), max_new_tokens=max_new_tokens)
