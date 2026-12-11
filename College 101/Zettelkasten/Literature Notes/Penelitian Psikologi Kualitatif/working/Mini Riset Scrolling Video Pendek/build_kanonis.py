import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
COURSE = HERE.parent.parent
proposal = (COURSE / "Proposal Penelitian Scrolling Video Pendek.md").read_text(encoding="utf-8").splitlines()

head = "\n".join(proposal[0:10])
intro = "\n".join(proposal[18:56])
intro = intro.replace("yang dirujuk dalam proposal ini", "yang dirujuk dalam penelitian ini")
intro = intro.replace("Gambaran itu akan bersumber", "Gambaran itu bersumber")
start = proposal.index("## Daftar pustaka")
end = proposal.index("## Lampiran")
refs = [l for l in proposal[start + 1:end] if l.strip()]
refs = [l.replace("*Proceedings of the ACM on Human-Computer Interaction, 8*(CSCW1), 1–46.", "*Proceedings of the ACM on Human-Computer Interaction, 8*(CSCW1), Article 122.") for l in refs]
if not any("Article 122" in l for l in refs):
    raise SystemExit("Hossain reference not updated")
BRAUN = "Braun, V., & Clarke, V. (2006). Using thematic analysis in psychology. *Qualitative Research in Psychology, 3*(2), 77–101. https://doi.org/10.1191/1478088706qp063oa"
refs.insert(next(i for i, l in enumerate(refs) if l.startswith("Chiossi")), BRAUN)

body = "\n\n".join([
    head,
    (HERE / "bagian-abstrak.md").read_text(encoding="utf-8").strip(),
    intro,
    (HERE / "bagian-metode.md").read_text(encoding="utf-8").strip(),
    (HERE / "bagian-hasil.md").read_text(encoding="utf-8").strip(),
    (HERE / "bagian-diskusi.md").read_text(encoding="utf-8").strip(),
    (HERE / "bagian-penutup.md").read_text(encoding="utf-8").strip(),
])

cited, uncited = [], []
for r in refs:
    first = re.match(r"([^,(]+?)[,.]? ?[,(]", r).group(1).strip().rstrip(".")
    year = re.search(r"\((\d{4})\)", r).group(1)
    if first == "Asosiasi Penyelenggara Jasa Internet Indonesia" or first == "Badan Pusat Statistik":
        hit = first in body and year in body
    else:
        hit = re.search(re.escape(first) + r"[^()]{0,60}?\(?" + year, body) is not None
    (cited if hit else uncited).append(r)

doc = body + "\n\n## Daftar pustaka\n\n" + "\n\n".join(cited) + "\n"
guide_start = proposal.index("### Lampiran 1. Pedoman wawancara")
guide_end = next(i for i, l in enumerate(proposal) if l.startswith("### Lampiran 2"))
guide = "\n".join(proposal[guide_start + 1:guide_end]).strip()
GUIDE_EDITS = [
    ("1. Memperkenalkan diri dan pengamat, mempersilakan partisipan", "1. Memperkenalkan diri, mempersilakan partisipan"),
    (", termasuk demonstrasi *think-aloud* dan permintaan menunjukkan catatan waktu penggunaan aplikasi.", ", termasuk demonstrasi *think-aloud*."),
    ("5. Meminta partisipan menyiapkan catatan pengalaman tiga hari dan ponselnya.", "5. Meminta partisipan menyiapkan ponselnya untuk demonstrasi."),
    (" (Partisipan dapat melihat catatan pengalaman yang telah dibuatnya.)", ""),
    ("1. Memperkenalkan diri dan pengamat, mempersilakan *significant other*", "1. Memperkenalkan diri, mempersilakan *significant other*"),
]
for old, new in GUIDE_EDITS:
    if guide.count(old) != 1:
        raise SystemExit(f"guide edit not found exactly once: {old}")
    guide = guide.replace(old, new)
for banned in ("catatan pengalaman", "pengamat,", "waktu penggunaan aplikasi"):
    if banned in guide:
        raise SystemExit(f"guide still mentions: {banned}")
(COURSE / "Mini Riset Scrolling Video Pendek.md").write_text(doc, encoding="utf-8")

(COURSE / "Lampiran Mini Riset" / "Panduan Wawancara.md").write_text("# Panduan Wawancara\n\n" + guide + "\n", encoding="utf-8")

print("uncited references dropped:")
for r in uncited:
    print(" -", r[:70])
