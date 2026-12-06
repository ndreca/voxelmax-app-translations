---
name: review-translation
description: Review changed or existing strings in one language against the glossary, style guide, notes and screenshots.
---

# Review a translation

1. Get the change:
   - a pull request: `gh pr checkout <number>`, then `git diff main...HEAD -- languages/<code>.xliff`
   - local work: `git diff -- languages/<code>.xliff`
2. Confirm only `<target>` text and `state` changed, only in `languages/<code>.xliff` (plus glossary or style files if the PR is about them). Flag any change to `<source>`, `id`, `<note>`, another language, or reformatted lines.
3. Read `glossary/<code>.md` and `style/<code>.md`. For each changed unit check:
   - meaning matches the English and the `<note>`;
   - glossary terms and Apple's wording are used;
   - form of address, capitalisation, quotes and punctuation follow the style guide;
   - plural forms read correctly for their numbers;
   - length fits, judged against `context/<code>/`.
4. Run:
   ```sh
   python3 tools/check.py languages/<code>.xliff
   ```
5. Report one line per problem: the unit `id`, what is wrong, and a suggested target. Say clearly which points you are unsure of; a native speaker decides.
6. Never mark targets `signed-off` yourself.
