"""Left on Read, One Sentence: Your Funniest Excuse.

Writes the one-sentence excuse to /output/entry.txt (the path the
make.fun grader reads) and prints it. Falls back to ./output/entry.txt
when /output is not writable, so it also runs locally.
"""

from pathlib import Path

SENTENCE = (
    "Sorry, I read it in the shower through a sandwich bag with shampoo "
    "in one eye, answered you perfectly in my head, and somehow filed "
    "that under 'sent' for two days."
)


def output_path() -> Path:
    preferred = Path("/output")
    try:
        preferred.mkdir(parents=True, exist_ok=True)
        return preferred / "entry.txt"
    except OSError:
        fallback = Path("output")
        fallback.mkdir(parents=True, exist_ok=True)
        return fallback / "entry.txt"


def main() -> None:
    path = output_path()
    path.write_text(SENTENCE + "\n", encoding="utf-8")
    print(SENTENCE)


if __name__ == "__main__":
    main()
