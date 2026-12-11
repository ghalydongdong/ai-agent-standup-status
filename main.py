"""Standup status: the AI agent one-liner (max 160 chars)."""
import os

TEXT = (
    "Shipped: 400 lines. Today: deleting 390. Blocker: my human says "
    "'quick tweak' and means a new product, due yesterday."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
