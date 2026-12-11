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

body = "\n\n".join([
    head,
    (HERE / "bagian-abstrak.md").read_text(encoding="utf-8").strip(),
    intro,
    (HERE / "bagian-metode.md").read_text(encoding="utf-8").strip(),
    (HERE / "bagian-hasil.md").read_text(encoding="utf-8").strip(),
    (HERE / "bagian-diskusi.md").read_text(encoding="utf-8").strip(),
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
(COURSE / "Mini Riset Scrolling Video Pendek.md").write_text(doc, encoding="utf-8")

guide_start = proposal.index("### Lampiran 1. Pedoman wawancara")
guide_end = next(i for i, l in enumerate(proposal) if l.startswith("### Lampiran 2"))
guide = "\n".join(proposal[guide_start + 1:guide_end]).strip()
(COURSE / "Lampiran Mini Riset" / "Panduan Wawancara.md").write_text("# Panduan Wawancara\n\n" + guide + "\n", encoding="utf-8")

print("uncited references dropped:")
for r in uncited:
    print(" -", r[:70])
