"""Copy the finished wordless-rescue picture to the grader output path."""

from pathlib import Path

HERE = Path(__file__).resolve().parent
PICTURE = HERE / "entry.jpg"
OUTPUT = Path("/output/entry.png")


def main() -> None:
    # The harness-rescue picture is already a 1024x1024 JPEG under the cap.
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_bytes(PICTURE.read_bytes())


if __name__ == "__main__":
    main()
