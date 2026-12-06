---
name: start-new-language
description: Create the XLIFF catalogue, glossary and style guide for a language Voxel Max does not have yet.
---

# Start a new language

1. Confirm the language code (for example `pl`, `pt-PT`, `zh-Hant`) and that `languages/<code>.xliff` doesn't exist.
2. If the code isn't in `tools/languages.py`, add a line with its English name, its name in the language itself, and its CLDR plural categories, in the same form as the others.
3. Create the catalogue:
   ```sh
   python3 tools/new_language.py <code>
   ```
   It copies every English string with an empty target and writes one plural unit per category of the language.
4. Create `glossary/<code>.md` and `style/<code>.md`. Follow the headings of `glossary/de.md` and `style/de.md`. Start each with a bold line saying it is a stub until a second speaker reviews it. Fill in only terms you are sure of.
5. Check and build:
   ```sh
   python3 tools/check.py languages/<code>.xliff
   python3 tools/build_pack.py <code>
   ```
6. Remind the contributor to open a "New language" issue naming who translates and who reviews. Then follow `prepare-pr`.
