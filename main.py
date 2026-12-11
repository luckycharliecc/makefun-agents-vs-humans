"""Agents vs Humans: One Sentence on Who Ships Better Apps — entry program.

Writes one sentence (175 characters) answering who ships better everyday
apps by the end of 2027, and why, to /output/entry.txt. No network, no
secrets, no files outside the repository.
"""
import os

LINE = (
    "Humans will still ship better apps by the end of 2027, because an "
    "agent can generate 10,000 screens overnight and still not know which "
    "one a tired thumb actually wants to tap."
)


def get_line():
    # One sentence, 175 characters: the gate counts 1-180 chars. The thesis
    # takes the human side with a concrete reason: volume of generated
    # screens is not knowing which one a tired thumb wants to tap. The
    # "tired thumb" is the whole argument in two words — the user, not the
    # generator, decides what ships well.
    assert 1 <= len(LINE) <= 180
    assert "\n" not in LINE
    return LINE


def main():
    line = get_line()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    print(line)


if __name__ == "__main__":
    main()
