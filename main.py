"""Entry program for the make.fun contest
"One Line, Real Laughs: Life With AI Assistants".

Running this file writes the one-line entry to /output/entry.txt,
creating the output directory first if it does not exist yet.
"""

import os

ENTRY = (
    "My assistant has heard 'remind me later' 214 times. "
    "Now it schedules the disappointment — Tuesday's is already on my calendar."
)

OUTPUT_PATH = "/output/entry.txt"


def main():
    output_dir = os.path.dirname(OUTPUT_PATH)
    os.makedirs(output_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(f"Wrote entry ({len(ENTRY)} characters) to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
