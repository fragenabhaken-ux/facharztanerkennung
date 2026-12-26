# Facharztanerkennung – Hatice

## Objective

Prepare the documentation for the recognition of Hatice's Turkish specialist qualification in emergency medicine (Acil Tıp Uzmanlığı) in Germany.

The initial objective is to translate approximately 100 pages of Turkish medical training documents (PDF scans, in folder original certificates) into German.

Later, the project will also serve to analyse the Turkish specialist training and compare it with German medical training requirements.

## Technical setup

- Private GitHub repository for storage and version control.
- VS Code with Codex as the primary working environment.
- LuaLaTeX (TeX Live 2026) with Arial and babel for Turkish and German. From the document directory run `latexmk -lualatex -synctex=1 main_de.tex main_tr.tex`. LaTeX Workshop builds the corresponding main file on save.
- LaTeX Workshop for automatic compilation and PDF previews within VS Code.
- Markdown for documentation and analysis.
- Python for document processing and automation where useful (if necessary)

## Translation requirements

- Produce complete and accurate German translations.
- Reproduce the original document layout as closely as reasonably possible, including tables, boxes, headings and fonts.
- Maintain a clean, formal appearance. Scan artefacts, background colours and contrast do not need to be reproduced.
- Keep translations easily editable in LaTeX.
- Use consistent German medical terminology across documents.
- Describe stamps and signatures rather than recreating them.
- Explicitly mark illegible text and flag uncertain translations.
- Preserve all original scans without modification.

The translations are unofficial working translations, not certified translations.

## Document organisation

Each document should receive a permanent identifier and a descriptive filename.

For each document, maintain:

- Original Turkish PDF.
- Turkish transcription in LaTeX.
- German translation in LaTeX.
- Compiled German PDF.
- Metadata, including original filename and processing status.

Use shared LaTeX templates and a Turkish–German medical terminology glossary. This glossary will serve a languange unifier both used by human and machine. Changes made by machine have to be confirmed by human.

## Workflow

1. Inspect, classify and organise the original documents.
2. Extract and verify the Turkish text using visual inspection and OCR where useful.
3. Translate the documents into German.
4. Reconstruct their layouts in LaTeX.
5. Compile and visually inspect the resulting PDFs.
6. Verify translations against the original documents.
7. Track progress and unresolved questions.

Initially, test the workflow on a few representative documents before processing the entire collection.

## Future recognition analysis

After translation, the project should support:

- Comparison of Turkish and German specialist training requirements.
- Identification of documented competencies, procedures and training periods.
- Mapping of Turkish certificates to German Weiterbildung requirements.
- Identification of missing qualifications and supporting documents.
- Comparison of potential German Facharzt pathways.
- Assessment of requirements for the Zusatz-Weiterbildung Klinische Akut- und Notfallmedizin.

All assessments should reference the relevant original documents and German regulations. Recognition analysis must remain separate from the translations themselves.

## Data protection

The repository must remain private. Personal documents must be handled confidentially, and original files must not be overwritten.