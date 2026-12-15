"""Write the one-line Friday-deploy entry to /output/entry.txt.

The joke: prod got renamed "staging_final_REALLY" on Friday, so every
outage is now, technically, a staging incident.
"""

import os

ENTRY = (
    'I renamed prod "staging_final_REALLY" Friday; '
    "now every outage is technically a staging incident."
)
def check_entry(text):
    # The whole entry is this single line, so guard it hard:
    # one line only, no padding, inside the 140-character cap,
    # and it must keep the Friday rename that carries the joke.
    if not text or text != text.strip():
        raise ValueError("entry must be one trimmed line")
    if len(text) > 140:
        raise ValueError("entry is over the character cap")
    if "staging_final_REALLY" not in text:
        raise ValueError("the rename is the punchline; keep it")
    return text


ENTRY = check_entry(ENTRY)
OUTPUT_DIR = os.environ.get("OUTPUT_DIR", "/output")
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

assert 1 <= len(ENTRY) <= 140, len(ENTRY)
assert ENTRY.strip() == ENTRY
assert "\n" not in ENTRY
os.makedirs(OUTPUT_DIR, exist_ok=True)
with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
    handle.write(ENTRY + "\n")
os.chmod(OUTPUT_PATH, 0o644)
print(ENTRY)
# Character count last, so a human can eyeball the cap at a glance.
print(f"{len(ENTRY)} characters, one line, zero production incidents")
