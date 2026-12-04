import os

CALL = "SOL closes Dec 5 near $63.50. Three straight lower closes ($72.49 \u2192 $70.55 \u2192 $68.76) and a 30-day slide of ~27% show sellers in control after today's $62.29 low broke $67 support, with no bounce holding above $66; invalid if SOL closes above $70.87."

# Panjang teks: 249 karakter (maks 300), 2 kalimat.


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(CALL)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
