# What changed — full provision-by-provision comparison

The companion to the "What changed" table in [`STATUS.md`](../STATUS.md): every tracked provision, **AI Act before 27 July 2026 →
adopted act** ([Regulation (EU) 2026/1744](http://data.europa.eu/eli/reg/2026/1744/oj)). The same rows are in
[`data/positions.csv`](../data/positions.csv). The first cell links to the analysis, the last to the adopted text. Extracts are working
transcriptions: verify against the Official Journal.

## AI Act (Regulation (EU) 2024/1689)

| Provision | Current law | Adopted act |
|---|---|---|
| [**High-risk dates** (Art 113)](provisions/high-risk-classification-and-dates.md) | Annex III from 2 August 2026, Annex I from 2 August 2027 | **2 December 2027** and **2 August 2028**, fixed — [text](../extracts/adopted/REG-2026-1744_application-dates.md#point-31--article-113-application-dates) |
| [**Older high-risk systems** (Art 111(2))](provisions/high-risk-classification-and-dates.md) | Exempt if on the market before 2 August 2026 and not significantly changed | Same exemption, tied to the **new dates**; public authorities still by 2 August 2030 — [text](../extracts/adopted/REG-2026-1744_application-dates.md#point-30--article-111-transition) |
| [**Safety component** (Arts 3(14), 6)](provisions/high-risk-classification-and-dates.md) | Every safety component in an Annex I product that needs third-party assessment | Assistance, comfort, efficiency and quality control are **out**, unless failure endangers health and safety — [text](../extracts/adopted/REG-2026-1744_high-risk-classification-art6.md#point-5b--article-6-safety-components) |
| [**Prohibitions** (Art 5)](provisions/prohibitions-art5-nudifiers-csam.md) | No rule on nudifiers or CSAM | **Banned** from 2 December 2026, for providers and deployers — [text](../extracts/adopted/REG-2026-1744_prohibitions-art5.md#point-5a--article-5-prohibitions) |
| [**AI literacy** (Art 4)](provisions/ai-literacy-art4.md) | "ensure, to their best extent, a sufficient level of AI literacy" | "**take measures to support the development** of AI literacy"; no guaranteed level per person — [text](../extracts/adopted/REG-2026-1744_ai-literacy-art4.md#point-4--article-4-ai-literacy) |
| [**Bias data** (Art 10(5) → Art 4a)](provisions/bias-data-art4a.md) | High-risk providers, strictly necessary | Also **other systems and models, and deployers of high-risk systems**; still strictly necessary — [text](../extracts/adopted/REG-2026-1744_bias-data-art4a.md#point-5--article-4a-bias-data) |
| **Value chain: original provider** (Art 25(2)) | Cooperates with the provider that turns its system into a high-risk one: necessary information, technical access, assistance | Same duty, now **spelled out**: technical documentation, known limitations and failure modes, access for testing — [text](../extracts/adopted/REG-2026-1744_final-provisions.md#point-9a--article-25-2-provider-switch) |
| **Value chain: suppliers** (Art 25(4)) | Written agreement with suppliers of tools, services, components or processes | Also with suppliers of an **AI system or AI model**; exception for free and open-source supply stays — [text](../extracts/adopted/REG-2026-1744_final-provisions.md#point-9ab--article-25-4-third-party-agreement) |
| **Fundamental rights impact assessment** (Art 27(4)) | Complements an existing data protection impact assessment | Deployer **may refer to it or copy parts of it** — [text](../extracts/adopted/REG-2026-1744_final-provisions.md#point-9b--article-27-4-fria-dpia) |
| **Template for that assessment** (Art 27(5)) | AI Office develops a questionnaire template | The template must also **allow those references**; [draft](../extracts/implementation/TPL-fria-art27-5_draft.md) open for consultation — [text](../extracts/adopted/REG-2026-1744_final-provisions.md#point-9c--article-27-5-fria-template) |
| [**Registration** (Art 49(2), Annex VIII)](provisions/registration-art49.md) | Register systems the provider considers not high-risk | Duty **unchanged**; two data fields fewer — [text](../extracts/adopted/REG-2026-1744_registration-art49-annexviii.md#point-32--annex-viii-section-b-deleted) |
| [**Marking AI output** (Art 50(2))](provisions/transparency-art50-watermarking.md) | From 2 August 2026, all systems | Systems on the market before that date: **2 December 2026** — [text](../extracts/adopted/REG-2026-1744_application-dates.md#point-30--article-111-transition) |
| [**Sandboxes** (Art 57)](provisions/sandboxes-testing-art57.md) | National sandbox by 2 August 2026 | By **2 August 2027**; the AI Office **may** set up one at EU level — [text](../extracts/adopted/REG-2026-1744_sandboxes-testing-art57.md#point-17--article-57-sandboxes) |
| [**Real-world testing** (Arts 60, 60a)](provisions/sandboxes-testing-art57.md) | Annex III systems | Also **Annex I** products — [text](../extracts/adopted/REG-2026-1744_sandboxes-testing-art57.md#point-19--article-60-real-world-testing) |
| [**Small companies** (Arts 11, 17, 63, 99)](provisions/smc-simplifications.md) | Reliefs for SMEs; simplified quality management for microenterprises | Reliefs also for **small mid-caps**; simplified quality management for **all SMEs** — [text](../extracts/adopted/REG-2026-1744_smc-simplifications.md#point-21--article-63-1-sme-qms) |
| [**Machinery** (Annex I)](provisions/sectoral-annexi-interaction.md) | Section A: AI Act applies in full | **Section B**: only a few articles apply directly — [text](../extracts/adopted/REG-2026-1744_sectoral-annexi-interaction.md#point-31a--annex-i-machinery-section-b) |
| [**Other product law** (Art 2(13))](provisions/sectoral-annexi-interaction.md) | AI Act and product law both apply in full | Delegated acts limit overlapping requirements, due **2 August 2027** — [text](../extracts/adopted/REG-2026-1744_sectoral-annexi-interaction.md#point-2c--article-2-13-equivalence-limitation) |
| [**AI Office** (Art 75)](provisions/governance-aioffice-art75.md) | Powers over AI systems on a provider's own model, beside national authorities | **Exclusive** for those systems and for AI in very large platforms and search engines — [text](../extracts/adopted/REG-2026-1744_governance-aioffice-art75.md#point-25--article-75-ai-office-powers) |
| [**AI Office enforcement** (Arts 75a–75d)](provisions/governance-aioffice-art75.md) | Powers of a market surveillance authority | Own rules on inspections, commitments, **fines** and periodic penalties — [text](../extracts/adopted/REG-2026-1744_governance-aioffice-art75.md#point-25a--articles-75a-75e-enforcement-toolbox) |
| [**Post-market monitoring** (Art 72(3))](provisions/high-risk-classification-and-dates.md) | Binding template by implementing act, by 2 February 2026 | **Guidance** with a template, by 2 September 2027 — [text](../extracts/adopted/REG-2026-1744_final-provisions.md#point-24--article-72-3-post-market-monitoring) |

## Aviation Regulation (EU) 2018/1139

| Provision | Current law | Adopted act |
|---|---|---|
| [**Implementing and delegated acts**](provisions/aviation-reg-2018-1139.md) | AI Act requirements count in acts under six articles, through Article 108 of the AI Act | Same rule for **seven more articles** (27, 31, 32, 36, 39, 50, 53) — [text](../extracts/adopted/REG-2026-1744_aviation-reg-2018-1139.md#art2-point-1--article-27) |

## Machinery Regulation (EU) 2023/1230

| Provision | Current law | Adopted act |
|---|---|---|
| [**AI requirements for machinery** (Arts 8, 20, 47)](provisions/sectoral-annexi-interaction.md) | AI Act requirements apply directly | Commission adds them to **Annex III of the Machinery Regulation** by delegated act, to apply by 2 August 2028 — [text](../extracts/adopted/REG-2026-1744_sectoral-annexi-interaction.md#article-2a--machinery-regulation) |

<a id="route"></a>
## How the text got here

Features of the act are often attributed to the wrong institution. Three points to keep apart:

- **Added by Council and Parliament:** the Article 5 ban, the fixed dates, the narrower definition of safety component and
  the move of machinery. None of these is in the Commission proposal. They also wrote the AI Office's enforcement rules into
  the act; the Commission wanted an implementing act for that.
- **Proposed by the Commission, not adopted:** scrapping registration, "necessary" instead of "strictly necessary" for bias data,
  turning the duty on AI literacy into encouragement by governments, and linking the high-risk dates to the availability of standards.
- **Proposed by the Commission, adopted in substance:** later dates, a transition for Article 50(2), reliefs for small mid-caps,
  a larger role for the AI Office, an
  AI Office sandbox.

| Provision | Commission proposal, 19 November 2025 | Agreed text, 7 May 2026 |
|---|---|---|
| High-risk dates | Conditional on standards, with end dates — [text](../extracts/commission/COM-2025-836_application-dates.md) | [Fixed](../extracts/agreed/PE-789081_application-dates.md) |
| Prohibitions | Nothing | [New ban](../extracts/agreed/PE-789081_prohibitions-art5.md) |
| AI literacy | Governments "shall encourage" — [text](../extracts/commission/COM-2025-836_ai-literacy-art4.md) | [Duty stays with companies, softer](../extracts/agreed/PE-789081_ai-literacy-art4.md) |
| Bias data | "Necessary" — [text](../extracts/commission/COM-2025-836_bias-data-art4a.md) | [Strictly necessary](../extracts/agreed/PE-789081_bias-data-art4a.md) |
| Registration | Scrapped — [text](../extracts/commission/COM-2025-836_registration-art49-annexviii.md) | [Kept](../extracts/agreed/PE-789081_registration-art49-annexviii.md) |
| Marking AI output | Transition to 2 February 2027 — [text](../extracts/commission/COM-2025-836_transparency-art50.md) | [2 December 2026](../extracts/agreed/PE-789081_transparency-art50.md) |
| Sandboxes | [EU sandbox, wider testing](../extracts/commission/COM-2025-836_sandboxes-testing-art57.md) | [The same, plus a new national deadline](../extracts/agreed/PE-789081_sandboxes-testing-art57.md) |
| AI Office | Exclusive for two groups; powers by implementing act — [text](../extracts/commission/COM-2025-836_governance-aioffice-art75.md) | [Exclusive, with exceptions; powers in the act](../extracts/agreed/PE-789081_governance-aioffice-art75.md) |
| Small mid-caps | [Extended](../extracts/commission/COM-2025-836_smc-simplifications.md) | [Extended](../extracts/agreed/PE-789081_smc-simplifications.md) |
| Product law | [Technical adjustments](../extracts/commission/COM-2025-836_sectoral-annexi-interaction.md) | [Machinery moved; Article 2(13)](../extracts/agreed/PE-789081_sectoral-annexi-interaction.md) |
| Aviation | [Technical adjustments](../extracts/commission/COM-2025-836_aviation-reg-2018-1139.md) | [Kept](../extracts/agreed/PE-789081_aviation-reg-2018-1139.md) |

The agreed and the adopted text differ in wording and numbering, not in outcome, with a few exceptions. Each adopted
extract says so per point; the [overview](../extracts/adopted/CLAUDE.md) lists them.
