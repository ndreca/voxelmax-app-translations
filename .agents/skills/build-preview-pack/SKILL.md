---
name: build-preview-pack
description: Build a .vmaxlang translation pack and tell the contributor how to open it in Voxel Max.
---

# Build a preview pack

1. Check first:
   ```sh
   python3 tools/check.py languages/<code>.xliff
   ```
2. Build:
   ```sh
   python3 tools/build_pack.py <code>
   ```
   This writes `dist/<code>.vmaxlang`. Use `--out <folder>` for another folder. `packVersion` is `local` while there are uncommitted changes.
3. Verify the contents:
   ```sh
   unzip -l dist/<code>.vmaxlang
   ```
   It must list exactly `manifest.json` and `<code>.xliff`.
4. Tell the contributor how to open it:
   - send `dist/<code>.vmaxlang` to the iPhone, iPad or Mac with AirDrop, Files or Mail, open it, and choose **Preview**;
   - or in Voxel Max: **Settings → General → Preview a Translation…**;
   - a banner shows while previewing; **Stop Preview** ends it; nothing is saved.
5. On a pull request, the same packs are in the **translation-packs** artifact of the "Check and build translation packs" check.

The format is in `docs/pack-format.md`.
