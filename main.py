"""Annual performance review filed by a neglected houseplant."""

import os

LINE = (
    "Annual review: exceeds expectations in acquiring plants; needs improvement "
    "in watering, light, and noticing my three yellow leaves. After a 14-day "
    "absence, final rating: compost-adjacent."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
    except OSError:
        pass
    try:
        with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
