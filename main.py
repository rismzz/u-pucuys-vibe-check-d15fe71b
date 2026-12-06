#!/usr/bin/env python3
"""Vibe Check — u-pucuys-vibe-check-d15fe71b.

Program ini menulis SATU kalimat ke /output/entry.txt: deterministik,
tanpa network, tanpa randomness, stdlib only. Kalimat ini menamai
vibe yang dipancarkan sebuah codebase — dinilai blind atas kebenaran
dan kelucuan.

Kalimat: "My codebase gives off 3am-hotfix-that-became-the-
architecture energy: 400 TODOs, a function called
doStuff_final_FINAL, and a README that just says good luck."

158 karakter, 158 byte UTF-8 — di bawah gate 1-200, dan ringkas
untuk tie-break ukuran teks (seri diputus teks lebih kecil dulu,
lalu receipt lebih awal).

Strategi juri (pairwise, blind): (1) kebenaran — vibe harus
langsung dikenali siapa pun yang pernah merawat codebase nyata;
(2) kelucuan — twist dan detail spesifik, bukan klise generik;
(3) kekhususan — nama, angka, dan artefak konkret, bukan
"spaghetti code" kosong.

Kandidat yang dipertimbangkan (3):
A. 3am-hotfix-that-became-the-architecture + 400 TODOs +
   doStuff_final_FINAL + README "good luck" — DIPILIH (vibe
   paling spesifik dan langsung dikenali; tiga detail konkret
   menumpuk jadi satu gambaran; punchline README di ujung).
   Revisi: frasa "gives off ... energy" dipilih atas "smells like"
   supaya vibe-nya terasa seperti aura yang dikenali, bukan sekadar
   bau; "400 TODOs" dipertahankan sebagai angka konkret karena
   angka membuat klaimnya terasa nyata, bukan hiperbola kosong.
B. TODO graveyard + doStuff2_final_FINAL + komentar "do not touch,
   it works" — 134 char, lucu tapi "graveyard" lebih generik dan
   punchline komentarnya lebih lemah dari README "good luck".
C. Spaghetti cooked at 3am + every fix a hotfix + TODO tombstone —
   136 char, metafora spageti terlalu umum, kurang detail konkret
   yang bisa dikenali.
"""

import os

LINE = (
    "My codebase gives off 3am-hotfix-that-became-the-architecture "
    "energy: 400 TODOs, a function called doStuff_final_FINAL, and "
    "a README that just says good luck."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} characters"
    assert "\n" not in LINE.strip(), "must be exactly one line"
    assert LINE.strip(), "line must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} characters to {out_dir}/entry.txt")


if __name__ == "__main__":
    main()
