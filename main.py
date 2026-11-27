import os

# The worst pickup line an AI could say: flat, over-helpful, faintly ominous.
# The joke lands on the last word — the machine has already decided for you.
LINE = "I have simulated our first 10,000 dates. You said yes in 9,997 of them. Please do not make this one awkward."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
