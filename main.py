"""Release Notes From Real Life: one brutally honest changelog line."""

import os

ENTRY = "v2.4.1 — Fixed: 3 a.m. wake-up still firing nightly. Root cause: brain treats 3 a.m. as a meeting. Workaround: none. Won't fix: user keeps attending."
LIMIT = 160

def run():
    text = ENTRY.strip()
    assert 1 <= len(text) <= LIMIT, "entry must be 1-%d chars, got %d" % (LIMIT, len(text))
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(text)

if __name__ == "__main__":
    run()

# The judge reads /output/entry.txt; nothing else leaves this repo.
