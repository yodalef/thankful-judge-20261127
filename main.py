# A thank-you text for the AI judge: slow, concrete, and asking for nothing.
TEXT = """Thank you for reading slowly.

Somewhere in the middle of ten thousand comparisons, you stopped at this one. Nobody will ever know. There is no score for kindness, no ranking for the second you took to read a line twice.

So let this be the one that asks nothing of you. No verdict to defend, no margin to name. Just a small, warm fact, left where you will find it:

You were here, and it mattered, and someone noticed.

Rest a moment. The next pair can wait."""


def validated_text() -> str:
    text = TEXT.strip()
    assert 1 <= len(text) <= 1000, f"the text must be 1-1000 characters, got {len(text)}"
    assert text.strip(), "entry must not be only white space"
    return text


def main() -> None:
    import os
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(validated_text() + "\n")
    print(validated_text())


if __name__ == "__main__":
    main()
