const fs = require("fs");
const path = require("path");
const {
  Document, Packer, Paragraph, TextRun, ImageRun, Table, TableRow, TableCell,
  AlignmentType, WidthType, BorderStyle, LevelFormat, ShadingType,
} = require("docx");

const COURSE = path.resolve(__dirname, "..", "..");
const SRC = path.join(COURSE, "Mini Riset Scrolling Video Pendek.md");
const OUT = path.join(COURSE, "Mini Riset Scrolling Video Pendek.docx");
const FONT = "Palatino Linotype";
const BODY = 22;
const TEXT_WIDTH = 11906 - 2 * 1701;

function runs(text, base = {}) {
  const out = [];
  let bold = false, italic = false, buf = "";
  const flush = () => {
    if (buf) out.push(new TextRun({ text: buf, bold: bold || base.bold, italics: italic !== Boolean(base.italics), font: FONT, size: base.size || BODY }));
    buf = "";
  };
  for (let i = 0; i < text.length; i++) {
    if (text.startsWith("**", i)) { flush(); bold = !bold; i++; continue; }
    if (text[i] === "*") { flush(); italic = !italic; continue; }
    buf += text[i];
  }
  flush();
  return out;
}

function para(text, opt = {}) {
  return new Paragraph({
    children: runs(text, opt.run || {}),
    alignment: opt.align || AlignmentType.JUSTIFIED,
    spacing: { line: opt.line || 360, before: opt.before || 0, after: opt.after === undefined ? 120 : opt.after },
    indent: opt.indent,
    keepNext: opt.keepNext,
    numbering: opt.numbering,
  });
}

function table(lines) {
  const rows = lines.filter((l, i) => i !== 1).map(l => l.trim().replace(/^\||\|$/g, "").split("|").map(c => c.trim()));
  const cols = rows[0].length;
  const weights = [12, 16, 9, 13, 21, 16, 13];
  const total = weights.slice(0, cols).reduce((a, b) => a + b, 0);
  const widths = weights.slice(0, cols).map(w => Math.floor(TEXT_WIDTH * w / total));
  widths[cols - 1] += TEXT_WIDTH - widths.reduce((a, b) => a + b, 0);
  const none = { style: BorderStyle.NONE, size: 0, color: "FFFFFF" };
  const line = { style: BorderStyle.SINGLE, size: 6, color: "000000" };
  return new Table({
    width: { size: TEXT_WIDTH, type: WidthType.DXA },
    columnWidths: widths,
    rows: rows.map((r, ri) => new TableRow({
      tableHeader: ri === 0,
      cantSplit: true,
      children: r.map((c, ci) => new TableCell({
        width: { size: widths[ci], type: WidthType.DXA },
        shading: { type: ShadingType.CLEAR, fill: "FFFFFF", color: "auto" },
        borders: { top: ri === 0 ? line : none, bottom: ri === 0 || ri === rows.length - 1 ? line : none, left: none, right: none },
        margins: { top: 40, bottom: 40, left: 60, right: 60 },
        children: [para(c, { align: AlignmentType.LEFT, line: 240, after: 0, run: { size: 18, bold: ri === 0 } })],
      })),
    })),
  });
}

const md = fs.readFileSync(SRC, "utf8").split("\n");
const blocks = [];
let cur = [];
for (const l of md) {
  if (l.trim() === "") { if (cur.length) blocks.push(cur); cur = []; } else cur.push(l);
}
if (cur.length) blocks.push(cur);

const body = [];
let section = "front";
let listInstance = 0;

for (const b of blocks) {
  const first = b[0];
  if (first.startsWith("# ")) {
    body.push(para(first.slice(2), { align: AlignmentType.CENTER, line: 240, after: 120, run: { size: 28, bold: true } }));
    continue;
  }
  if (first.startsWith("## ")) {
    section = first.slice(3);
    body.push(para(first.slice(3), { align: AlignmentType.LEFT, before: 240, after: 120, keepNext: true, run: { bold: true, size: 24 } }));
    continue;
  }
  if (first.startsWith("### ")) {
    body.push(para(first.slice(4), { align: AlignmentType.LEFT, before: 120, after: 60, keepNext: true, run: { bold: true, italics: true } }));
    continue;
  }
  if (first.startsWith("|")) { body.push(table(b)); body.push(para("", { after: 0 })); continue; }
  const img = first.match(/^!\[[^\]]*\]\(([^)]+)\)/);
  if (img) {
    const file = path.join(COURSE, decodeURIComponent(img[1]));
    const w = 560, h = Math.round(560 * 2220 / 1800);
    body.push(new Paragraph({ alignment: AlignmentType.CENTER, keepNext: true, children: [new ImageRun({ type: "png", data: fs.readFileSync(file), transformation: { width: w, height: h } })] }));
    continue;
  }
  if (/^\d+\. /.test(first)) {
    listInstance++;
    for (const l of b) body.push(para(l.replace(/^\d+\. /, ""), { numbering: { reference: "num", level: 0, instance: listInstance }, after: 60 }));
    continue;
  }
  const text = b.join(" ");
  if (section === "front") {
    const isAbs = /^\*\*Abstra(ct|k)\.\*\*/.test(text);
    const isKey = /^\*(Keywords|Kata kunci)\*/.test(text);
    if (isAbs || isKey) { body.push(para(text, { line: 240, after: isKey ? 240 : 120 })); continue; }
    if (/^Video pendek kini/.test(text)) section = "intro";
    else { body.push(para(text, { align: AlignmentType.CENTER, line: 240, after: 60 })); continue; }
  }
  if (section === "Daftar pustaka") {
    body.push(para(text, { line: 240, after: 120, indent: { left: 720, hanging: 720 }, align: AlignmentType.LEFT }));
    continue;
  }
  if (/^\*\*(Tabel|Gambar) \d+\*\*$/.test(text) || /^\*Gambar \d+\.\*/.test(text) || /^\*[^*]+\*$/.test(text) && section === "Hasil") {
    body.push(para(text, { align: AlignmentType.LEFT, line: 240, after: 60, keepNext: /^\*\*Tabel/.test(text) || /^\*[^G]/.test(text) }));
    continue;
  }
  if (section === "Deklarasi") { body.push(para(text, { line: 240, after: 80, run: { size: 20 } })); continue; }
  body.push(para(text, { indent: { firstLine: 567 } }));
}

const doc = new Document({
  styles: { default: { document: { run: { font: FONT, size: BODY } } } },
  numbering: { config: [{ reference: "num", levels: [{ level: 0, format: LevelFormat.DECIMAL, text: "%1.", alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 567, hanging: 360 } } } }] }] },
  sections: [{ properties: { page: { size: { width: 11906, height: 16838 }, margin: { top: 1701, bottom: 1701, left: 1701, right: 1701, header: 1134, footer: 1134 } } }, children: body }],
});

Packer.toBuffer(doc).then(buf => { fs.writeFileSync(OUT, buf); console.log("wrote", OUT); });
