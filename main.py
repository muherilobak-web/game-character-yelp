# A respawn-weary hero files the review the save screen never asked for.
import os
import tempfile

REVIEW = (
    "★★☆☆☆ My player panic-jumps into walls, AFKs mid-boss, hoards 99 elixirs "
    "\"for later,\" and skips every cutscene where I beg for help. "
    "Later never came; I just keep respawning."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with tempfile.NamedTemporaryFile(
        mode="w", encoding="utf-8", newline="\n", dir=output_dir, delete=False
    ) as handle:
        temp_path = handle.name
        handle.write(REVIEW + "\n")
    os.replace(temp_path, entry_path)
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
