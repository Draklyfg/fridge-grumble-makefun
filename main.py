import os

ENTRY = "It is 2 a.m., and I am still holding your 11-day-old soup, three open yogurts, and a lemon you call 'for later.'"


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
