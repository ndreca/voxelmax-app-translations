---
name: prepare-pr
description: Check a translation change, commit it with a DCO sign-off and an Assisted-by trailer, and open a pull request.
---

# Prepare a pull request

1. Make sure the change touches one language only:
   ```sh
   git status --short
   git diff --stat
   ```
2. Check:
   ```sh
   python3 tools/check.py languages/<code>.xliff
   ```
   It must report `0 problems`.
3. Have the contributor read the full `git diff`. They are responsible for every string.
4. Work on a branch, not `main`:
   ```sh
   git switch -c <code>-<short-topic>
   ```
5. Commit with the contributor's own sign-off and disclose your help:
   ```sh
   git add languages/<code>.xliff
   git commit -s -m "<Language>: <what changed>" -m "Assisted-by: <tool name>"
   ```
   The sign-off must match the commit author. Never use an identity that isn't the contributor's.
6. If the contributor can't push to `ndreca/voxelmax-app-translations` (most can't), fork first. This makes the fork `origin` and the original `upstream`:
   ```sh
   gh repo fork --remote
   ```
   Then push and open the pull request:
   ```sh
   git push -u origin HEAD
   gh pr create --fill
   ```
   Fill in the template: the language, one line per changed string, and the checklist.
7. After the checks finish, point the contributor to the **translation-packs** artifact to preview the change (see `build-preview-pack`).
