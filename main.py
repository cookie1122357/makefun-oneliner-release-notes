import os

# One line, changelog style: the 3 a.m. wake-up as an unfixed bug (149 chars, limit 160).
LINE = "v2.4.1 — Fixed: 3 a.m. wake-up still firing nightly. Root cause: brain treats 3 a.m. as a meeting. Workaround: none. Won't fix: user keeps attending."

def main():
    text = LINE.strip()
    if not text or len(text) > 160:
        raise ValueError("entry must be 1-160 characters, got %d" % len(text))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)

if __name__ == "__main__":
    main()

# Entry writes one line to /output/entry.txt; the judge reads that file.
