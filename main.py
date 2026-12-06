"""Write the codebase roast line to /output/entry.txt.

The file must hold exactly the line: 1-180 characters, no trailing
newline, so the entry passes the gate as written. The roast names
three specific flaws — 47 TODOs, zero tests, and the
doStuffFinal_v2_REAL function — so it reads like someone who has
actually opened the repo at 2am.
"""

import os

LINE = "My codebase has 47 TODOs, zero tests, and a function called doStuffFinal_v2_REAL — and it's been in production for two years."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
