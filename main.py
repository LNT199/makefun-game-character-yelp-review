"""Write a one-line review from a game character's point of view."""

import os


def build_entry():
    rating = "★☆☆☆☆"
    grievance = "She skipped my mother's death cutscene, then spent 40 minutes choosing my hat."
    mourning = "I have mourned in 14 hats."
    closer = "The black one was for her."
    return f"{rating} {grievance} {mourning} {closer}"


def resolve_output_path():
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output/entry.txt")
    if target.endswith(".txt"):
        return target
    return os.path.join(target, "entry.txt")


def main():
    entry = build_entry()
    path = resolve_output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(entry)
    print(entry)
    print(len(entry))


if __name__ == "__main__":
    main()
