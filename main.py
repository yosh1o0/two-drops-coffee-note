import os

LINE = (
    "Thanks for leaving two drops \u2014 not enough to drink, just enough "
    "to make brewing a fresh pot a group decision nobody wants to chair."
)


def main():
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
