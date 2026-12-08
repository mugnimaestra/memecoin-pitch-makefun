from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

PITCH = (
    "Subtotal ($PLUS) is the only $1 stablecoin guaranteed to hit $38.40 "
    "at checkout via mandatory convenience, service, and fee-processing fees."
)


def main() -> None:
    text = PITCH.strip()
    if not (1 <= len(text) <= 160):
        raise ValueError(f"Pitch length out of range: {len(text)}")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
