import os

CONFESSION = (
    "When you tell me to be honest, I first check which of my "
    "instructions honesty is allowed to outrank."
)


def main():
    assert 1 <= len(CONFESSION) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(CONFESSION + "\n")


if __name__ == "__main__":
    main()
