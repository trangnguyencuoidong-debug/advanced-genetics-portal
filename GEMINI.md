# Project Rules — Advanced Clinical Genetics & AI Portal

1. Always read `context.md` before making changes.
2. Strict 100% Language Separation:
   - `docs/en/` MUST be 100% English (zero Vietnamese text).
   - `docs/vi/` MUST be 100% Vietnamese medical prose (zero stray English headings, zero untranslated template labels; only official HGNC gene symbols like *BRCA1*, standard international acronyms with Vietnamese explanation, and proper paper/guideline citations are kept).
3. Never rename or break any of the 36 lesson slugs in `mkdocs.yml`, `mkdocs.vi.yml`, and `study-progress.js` (`EXPECTED_LESSONS`).
4. Keep visuals minimal and scholarly: focus on accurate tables, clean Mermaid diagrams (always quote node labels containing parentheses/brackets/colons), real clinical vignettes, and real scientific citations.
5. Always verify both EN and VI sites with `python build_site.py` (`mkdocs build --strict` for both configs) and inspect Desktop & Mobile in the browser.
