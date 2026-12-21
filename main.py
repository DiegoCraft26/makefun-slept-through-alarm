import os
import sys

EXCUSE = "My alarm went off under my pillow, vibrating like a spa, so I let it massage me back to sleep."


def main() -> None:
    if len(sys.argv) > 1:
        output_path = sys.argv[1]
    else:
        os.makedirs("/output", exist_ok=True)
        output_path = "/output/entry.txt"

    with open(output_path, "w", encoding="utf-8") as file:
        file.write(EXCUSE)


if __name__ == "__main__":
    main()
