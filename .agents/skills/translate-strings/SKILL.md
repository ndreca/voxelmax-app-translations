---
name: translate-strings
description: Translate or fix strings in one language's XLIFF catalogue, following its glossary and style guide.
---

# Translate strings

1. Ask which language (`<code>`) and which strings: a list, a section, or untranslated ones.
2. Read `glossary/<code>.md` and `style/<code>.md` in full. They are binding.
3. Find the units. Untranslated ones:
   ```sh
   grep -n -B2 '<target state="new" />' languages/<code>.xliff
   ```
   A known string: search for its English `<source>` text.
4. For each unit, read its `<note>` and, if the meaning or space is unclear, the screenshots in `context/<code>/`. If it is still ambiguous, ask the contributor; don't guess.
5. Edit the `<target>` line in place. An empty target `<target state="new" />` becomes
   `<target state="needs-review-translation">…</target>`. For an existing target, change the text and set the same state.
6. Keep placeholders, markup, line breaks and edge spaces exactly. Use `…`, never `...`. Never touch `<source>`, `id` or `<note>`.
7. For plural units (`|==|plural.one`, `few`, `many`, `other`), write each form for the numbers it covers.
8. Check:
   ```sh
   python3 tools/check.py languages/<code>.xliff
   ```
   It must report `0 problems`. Compare `note` lines against the screenshots and shorten where needed.
9. Show the contributor `git diff` so they can read every string before committing. Then follow `prepare-pr`.
