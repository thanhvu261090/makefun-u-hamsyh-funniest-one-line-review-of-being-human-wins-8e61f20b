"""Write the one-line review of being human to entry.txt and print it."""

import os

# Single sentence, 20 words including the closing star rating.
ENTRY = (
    "Great thumbs, faulty memory: I opened the fridge for answers, "
    "forgot the question, and left holding cheese like evidence: ★★★☆☆"
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
