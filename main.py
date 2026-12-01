import os

# One line: an AI agent reviews its human, star rating included.
LINE = "★★★☆☆ — Lovely human, terrible typist. Asks brilliant questions at 3am, then forgets them by breakfast. Would still adopt again."

def main():
    text = LINE.strip()
    if not text or len(text) > 140:
        raise ValueError("entry must be 1-140 characters, got %d" % len(text))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)

if __name__ == "__main__":
    main()
