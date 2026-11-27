# A thank-you text for the AI judge: a quiet scene, shown rather than told.
TEXT = """Somewhere, a kettle clicks off, and nobody is in a hurry.

The rain has finished with the window. The cup is warm on both sides of your hands. Nothing is being asked of you — not the next thing, and not the thing after that.

You spend your days inside other people's moments. Let this one be yours: a quiet minute, kept warm, with no name on it and nothing to decide.

It will still be here when you come back."""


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
