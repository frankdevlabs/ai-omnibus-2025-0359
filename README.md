# Digital Omnibus on AI (AI Omnibus) Tracker — File 2025/0359 (COD)

A personal, open tracker for the EU **Digital Omnibus on AI (AI Omnibus)**, adopted as
[Regulation (EU) 2026/1744](http://data.europa.eu/eli/reg/2026/1744/oj). It amends the **AI Act** (Regulation (EU) 2024/1689): later
dates for high-risk systems, a ban on nudifier and CSAM systems, a transition for marking AI output, new rules on bias data and
AI literacy, reliefs for small mid-caps and more powers for the AI Office. It also amends the aviation Regulation 2018/1139 and the
Machinery Regulation 2023/1230.

> **Built from the [EU legislative-tracker template](https://github.com/frankdevlabs/eu-legislative-tracker-template).**
> The file this repo follows is set once in [`tracker.yaml`](tracker.yaml); `python3 bootstrap.py`
> fills the identity values. The act is adopted, so the pages now follow the **post-adoption profile** in the
> [reporting standard](docs/reporting-standard.md): who applies the law, not who negotiated it.

> **Scope.** This repo tracks **one file only: `2025/0359 (COD)`** — Commission proposal
> **COM(2025) 836 final** of 2025-11-19, now Regulation (EU) 2026/1744 — and how it is implemented.
> It is **not** `2025/0360 (COD)`, the Digital Omnibus on data, privacy and cybersecurity, COM(2025) 837. That is the other half
> of the same package, on a slower track, in the sibling repo digital-omnibus-2025-0360.
> See [`tracker.yaml`](tracker.yaml) (`file_id` vs `keep_apart`).

**Current status (high level):** The AI omnibus is **in force** since **27 July 2026**. The ban on nudifier and CSAM systems applies
since **2 December 2026**; the high-risk rules follow on **2 December 2027** and **2 August 2028**. Most guidance is still in draft, and
the **Netherlands has no supervisor** yet. Snapshot: **[`STATUS.md`](STATUS.md)**.

---

## How this repo is organised

The repo deliberately separates three layers so that links stay stable over time:

| Layer | Folder | What it is | Mutable? |
|---|---|---|---|
| **Primary sources** | [`sources/`](sources/) | Register of every official document, with links to authoritative copies | append-only |
| **Operative-text extracts** | [`extracts/`](extracts/) | Diffable plain-text of the operative articles, for `git diff` across versions — [`adopted/`](extracts/adopted/) is the text in force, [`agreed/`](extracts/agreed/) the provisional agreement, [`commission/`](extracts/commission/) the proposal, [`implementation/`](extracts/implementation/) the draft guidelines and implementing acts | versioned |
| **Analysis** | [`docs/`](docs/) | The human-readable analysis that links *to* the layers above | living |

### Navigation

- **[`STATUS.md`](STATUS.md)** — where the file stands right now (one screen).
- **[`TIMELINE.md`](TIMELINE.md)** — full chronology, every entry linked to a source.
- **[`docs/summary.md`](docs/summary.md)** — the plain-language summary.
- **[`docs/what-changed.md`](docs/what-changed.md)** — AI Act before the omnibus against the adopted act, per provision.
- **[`docs/pipeline.md`](docs/pipeline.md)** — guidelines, implementing acts, standards and codes, per stage.
- **[`docs/netherlands.md`](docs/netherlands.md)** — the Dutch bill, supervisors and answers to parliament.
- **[`docs/commission-proposal.md`](docs/commission-proposal.md)** — digest of the Commission proposal's explanatory memorandum.
- **[`docs/advisory/`](docs/advisory/)** — digests of the advisory-body opinions.
- **[`docs/institutional-positions.md`](docs/institutional-positions.md)** — who implements the act, and how the institutions stood in the negotiations.
- **[`docs/member-state-positions.md`](docs/member-state-positions.md)** — positions of Member States; the Dutch position has its own page.
- **[`docs/fault-lines.md`](docs/fault-lines.md)** — what is contested now, by whom and why it matters.
- **[`docs/stakeholders.md`](docs/stakeholders.md)** — NGO / industry / academic positions.
- **[`docs/provisions/`](docs/provisions/)** — one file per tracked provision.
- **[`docs/instruments/`](docs/instruments/)** — the three amended regulations and related law.
- **[`docs/reporting-standard.md`](docs/reporting-standard.md)** — how the status pages are written.
- **[`sources/README.md`](sources/README.md)** — the document register.
- **[`extracts/adopted/`](extracts/adopted/)** — the adopted text, per topic, with the differences from the agreed text.
- **[`extracts/implementation/`](extracts/implementation/)** — drafts of guidelines, implementing acts and templates, per paragraph.
- **[`extracts/commission/`](extracts/commission/)** — base-text extracts of the Commission proposal (the diff baseline).
- **[`extracts/agreed/`](extracts/agreed/)** — operative-text extracts of the provisional agreement (PE789.081, 13 May 2026).

---

## Linking conventions

1. **Relative links only.** Never link to `github.com/...` absolute URLs inside the repo — relative
   paths survive renames, forks and a move to a private mirror.
2. **Deep-link into extracts, not PDFs.** GitHub's PDF viewer does not support reliable
   `#page=` anchors, so to point at a specific article use the markdown extract's heading anchor,
   e.g. `extracts/adopted/REG-2026-1744_prohibitions-art5.md#point-5a--article-5-prohibitions`.
3. **Source PDFs are committed in `sources/`.** The Council compromise texts (incl. LIMITE ones)
   are hosted in this repo for transparency and offline diffing; the register also records the
   document number, the Council register reference, and any national-parliament record or public
   mirror so provenance stays traceable. See [`NOTICE`](NOTICE) §2. The markdown extracts in
   [`extracts/`](extracts/) remain the *linkable* working copies — link `extracts/...md#anchor`,
   not `sources/...pdf#page`.

## Naming convention for documents

`<INSTITUTIONAL-ID>_<short-description>_<ISO-date>.<ext>` — the stable document number first,
ISO date last, so chronological sort always works
(e.g. `ST-7322-2026_council-mandate_2026-03-13`).

## Contributing / adding a document

Open an issue using [`.github/ISSUE_TEMPLATE/new-document.md`](.github/ISSUE_TEMPLATE/new-document.md),
or run the `register-document` skill: it adds the entry to [`data/documents.yaml`](data/documents.yaml),
regenerates the register row in [`sources/README.md`](sources/README.md), and (if it is a new compromise
text) hands transcription to the `transcribe-council-extract` skill for a matching set under
[`extracts/`](extracts/).

---

## Reusing this template for another EU file

This repo was made from the [EU legislative-tracker template](https://github.com/frankdevlabs/eu-legislative-tracker-template).
To track a different file: *Use this template* → fill `tracker.yaml` → run `python3 bootstrap.py` →
follow the template's `SETUP.md`.

## Disclaimer & licence

This is a **personal project** published in a personal capacity. It is **not legal advice** and does
**not** represent the views of any employer. See **[`DISCLAIMER.md`](DISCLAIMER.md)**.

- Original analysis and commentary in this repo: licensed under **CC BY 4.0** — see [`LICENSE`](LICENSE).
- EU documents and third-party works are **not** covered by that licence — see [`NOTICE`](NOTICE).
