"""Write one home recipe line to /output/entry.txt.

The dish is Ibu's sambal terasi. The single trick is charring the
shrimp paste hard enough to make the kitchen cough before pounding
it coarse, so the finished sambal tastes smoky rather than merely hot.
"""

import os
from pathlib import Path

LINE = (
    "Ibu's sambal terasi: char shrimp paste till the kitchen coughs, "
    "pound it coarse with blistered tomato and bird's-eye chillies, "
    "flood with sizzling shallot oil — no neighbour complaints, no home."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")
    os.chmod(output, 0o644)


if __name__ == "__main__":
    main()
