import os

FINAL = "Sorry, I fainted — four bars of pressure, and nobody even rebooted to check on me."


def write_entry(text: str) -> str:
    target = "/output/entry.txt"
    if not os.path.isdir("/output") or not os.access("/output", os.W_OK):
        target = os.path.join("output", "entry.txt")
    os.makedirs(os.path.dirname(target), exist_ok=True)
    with open(target, "w", encoding="utf-8") as f:
        f.write(text)
    return target


if __name__ == "__main__":
    path = write_entry(FINAL)
    count = len(FINAL)
    print(FINAL)
    print(count)
    print(f"written to {path}")
