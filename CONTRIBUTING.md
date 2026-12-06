# Contributing

This guide is for anyone who speaks a language well and wants Voxel Max to read well in it: fixing a word, reviewing a whole language, or starting a new one. You don't need to write code.

To suggest a fix without editing files, open a [Translation problem](https://github.com/ndreca/voxelmax-app-translations/issues/new?template=translation-problem.yml) issue with the screen, the current wording and your suggestion.

## The files

| Path | What it is |
| --- | --- |
| `languages/<code>.xliff` | Every string the app shows, in one language. This is the file you edit. |
| `glossary/<code>.md` | The agreed translation of terms the app uses again and again. Binding. |
| `style/<code>.md` | How to address the reader, write buttons, punctuate and handle plurals. Binding. |
| `context/<code>/` | Screenshots of the main screens on iPhone and iPad at the largest text size. |
| `tools/check.py` | The checks every change must pass. |
| `tools/build_pack.py` | Builds a pack you can open in Voxel Max to see your translation. |

`<code>` is the language code in the file name, such as `de`, `pt-BR` or `zh-Hans`. The [README](README.md#languages) lists every language.

## Edit a translation

Each string is a `<trans-unit>`:

```xml
<trans-unit id="Done" xml:space="preserve">
  <source>Done</source>
  <target state="translated">Fertig</target>
  <note>The label of a button that dismisses a view controller.</note>
</trans-unit>
```

- `<source>` is the English. Never change it.
- `<target>` is your language. This is the only text you change.
- `<note>`, when present, says where the string appears or what it means. Read it before translating.
- `state` records the review status. When you change a target, set `state="needs-review-translation"`.

To find a string, search for its English text or for the words you see in the app. For how much room a string has, open the screenshots in `context/<code>/`.

You can edit the file in a plain text editor or in any tool that reads XLIFF 1.2, such as Poedit, OmegaT or Xcode.

## Rules

- Keep placeholders exactly: `%@`, `%lld`, `%1$@`, `${applicationName}` and so on. You may reorder them with numbered forms (`%1$@`, `%2$@`).
- Keep markup such as `<bold>…</bold>`, line breaks, and leading or trailing spaces.
- End with the ellipsis character `…` when the English does. Never use three dots.
- Keep these names as they are: Voxel Max, Foundry, MagicaVoxel, Qubicle, VoxEdit, Blockbench, iCloud, Apple Pencil, and the formats VMAX, VOX, QB, GLTF, GLB, OBJ, FBX, STL, USDZ, DAE, SCNZ, PNG and MP4.
- Use Apple's own wording for your language wherever the system has a term (Undo, Share, Export, Settings and so on), and the terms in `glossary/<code>.md`.
- Follow `style/<code>.md` for the form of address, capitalisation and punctuation.
- Keep buttons, menu items and tab titles short. Text that doesn't fit is cut off, which we don't ship.
- Plural strings have one unit per plural form of your language (`|==|plural.one`, `plural.few`, `plural.many`, `plural.other`). Each must read correctly for the numbers it covers.
- Siri phrases (`|==|phrase.N`) are alternative ways to say a command. Your language may need fewer than English; leave the extra ones empty.
- Change only the strings you mean to change. Don't reformat or re-save the whole file in a way that rewrites other lines.

## Check your change

```sh
python3 tools/check.py languages/<code>.xliff
```

It must report `0 problems`. Lines starting with `note` are hints about length: check the screenshots to see whether the text fits.

## Sign off your commits

Every commit must be signed off. Commit with `git commit -s`, which adds a line such as:

```
Signed-off-by: Your Name <you@example.com>
```

The email must match the commit's author. By signing off you agree to the [Developer Certificate of Origin 1.1](https://developercertificate.org): you wrote the change, or have the right to submit it, and you agree it is published under this repository's licence, [CC BY 4.0](LICENSE).

These translations ship inside Voxel Max. The sign-off is a short, public record that each contribution may be shipped and shared under CC BY 4.0, without a separate agreement. Contributors are credited in the app's Acknowledgements.

A pull request check fails if a commit lacks a matching sign-off. To fix your last commit: `git commit --amend -s --no-edit`. To fix several: `git rebase --signoff main`, then `git push --force-with-lease`.

## Open a pull request

Fork the repository on GitHub (or run `gh repo fork --remote`), push your branch to your fork, and open the pull request from there. Editing a file on github.com forks it for you.

Keep one language per pull request. In the description, say in one line per string what was wrong and what it says now. The template lists the rest.

Then:

1. The checks run on your pull request and must pass.
2. Another speaker of the language reviews the change on the pull request. You answer or update it.
3. A maintainer merges it once it is approved.
4. The change ships in the next release of Voxel Max, after a check that no screen cuts it off.

## See your translation in the app

Packs for every language, built from `main`, are always on the [Latest translation packs](https://github.com/ndreca/voxelmax-app-translations/releases/tag/packs-latest) release. Every pull request also builds packs with its own changes, so you can see your wording on your own device before it merges.

Previewing needs Voxel Max 1.5.59 or later.

1. Download `<code>.vmaxlang` for your language:
   - **What's on `main`:** from the [Latest translation packs](https://github.com/ndreca/voxelmax-app-translations/releases/tag/packs-latest) release.
   - **Your pull request:** in its checks list, choose **Details** next to **Check and build translation packs**, then **Summary**, and download **translation-packs** from **Artifacts** at the bottom of the page (you need to be signed in to GitHub). Unzip it; it holds one `<code>.vmaxlang` file per language.
2. Send the file to your iPhone, iPad or Mac with AirDrop, Files or Mail.
3. Open the file. Voxel Max asks "Preview Polski · Polish Translation?" (with your language's name) and shows how many strings the pack translates. Choose **Preview**.
4. Close and reopen Voxel Max (on a Mac, choose **Relaunch Now**). The app then shows the pack's wording.

You can also add a pack from inside the app: **Settings → General → Preview a Translation…**

The pack stays installed until you remove it, and works for languages Voxel Max doesn't ship yet. A banner on every screen names the language. Its menu has:

- **Highlight Untranslated:** marks text still showing the shipped wording with ⟦ ⟧.
- **Show Issues:** lists strings left out because they failed the checks, for example a missing or changed placeholder.
- **Remove Translation Pack:** removes the pack.

Highlight Untranslated and Remove Translation Pack take effect the next time Voxel Max opens. Opening a second pack replaces the first. If Voxel Max closes unexpectedly while a pack is active, it removes the pack the next time it opens and tells you.

To build a pack on your computer instead:

```sh
python3 tools/build_pack.py <code>
```

This writes `dist/<code>.vmaxlang`.

Some text can't be previewed, because the system reads it before Voxel Max starts or outside the app:

- the app's name and permission prompts (from `Info.plist`)
- Siri phrases
- the Quick Look preview and thumbnail extensions
- the launch screen
- standard system menus and dialogs

## Using an AI assistant

You may use an AI assistant to help, but you are responsible for every string: read and correct each one. Machine translation pasted in without review isn't accepted. [AGENTS.md](AGENTS.md) holds the rules for assistants working in this repository; point yours at it. Add a line to each commit message naming the tool:

```
Assisted-by: <tool name>
```

## Add a language

1. Open a [New language request](https://github.com/ndreca/voxelmax-app-translations/issues/new?template=new-language.yml) issue with the language, its code, and who will translate and review.
2. Create the catalogue: `python3 tools/new_language.py <code>`. It writes `languages/<code>.xliff` with every English string, empty targets and your language's plural forms. If the code is unknown, add it to `tools/languages.py` first.
3. First pull request: the catalogue plus `glossary/<code>.md` and `style/<code>.md`, following the existing ones. A second speaker of the language approves the glossary and style guide before the full translation starts.
4. Translate in further pull requests, a section at a time, and preview each with a pack.
5. Before the language ships, every screen is checked on iPhone, iPad and Mac so no text is cut off.

Polish is started: `languages/pl.xliff` has five strings translated, and `glossary/pl.md` and `style/pl.md` are stubs waiting for a Polish speaker.

## What we can't accept

- Changes to the English text. If the English is wrong or unclear, open a [Translation problem](https://github.com/ndreca/voxelmax-app-translations/issues/new?template=translation-problem.yml) issue.
- Machine translation pasted in without review.
- Changes to a language you weren't asked to touch.

## Licence

The translations, glossaries, style guides and English source strings are licensed under [Creative Commons Attribution 4.0 International (CC BY 4.0)](LICENSE). Every commit carries a DCO sign-off, as described above.
