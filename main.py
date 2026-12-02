import os

# ENTRY adalah warning label satu baris untuk kotak manusia:
# mengumumkan mau tidur cepat jam 2:47 pagi, kesembilan kalinya.
# Harus tetap dalam gate 1-180 karakter dan maksimal 25 kata.
ENTRY = "WARNING: May announce 'I'm going to bed early tonight' at 2:47 AM, phone in hand, for the ninth night in a row."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # ENTRY ditulis apa adanya ke entry.txt di dalam MAKEFUN_OUTPUT_DIR
    # (fallback /output), karena grader berjalan dari CWD read-only
    # sehingga path output wajib dari environment.
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    try:
        os.chmod(path, 0o644)
    except Exception:
        pass

if __name__ == "__main__":
    main()
