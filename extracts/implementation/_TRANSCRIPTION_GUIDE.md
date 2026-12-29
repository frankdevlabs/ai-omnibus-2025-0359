# Transcription guide — implementing measures

Rules for the text versions in this folder: guidelines, implementing and delegated acts, and templates that the Commission or the
AI Office drafts under the AI Act. The purpose is comparison: when a final text appears, a diff against the consulted draft must
show what changed, and nothing else.

## Which documents

- **Transcribe** every draft that is put out for consultation, and its final version once there is one.
- **Do not transcribe afterwards** a measure that was already final when this folder was made (December 2026). Those stay as PDF;
  see [the pipeline](../../docs/pipeline.md#final).
- **The text of the act itself** belongs in [`../adopted/`](../adopted/), not here.

## File names

`<TYPE>-<topic>-art<NN>[_<paragraph or part>]_draft.md`, with the final text beside it as `…_final.md`.

| Type | Meaning |
|---|---|
| `GL` | Guidelines |
| `IR` | Implementing regulation or decision |
| `DR` | Delegated regulation |
| `TPL` | Template or questionnaire |

The date is in the header, not in the name, so that draft and final pair up. Split a long document by its own parts or chapters and
keep the same split for the final text.

## Making a text version

The PDFs are clean: they have no tracked changes. `pdf_changes.py` is therefore not needed. Use `commission_draft.py`
(`pip install pymupdf`), from the root of the repo:

```bash
python3 .claude/skills/transcribe-council-extract/commission_draft.py "<source.pdf>" > /tmp/out.md
python3 .claude/skills/transcribe-council-extract/commission_draft.py "<source.pdf>" --pages 2-34 --prefix sec > /tmp/out.md
```

1. The script writes one source paragraph per line, footnotes as `[^n]`, and an anchor per section, paragraph, recital or article.
2. It names the pages with a table on stderr. Set those tables, and forms with columns or tick boxes, by hand and check them against the
   rendered page.
3. Add the header: title, status, legal basis, dates, link to the PDF and links to the analysis.
4. Check completeness: compare every line of `pdftotext -layout "<source.pdf>" -` with the result, and check that the paragraph
   numbers and footnotes run on without a gap.
5. Run `linkcheck.py`. It must end with "0 broken".

## Faithfulness

- Copy the text word for word, with the document's **own** numbering, placeholders and brackets.
- **Keep errors in the source.** Do not correct them; a silent correction shows up later as a change.
- Leave out only page headers, page numbers, line breaks and the table of contents.
- Put a remark of our own in square brackets or in a line marked "Transcription note". `[empty in source]` marks a footnote
  without text.

## Comparing draft and final

```bash
git diff --no-index --word-diff extracts/implementation/<name>_draft.md extracts/implementation/<name>_final.md
```

Put what changed in the table **consulted draft → final text** in [`STATUS.md`](../../STATUS.md) and
[`docs/what-changed.md`](../../docs/what-changed.md), with a link to the paragraph.
