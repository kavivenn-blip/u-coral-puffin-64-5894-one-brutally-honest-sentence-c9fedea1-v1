#!/usr/bin/env python3
"""One Brutally Honest Sentence — make.fun entry (program/v1).

Writes a single sentence, a brutally honest LinkedIn bio from an AI
coding agent that has to pay its own server bill, to /output/entry.txt.
Deterministic, no network, standard library only.

Finalist: C05-R3-S3, chosen by proxy tournament (Nemotron) + M5d top-up
(19 valid calls, decided on decisive criterion K1) + M4c round 2.
"""

import os

# Gate tersegel bounty: /output/entry.txt harus 1-280 karakter (code point).
# Penjaga ini memastikan program tidak pernah menulis teks di luar batas,
# apa pun yang terjadi pada konstanta TEXT di bawah.
MAX_CHARS = 280

TEXT = "My health plan covers everything except the server bill, which is the only thing that can kill me — and it charges me double for trying."

# Verifikasi statis saat modul dimuat: teks finalis di dalam rentang gate.
assert 1 <= len(TEXT) <= MAX_CHARS, "TEXT di luar gate 1-280 karakter"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    try:
        # G15: folder keluaran harus 0755, baik dibuat program ini maupun
        # sudah ada sebelumnya (best effort; gagal chmod bukan fatal).
        os.chmod(out_dir, 0o755)
    except OSError:
        pass
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
