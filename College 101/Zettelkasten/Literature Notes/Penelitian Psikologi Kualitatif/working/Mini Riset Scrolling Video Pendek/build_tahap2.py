import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from koding import PARTICIPANTS, CODES, CATEGORIES
from pola import PATTERNS
from build_tahap1 import load_rows, esc, OUT


def build():
    rows = {}
    for key, meta in PARTICIPANTS.items():
        rows[key] = {r["code"]: r for r in load_rows(meta["file"])}
    bycat = {}
    for key, entries in CODES.items():
        prefix = PARTICIPANTS[key]["prefix"]
        for num, codes, interp, cat, ctx in entries:
            code = f"{prefix}.{num:03d}"
            bycat.setdefault(cat, []).append((code, rows[key][code]["text"], codes))
    themes = [("T0", "Gambaran umum partisipan dan konteks belajar", [("K0", "Identitas dan kebiasaan belajar partisipan")])] + CATEGORIES
    parts = [
        "# Output Tahap 2: Kategorisasi",
        "",
        "Penelitian: Melanjutkan atau Menghentikan *Scrolling*: Pengalaman Mahasiswa ketika Jeda Belajar dengan Video Pendek Melampaui Niat",
        "",
        "Kode dari ketiga partisipan utama dan kedua *significant other* pada Output Tahap 1 dikelompokkan menurut kesamaan makna menjadi kategori, lalu kategori yang berkaitan dihimpun menjadi tema. Kolom terakhir menarasikan pola yang terlihat dari gabungan verbatim, kode, dan interpretasi awal. Data *significant other* dipakai untuk menguatkan atau membandingkan perilaku yang tampak dan tidak membentuk tema tersendiri tentang pengalaman batin partisipan utama.",
        "",
        "Singkatan: P1 = R, P2 = RR, P3 = A, SO1 = *significant other* R, SO2 = *significant other* RR.",
        "",
    ]
    used = set()
    for tid, tname, cats in themes:
        label = "Gambaran umum" if tid == "T0" else f"Tema {tid[1:]}"
        parts += [f"## {label}: {tname}", "", "| Kategorisasi (Berdasarkan Interpretasi Awal) | Verbatim | Kode | Melihat Pola/Konsep |", "|---|---|---|---|"]
        for cid, cname in cats:
            used.add(cid)
            items = bycat.get(cid, [])
            verb = "<br><br>".join(f"{esc(t)} ({c})" for c, t, _ in items)
            kode = "<br>".join(f"• {k}" for _, _, ks in items for k in ks)
            pola = "<br><br>".join(PATTERNS[cid])
            title = cname if tid == "T0" else f"Kategori {cid[1:]}: {cname}"
            parts.append(f"| {title} | {verb} | {kode} | {pola} |")
        parts.append("")
    missing = set(bycat) - used
    (OUT / "Output Tahap 2 - Kategorisasi.md").write_text("\n".join(parts), encoding="utf-8")
    return missing


if __name__ == "__main__":
    m = build()
    print("unused categories:", m if m else "none")
