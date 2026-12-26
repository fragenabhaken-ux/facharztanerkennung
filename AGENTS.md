# Project instructions

Read README.md and HUMAN.md before working. Keep personal data local and the repository private. Never overwrite anything in original_certificates. Keep recognition analysis separate from unofficial translations.

## Document workflow

- Keep permanent DOC identifiers. Record original filename, scan numbers, side and progress in metadata.yaml. Count PDF pages from 1. Preserve printed numbering separately when visible.
- For DOC-001 run python rotate.py from the document directory with PyMuPDF installed to regenerate the ignored working copy. Only the apostille stays upright. Check page orientation before processing new scans.
- Use paired sections/<chapter>/pNNN_side_tr.tex and _de.tex files included from main_tr.tex and main_de.tex. Use templates/logbook.tex for shared formatting. Keep a matching pNNN_side_original.pdf beside each pair for comparison. Extract one scan without recompression, rotate for reading and set the visible area to the relevant side including marginal marks. Inspect the result and record the path in metadata.yaml. Keep matching single-page pNNN_side_tr.pdf and pNNN_side_de.pdf beside the sources. Refresh both from the corresponding compiled pages after changes and link them in HUMAN.md and metadata.yaml. Add chapters as processed.
- Compare transcription and translation against the scan. Preserve conflicting readings. Mark uncertainty with [?], describe seals and signatures and explicitly mark illegible passages. Keep personal details out of review notes where possible.
- Consult terminology/glossary.csv. Propose terms in HUMAN.md and update the glossary only with explicit human confirmation.
- Use metadata.yaml as the source of truth for review_items. For each handwritten entry, uncertainty or decision, record a stable ID, source location, task, machine_confidence and human_verification.
- Keep machine_confidence fixed at the initial assessment of reading and translation. Use high for clear, medium for plausible but ambiguous and low for materially unclear.
- Start human_verification at pending regardless of confidence. Set it to verified only after explicit human confirmation of that item. Record decisions in YAML and preserve them when reopening changed items as pending.
- Whenever review items change, sync HUMAN.md with YAML. Include exactly one unchecked task per pending ID with its location, initial machine confidence and question. Before refreshing the list, process human-checked boxes and attached decisions. A human check confirms the item as drafted unless a correction is supplied. Preserve partial or ambiguous responses and keep those items pending. Record confirmed decisions in YAML and update affected sources and PDFs. Remove verified tasks from HUMAN.md and retain their YAML records.
- Compile both main files from the document folder and visually check every changed page for missing text, overflow and incorrect glyphs. Use latexmk -lualatex -synctex=1 with Arial. Add a % !TEX root directive to each section. Ask before changing compilers or installing software. Update metadata after each run. Keep partial outputs labelled as excerpts.
- For DOC-001 run python export_pages.py after both main files compile (requires PyMuPDF and PyYAML). Keep the order of pages in metadata.yaml aligned with both main files.
