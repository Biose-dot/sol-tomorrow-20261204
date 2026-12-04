# Entri make.fun "SOL Tomorrow: The Sharpest Call Wins" (sol-tomorrow).
# Entri ini adalah prediksi harga SOL untuk kompetisi tersebut: satu call
# harga yang spesifik (lihat konstanta CALL di bawah), disertai thesis
# singkat di balik call itu — tren penurunan beruntun, support yang jebol,
# dan tidak adanya bounce yang bertahan — serta kondisi invalidasi yang
# jelas (call gugur bila SOL close di atas level yang disebutkan).
# Formatnya sengaja satu call tegas, bukan rentang harga, sesuai format
# kompetisi: call paling tajam yang menang.

import os

CALL = "SOL closes Dec 5 near $63.50. Three straight lower closes ($72.49 \u2192 $70.55 \u2192 $68.76) and a 30-day slide of ~27% show sellers in control after today's $62.29 low broke $67 support, with no bounce holding above $66; invalid if SOL closes above $70.87."

# Panjang teks: 249 karakter (maks 300), 2 kalimat.


# Cara program menulis output: main() membaca direktori tujuan dari
# environment variable MAKEFUN_OUTPUT_DIR (fallback ke "/output" bila
# tidak diset), membuat direktori itu bila belum ada, lalu menulis isi
# konstanta CALL persis apa adanya ke file "entry.txt" di dalamnya
# (encoding UTF-8, tanpa tambahan newline). Setelah ditulis, izin file
# dicoba diatur ke 0o644; kegagalan chmod diabaikan agar penulisan tetap
# dianggap selesai. File entry.txt inilah yang dinilai kompetisi.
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
