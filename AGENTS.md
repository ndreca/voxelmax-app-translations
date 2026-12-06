# AGENTS.md

Instructions for AI assistants helping someone translate Voxel Max in this repository. Read [CONTRIBUTING.md](CONTRIBUTING.md) as well; it is written for the human contributor you are helping.

## Layout

| Path | Contents |
| --- | --- |
| `languages/<code>.xliff` | XLIFF 1.2 catalogue for one language. Each `<trans-unit>` has `<source>` (English), `<target>`, and sometimes `<note>`. |
| `glossary/<code>.md` | Agreed terms for the language. |
| `style/<code>.md` | Style guide for the language. |
| `context/<code>/` | Screenshots of the main screens on iPhone and iPad. |
| `source.json` | App version and commit the catalogues were exported from. |
| `tools/check.py` | Checks placeholders, markup, line breaks, protected names and ellipses. |
| `tools/build_pack.py` | Builds `dist/<code>.vmaxlang` for previewing in the app. |
| `tools/new_language.py` | Creates the catalogue for a new language. |
| `tools/languages.py` | Language names and plural categories. |
| `.agents/skills/` | Step-by-step procedures for common tasks. |

## Rules

1. Change only `<target>` text and its `state` attribute. Never change `<source>`, `id`, `<note>`, file order or any other language's file unless the contributor asks for that language.
2. Keep placeholders (`%@`, `%lld`, `%1$@`, `${applicationName}`), markup, line breaks and leading or trailing spaces exactly. Positional forms (`%1$@`, `%2$@`) may reorder them.
3. `glossary/<code>.md` and `style/<code>.md` are binding. Where they are silent, use Apple's own wording for that language.
4. Never invent context. Use the `<note>` in the unit and the screenshots in `context/<code>/`. If a string is still ambiguous, say so to the contributor instead of guessing.
5. Set `state="needs-review-translation"` on every target you change. Never set `signed-off`; only a native-speaker reviewer does that.
6. Don't reformat, re-indent or re-serialise a catalogue. Edit the target lines in place so the diff shows only real changes.
7. Keep pull requests small: one language each, one topic or section at a time.
8. `python3 tools/check.py languages/<code>.xliff` must report `0 problems` before you commit. Treat `note` lines as length warnings to check against the screenshots.

## Preview pack

```sh
python3 tools/build_pack.py <code>
```

This writes `dist/<code>.vmaxlang`. The format is in [docs/pack-format.md](docs/pack-format.md). Every pull request also builds packs for all languages; see CONTRIBUTING.md, "See your translation in the app".

## Commits

The human contributor signs off every commit (`git commit -s`) under the [Developer Certificate of Origin](https://developercertificate.org) and is responsible for every string. Never sign off on their behalf with an identity that isn't theirs. Disclose your help with a trailer in each commit message:

```
Assisted-by: <tool name>
```

## Skills

Procedures in `.agents/skills/`:

- `translate-strings`: translate or fix strings in one language.
- `review-translation`: review a language or a pull request against the glossary and style guide.
- `start-new-language`: create the catalogue, glossary and style guide for a new language.
- `build-preview-pack`: build a `.vmaxlang` and explain how to open it.
- `prepare-pr`: check, commit with sign-off and open the pull request.
