# Status snapshot — Digital Omnibus on AI (Regulation (EU) 2026/1744)

| Field | Value |
|---|---|
| **Instruments** | **AI omnibus** (Reg (EU) [2026/1744](http://data.europa.eu/eli/reg/2026/1744/oj)); amends the **AI Act** (Reg (EU) [2024/1689](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:02024R1689-20260727)), the aviation Regulation 2018/1139 and the Machinery Regulation 2023/1230. Procedure 2025/0359(COD) — [adopted text](extracts/adopted/CLAUDE.md) |
| **Status** | **Adopted and in force** since 27 July 2026 (OJ L, 24 July 2026). What still moves is the detail: guidelines, implementing acts, standards and national law |
| **Legal basis** | Article 114 TFEU |
| **Applies / transposes from** | **27 July 2026**; new Article 5 prohibitions **2 December 2026**; high-risk rules **2 December 2027** (Annex III) and **2 August 2028** (Annex I) |
| **Latest live workstream** | Implementation: **2 consultations open**, **3 texts awaited**, **5 final**, **1 standard cited** — [pipeline](docs/pipeline.md) · [what the act changed](docs/what-changed.md) |
| **As of** | **31 December 2026** (= `data/tracker-state.yaml` `last_run`) |

> Living snapshot — **not legal advice** ([`DISCLAIMER.md`](DISCLAIMER.md)). The act is sourced from the Official Journal, the
> pipeline from the Commission and CEN-CENELEC JTC 21, the Dutch bill from internetconsultatie.nl and the Tweede Kamer.
> A draft guideline is not the Commission's final view. Extracts are working transcriptions — verify before relying on them.

## One-line status

The AI omnibus is **in force** since **27 July 2026**. The ban on nudifier and CSAM systems applies since **2 December 2026**;
the high-risk rules follow on **2 December 2027** and **2 August 2028**. Most guidance is still in draft, and the
**Netherlands has no supervisor** yet. History: [`TIMELINE.md`](TIMELINE.md).

## Where each institution stands

<!-- Post-adoption profile: Commission (guidelines, implementing and delegated acts), AI Office (enforcement, drafts),
     Netherlands (implementing law + national supervisors). The co-legislators finished on 8 July 2026 and have no block here.
     Format: docs/reporting-standard.md. Replace fields, do not append to them. -->

### European Commission — adopts guidelines, implementing acts and delegated acts
- **Stage:** **Three implementing acts and the Article 50 guidelines are final**; the high-risk classification guidelines and the rules on AI Office proceedings are awaited — [pipeline](docs/pipeline.md#where-it-stands).
- **Latest act:** Proposal for a **European Product Act**, COM(2026) 1184 (10 December 2026), which would amend the AI Act again — [pipeline](docs/pipeline.md#next-amendment) · [Oeil](https://oeil.europarl.europa.eu/oeil/en/procedure-file?reference=2026/0390(COD)).
- **Owner:** DG CNECT. Oeil records Commissioner Dombrovskis for this file; Executive Vice-President Virkkunen leads on the AI Act.
- **Position:** The later high-risk dates give companies time to use standards and guidance. Only **one standard** is cited so far, for quality management — [standards](docs/pipeline.md#standards).
- **Next:** Final **classification guidelines**, announced for the end of 2026 and not published yet; delegated acts under Article 2(13) by **2 August 2027**.

### AI Office — enforces for general-purpose AI and very large platforms, drafts the guidance
- **Stage:** **Exclusive supervisor** for two groups: AI systems built on a provider's own general-purpose model, and AI in very large platforms and search engines (Article 75) — [provision](docs/provisions/governance-aioffice-art75.md).
- **Latest act:** **Draft guidelines on the new Article 5 prohibitions** (2 December 2026, open to 8 January 2027) — [document](sources/commission/AIO-DRAFT-ADDENDUM-ART5_nudification-csam-guidelines_2026-12-02.pdf) · [consultation](https://digital-strategy.ec.europa.eu/en/consultations/consultation-draft-guidelines-prohibited-practices-ai-systems-generating-non-consensual-intimate).
- **Owner:** AI Office, part of DG CNECT.
- **Position:** The ban covers AI systems, **not upstream models**; a consent clause in the terms of service is not enough — [provision](docs/provisions/prohibitions-art5-nudifiers-csam.md#draft-guidelines).
- **Next:** Final Article 5 guidelines and FRIA template; no date set. Its own procedural rules (Articles 75c and 75d) were planned for Q4 2026 and are not adopted.

### Netherlands — implementing law and national supervisors
- **Stage:** **Draft bill** (*Uitvoeringswet AI-verordening*), not submitted. **No supervisor is designated** — [page](docs/netherlands.md).
- **Latest act:** The AP reports that it **cannot enforce the nudifier ban** under the AI Act yet (18 December 2026) — [the gap](docs/netherlands.md#enforcement-gap) · [AP](https://www.autoriteitpersoonsgegevens.nl/actueel/ap-wil-europese-aanpak-van-verboden-ai-uitkleedapps).
- **Owner:** State Secretary Aerdts (Economic Affairs), with Interior. Ten supervisors are proposed; AP and RDI coordinate.
- **Position:** No separate national ban on nudifier apps; it wants the AI Act effectively enforced first (Aanhangsel 737, 23 November 2026) — [internal](sources/member-states/AH-TK-737_nl-answer-deepfake-porn-nudifier_2026-11-23.pdf) · [source](https://zoek.officielebekendmakingen.nl/ah-1281565.html).
- **Next:** The Raad van State is asked for advice, not before early 2027 according to the AP; submission to the Tweede Kamer is planned for Q2 2027.

### Advisory bodies & Member States

| Body | Latest act (date) | Position |
|---|---|---|
| **EDPB–EDPS** | Joint Opinion 1/2026 (20 January 2026) — [digest](docs/advisory/edpb-edps-jo-1-2026.md) | Wanted strict necessity for bias data and registration kept; both are in the act. Joint guidelines with the Commission are still awaited |
| **ECB** | Opinion CON/2026/10 (13 March 2026) — [digest](docs/advisory/ecb-con-2026-10.md) | No objection to simplification or the later dates; opinion on supervisory powers in the financial sector |
| **EESC** | Opinion CES3929/2025 (18 March 2026) — [digest](docs/advisory/eesc-ces-3929-2025.md) | "A first step in the right direction"; wanted dates tied to the availability of standards. The act has fixed dates |
| **CofR** | Opinion CDR4240/2025 (7 May 2026) — [digest](docs/advisory/cofr-cdr-4240-2025.md) | Asked for fixed dates; the act has them |
| **Other Member States** | — | No published positions registered — [page](docs/member-state-positions.md) |

## Next milestones to watch

- [ ] **Final guidelines on high-risk classification** (Article 6(5)); announced for the end of 2026 — [pipeline](docs/pipeline.md#awaited).
- [ ] **Implementing regulation on AI Office proceedings** (Articles 75c and 75d) adopted; no date set — [pipeline](docs/pipeline.md#awaited).
- [ ] **8 January 2027** — consultation on the draft Article 5 guidelines closes — [pipeline](docs/pipeline.md#open).
- [ ] **13 January 2027** — Tweede Kamer committee debate; answers on enforcement of the ban were asked for before it — [page](docs/netherlands.md#in-the-tweede-kamer).
- [ ] **15 January 2027** — feedback on the draft FRIA template closes — [pipeline](docs/pipeline.md#open).
- [ ] **31 January 2027** — applications for the Dutch AI sandbox close — [page](docs/netherlands.md#where-it-stands).
- [ ] **Netherlands — bill to the Raad van State**, then to the Tweede Kamer in Q2 2027 as planned — [page](docs/netherlands.md).
- [ ] **1 August 2027** — guidelines on the overlap with product law due (Article 96(1)(g)).
- [ ] **2 August 2027** — national sandboxes operational (Article 57(1)); delegated acts under Article 2(13) due.
- [ ] **2 September 2027** — guidance on post-market monitoring due (Article 72(3)).
- [ ] **2 December 2027** — high-risk rules apply to Annex III systems.
- [ ] **28 January 2028** — notified bodies under Annex I, Section A, must have applied for designation (Article 43(3)).
- [ ] **2 August 2028** — high-risk rules apply to Annex I systems.
- [ ] **Medical devices** (2025/0404) — Council position and negotiations; would move medical devices to Section B of Annex I — [pipeline](docs/pipeline.md#next-amendment).
- [ ] **European Product Act** — Parliament appoints its rapporteur; Article 147 would amend the AI Act — [pipeline](docs/pipeline.md#next-amendment).

Resolved milestones are in [`TIMELINE.md`](TIMELINE.md) and [`docs/triage/`](docs/triage/).

## What changed in the latest text vs earlier reporting

The table reads **AI Act before 27 July 2026 → adopted act**. A second table, **consulted draft → final text**, follows once a
draft guideline or implementing act in the register becomes final; so far none has.

| Provision | Current law | Adopted act |
|---|---|---|
| [**High-risk dates**](docs/provisions/high-risk-classification-and-dates.md) | 2 August 2026 (Annex III) and 2 August 2027 (Annex I) | **2 December 2027** and **2 August 2028**, fixed |
| [**Prohibitions**](docs/provisions/prohibitions-art5-nudifiers-csam.md) | No rule on nudifiers or CSAM | **Banned** from 2 December 2026 |
| [**AI literacy**](docs/provisions/ai-literacy-art4.md) | "ensure, to their best extent, a sufficient level" | "**take measures to support** the development" of literacy; no guaranteed level |
| [**Bias data**](docs/provisions/bias-data-art4a.md) | High-risk providers only, strictly necessary | **Other systems and deployers too**, still strictly necessary |
| [**Marking AI output**](docs/provisions/transparency-art50-watermarking.md) | From 2 August 2026 for all | Systems on the market before that date: **2 December 2026** |
| [**Machinery**](docs/provisions/sectoral-annexi-interaction.md) | AI Act applies in full (Annex I, Section A) | **Section B**: AI rules come through the Machinery Regulation |
| [**Supervision**](docs/provisions/governance-aioffice-art75.md) | AI Office competent beside national authorities | AI Office **exclusively** competent for two groups, with its own fines |

**Full diff** (every tracked provision, with deep links): [`docs/what-changed.md`](docs/what-changed.md).
