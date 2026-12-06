# Voxel Max translations

The words in [Voxel Max](https://voxelmax.com), the voxel art and animation app for iPhone, iPad and Mac, in every language it speaks. Anyone can propose a better translation or a new language here. Reviewed changes ship with the next release of the app, and every pull request builds a pack you can open in Voxel Max to see your wording before then.

**Try a language now:** download its `.vmaxlang` file from [Latest translation packs](https://github.com/ndreca/voxelmax-app-translations/releases/tag/packs-latest) and open it on your iPhone, iPad or Mac. It needs Voxel Max 1.5.59 or later. [CONTRIBUTING.md](CONTRIBUTING.md#see-your-translation-in-the-app) explains the preview.

To contribute, read [CONTRIBUTING.md](CONTRIBUTING.md). In short: edit the `<target>` of a string in your language's file, run `python3 tools/check.py languages/<code>.xliff`, and open a pull request with signed-off commits.

## Languages

<!-- languages:start -->
| Language | Native name | File | Translated | Reviewed by a native speaker |
| --- | --- | --- | ---: | ---: |
| Chinese, Simplified | 简体中文 | [`languages/zh-Hans.xliff`](languages/zh-Hans.xliff) | 100.0% | 0.0% |
| French | Français | [`languages/fr.xliff`](languages/fr.xliff) | 99.9% | 0.0% |
| German | Deutsch | [`languages/de.xliff`](languages/de.xliff) | 99.9% | 0.0% |
| Italian | Italiano | [`languages/it.xliff`](languages/it.xliff) | 100.0% | 0.0% |
| Japanese | 日本語 | [`languages/ja.xliff`](languages/ja.xliff) | 100.0% | 0.0% |
| Korean | 한국어 | [`languages/ko.xliff`](languages/ko.xliff) | 99.9% | 0.0% |
| Polish | Polski | [`languages/pl.xliff`](languages/pl.xliff) | 0.1% | 0.0% |
| Portuguese, Brazil | Português (Brasil) | [`languages/pt-BR.xliff`](languages/pt-BR.xliff) | 100.0% | 0.0% |
| Romanian | Română | [`languages/ro.xliff`](languages/ro.xliff) | 100.0% | 0.0% |
| Spanish | Español | [`languages/es.xliff`](languages/es.xliff) | 100.0% | 0.0% |
<!-- languages:end -->

The shipped languages were translated and reviewed by Claude, an AI model, against Apple's own wording in each language. None has been reviewed by a native speaker yet, and that review is the most useful contribution you can make. Polish is started but not shipped.

Each string's `<target>` carries a `state`:

- `translated`: translated and reviewed by Claude;
- `signed-off`: reviewed by a native speaker;
- `needs-review-translation`: changed and waiting for review;
- `new`: no translation yet. A few Siri phrases are `new` on purpose: they are optional extra ways to say a command, and a language may need fewer of them than English.

`python3 tools/stats.py --write` refreshes the table.

## What is here

| Path | Contents |
| --- | --- |
| `languages/` | One XLIFF file per language with every string the app shows: menus, buttons, tooltips, alerts, VoiceOver labels and Settings. |
| `glossary/` | The terms the app uses again and again, and their agreed translation in each language. |
| `style/` | A short style guide per language: how to address the reader, buttons and menu items, punctuation, plurals. |
| `context/` | Screenshots of the main screens in each language on iPhone and iPad, at the largest text size. |
| `source.json` | The Voxel Max version and source commit the catalogues were exported from. |
| `tools/check.py` | The checks every change must pass. |
| `tools/build_pack.py` | Builds `dist/<code>.vmaxlang`, a pack Voxel Max can preview. The format is in [docs/pack-format.md](docs/pack-format.md). |
| `tools/new_language.py` | Starts the catalogue for a new language. |
| `tools/stats.py` | Prints how complete each language is. |
| `tools/sync.sh` | For maintainers: moves catalogues between the app and this repository. |
| `AGENTS.md` | Rules for AI assistants working in this repository. |

## For maintainers

The XLIFF files are generated from the app's String Catalogs: the app, the action descriptions, the storyboards, the Siri phrases, InfoPlist, both extensions and Settings. The tool that reads and writes them lives in the app repository (`scripts/l10n/`), so these commands take the path of an app checkout.

- Export the app's catalogs to `languages/`, copy the glossaries and style guides, update `source.json`, and run the checks:
  `tools/sync.sh export ~/path/to/voxelmax`
- After merging a contribution, import it into the app. The tool rejects unknown strings and any target that fails the placeholder, plural, markup, brand-name or ellipsis checks, and changes nothing if one fails:
  `tools/sync.sh import ~/path/to/voxelmax languages/de.xliff`
  The imported strings stay marked as waiting for review. Add `--check` to only report, or `--signed-off` once a native speaker has approved the change.

## Licence

The translations, glossaries, style guides and English source strings in this repository are licensed under [Creative Commons Attribution 4.0 International (CC BY 4.0)](LICENSE). You may share and adapt them for any purpose, including commercially, as long as you give credit.

Attribution: "Voxel Max translations by ndreca FZE and the Voxel Max translation contributors, CC BY 4.0, https://github.com/ndreca/voxelmax-app-translations".

Every commit carries a Developer Certificate of Origin sign-off; see [CONTRIBUTING.md](CONTRIBUTING.md#sign-off-your-commits).
