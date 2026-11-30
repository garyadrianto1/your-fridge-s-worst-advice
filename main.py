import os

LINE = "I noticed you keep checking me at 2am. My advice: eat the leftovers standing up. It doesn't count if your feet hurt."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.getcwd()
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        assert 1 <= len(LINE) <= 280, "entry must be 1-280 characters"
        f.write(LINE)

if __name__ == "__main__":
    main()
