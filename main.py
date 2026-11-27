"""The Word You'd Delete From the Dictionary: writes one word to /output/entry.txt."""
import os

WORD = "Unfortunately"


def check_gate(text: str) -> None:
    # The gate: UTF-8 text of 1 to 77 characters, not only white space.
    # The judge brief also wants exactly one word, nothing added around it.
    assert 1 <= len(text) <= 77, "entry must be 1 to 77 characters"
    assert text.strip() == text and text, "no surrounding white space"
    assert len(text.split()) == 1 and text.isalpha(), "exactly one word"
    text.encode("utf-8")


def main() -> None:
    check_gate(WORD)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
