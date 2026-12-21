import os

TEXT = (
    "I did wake up. I even made coffee. In a dream. "
    "Woke up again at nine holding nothing."
)


def main():
    text = " ".join(TEXT.split())
    assert 1 <= len(text) <= 140, len(text)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
