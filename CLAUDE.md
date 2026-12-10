# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Core Templates

Only use core templates for Permanent Notes

## PDF Processing                                                                                                     
For PDFs over 20 pages, split into parallel pdf-reader agents (20 pages each). Collect all extracted content, then pass it to the writing agent to produce the final literature note. For PDFs under 20 pages, use a single pdf-reader agent then pass to the writing agent.

## Repository Overview

This is a personal Zettelkasten knowledge repository for a psychology college student (Rafi Mahadika Sujianto). All notes are written primarily in Indonesian (Bahasa Indonesia), covering college subjects in Psychology.

## Structure

```
College 101/
├── Zettelkasten/
│   ├── Literature Notes/   # Course-specific lecture & assignment notes, organized by subject
│   └── Permanent Notes/     # Atomic concept notes, linked to each other (linked and sourced from literature note for most of the times)
├── Templates/               # Note templates (Core, Book, Daily, Resume)
├── Refrences/Books/         # Book summaries and references
└── Assets/                  # Images and diagrams
```

## Fafnir (course source library)

"Fafnir" is Suji's separate git repository of college assignments and retained sources at `/home/suji/document/college` (remote `github.com/Soejii/fafnir`). When Suji says "Fafnir", "the one in Fafnir", or "document/college", this is the location. For any academic task, check the matching course folder there before web research or model memory.

- Courses are lowercase folders, for example `psikologi konseling/`, each with `assignments/` and `sources/{books,papers,slides,handouts,other}/`.
- Each source has its own folder whose PDF and faithful Markdown transcript share a citation basename, such as `counseling a comprehensive profession - (gladding, 2018).md`. Read the `.md` transcript (grep headings, then read the relevant range) instead of re-extracting the PDF; `<!-- page N -->` markers give the PDF page, and printed book page numbers appear in running headers.
- Treat Fafnir as read-only from this vault. Its own `AGENTS.md` governs it: git there is manual, and nothing is committed, moved, or converted without Suji's request.

## Citing sources

- Every paper cited in Suji's writing is downloaded as a PDF, ingested into Fafnir with the `college-pdf-ingest` skill, and read in full from its transcript before it goes into the text. Reading it online (web fetch, Hound, Crossref, abstracts) never counts as verification, even when the page shows the full text.
- If the download is blocked (publishers and PubMed Central often return a bot page to `curl`), ask Suji to download the PDF into `~/Downloads`. Do not fall back to the web text.
- In group assignments, verify only the citations in Suji's own sections. Teammates' citations are their responsibility: do not check, fix, or flag them.

## Note Types

**Literature Notes** (`Literature Notes/`) — organized by course/subject folder:
- Lecture summaries, task write-ups, journal reviews, drafts

**Permanent Notes** (`Permanent Notes/`) — atomic concept notes:
- One idea per note
- Linked to other notes via `[[Note Name]]` wiki-links
- Uses the Core Template structure

### Resume Template
For lecture summaries — includes `Pertemuan Ke -` (session number) and student identity header. ALWAYS ASK FOR SESSION NUMBER

## Writing Style

- Never use em dashes (—). Use commas, semicolons, colons, parentheses, or other connectors instead.
- Default to APA format for all academic work.

## Linking

Notes use Obsidian-style wiki-links `[[Note Name]]` to connect concepts. Permanent Notes heavily rely on cross-linking. When creating or editing Permanent Notes, add relevant `[[links]]` in the `# References` section.