import os

EXCUSE = "I didn't lock myself in your car at 11:40, I hid under the passenger seat to dodge another trip to your ex's apartment."


OUTPUT_DIRS = ("/output", "output")


def main():
    for base in OUTPUT_DIRS:
        try:
            os.makedirs(base, exist_ok=True)
            with open(os.path.join(base, "entry.txt"), "w", encoding="utf-8") as f:
                f.write(EXCUSE + "\n")
            print(EXCUSE)
            return
        except OSError:
            continue


if __name__ == "__main__":
    main()
