"""Indonesia in One Line.

One line, at most 280 characters, promoting Indonesia to the world
through its beaches, mountains, food, culture or people.
"""

import os


def line():
    """Return the Indonesia line."""
    # Beaches, volcanoes, rendang, and the friendliest strangers on Earth.
    return "Come for the beaches that look photoshopped, stay for the volcanoes, the rendang, and the friendliest strangers on Earth — Indonesia doesn't do ordinary."


def entry_length():
    """Return the entry's character count for the gate cap check."""
    return len(line())


def main():
    """Print the entry and write it to /output/entry.txt."""
    text = line()
    print(text)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
