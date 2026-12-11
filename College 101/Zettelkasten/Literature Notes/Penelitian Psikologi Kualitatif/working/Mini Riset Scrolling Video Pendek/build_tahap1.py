import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from koding import PARTICIPANTS, CODES

VERBATIM = HERE.parent.parent / "Verbatim"
OUT = HERE.parent.parent / "Lampiran Mini Riset"


def load_rows(name):
    rows = []
    for line in (VERBATIM / name).read_text(encoding="utf-8").splitlines():
        if not line.startswith("| W1."):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        code, minute, speaker = cells[0], cells[1], cells[2]
        text = "|".join(cells[3:-1]) if len(cells) > 5 else cells[3]
        rows.append({"code": code, "minute": minute, "speaker": speaker, "text": text})
    return rows


def esc(s):
    return s.replace("|", "\\|")


def build():
    OUT.mkdir(exist_ok=True)
    errors = []
    parts = [
        "# Output Tahap 1: Koding dan Interpretasi Awal",
        "",
        "Penelitian: Melanjutkan atau Menghentikan *Scrolling*: Pengalaman Mahasiswa ketika Jeda Belajar dengan Video Pendek Melampaui Niat",
        "",
        "Kode baris mengikuti transkrip verbatim, misalnya `W1.P1.27okt26.051` (wawancara 1, partisipan 1, tanggal wawancara, nomor baris). Baris pertanyaan pewawancara ditampilkan tanpa kode bila jawaban partisipan terlalu singkat untuk dipahami tanpa pertanyaannya. Bagian obrolan pembuka, urusan teknis, dan jawaban yang tidak bermakna bagi pertanyaan penelitian tidak dikode.",
        "",
    ]
    for key, meta in PARTICIPANTS.items():
        rows = load_rows(meta["file"])
        index = {r["code"]: i for i, r in enumerate(rows)}
        parts += [f"## {meta['title']}", "", "| Nomor Kode | Verbatim | Koding | Interpretasi Awal |", "|---|---|---|---|"]
        last = -1
        for num, codes, interp, cat, ctx in CODES[key]:
            code = f"{meta['prefix']}.{num:03d}"
            if code not in index:
                errors.append(f"missing {code}")
                continue
            i = index[code]
            row = rows[i]
            if row["speaker"].startswith("Pewawancara") or row["speaker"].startswith("Anggota"):
                errors.append(f"interviewer row coded {code}")
            if i <= last:
                errors.append(f"order {code}")
            if ctx:
                j = i - 1
                while j > last and not rows[j]["speaker"].startswith("Pewawancara"):
                    j -= 1
                if j > last:
                    q = rows[j]
                    parts.append(f"| {q['code']} | *Pewawancara:* {esc(q['text'])} | | |")
            kod = "<br>".join(f"• {c}" for c in codes)
            parts.append(f"| {code} | {esc(row['text'])} | {kod} | {interp} |")
            last = i
        parts.append("")
    (OUT / "Output Tahap 1 - Koding.md").write_text("\n".join(parts), encoding="utf-8")
    return errors


if __name__ == "__main__":
    errs = build()
    print("\n".join(errs) if errs else "ok")
