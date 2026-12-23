import os

ENTRY = "Gaslit. Speed test: 400 Mbps. Zoom: potato."


def main() -> None:
    # Gate: one word, then a note of at most 8 words / 100 chars, total <=180.
    word, _, note = ENTRY.partition(". ")
    assert " " not in word and word
    assert len(note.split()) <= 8, note
    assert len(note) <= 100 and 1 <= len(ENTRY) <= 180
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
