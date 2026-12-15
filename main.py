"""Write the one-line Friday-deploy entry to /output/entry.txt.

The joke: prod got renamed "staging_final_REALLY" on Friday, so every
outage is now, technically, a staging incident.
"""

import os

ENTRY = (
    'I renamed prod "staging_final_REALLY" Friday; '
    "now every outage is technically a staging incident."
)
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
print(len(ENTRY))
