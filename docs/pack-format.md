# Translation pack format (.vmaxlang)

A translation pack lets Voxel Max preview one language from this repository without a new build of the app. `tools/build_pack.py <code>` writes it to `dist/<code>.vmaxlang`. Voxel Max 1.5.59 and later can open packs.

## Layout

A `.vmaxlang` file is a zip archive with exactly two entries, at the top level, in this order:

| Entry | Contents |
| --- | --- |
| `manifest.json` | The manifest described below, UTF-8 JSON. |
| `<code>.xliff` | `languages/<code>.xliff`, byte for byte. |

There are no folders. Entries are deflated and carry the fixed timestamp 1980-01-01 00:00.

## manifest.json

```json
{
  "format": 1,
  "language": "pl",
  "name": "Polski",
  "appVersion": "1.5.59",
  "packVersion": "3f2c1ab",
  "contributors": ["Jan Kowalski"],
  "created": "2026-12-06T10:00:00Z"
}
```

| Field | Type | Meaning |
| --- | --- | --- |
| `format` | number | Pack format version. Always `1`. |
| `language` | string | The language code. Matches the XLIFF file name and its `target-language`. |
| `name` | string | The language's name in that language, from `tools/languages.py`. |
| `appVersion` | string | The Voxel Max version the XLIFF was exported from, from `appVersion` in `source.json`. |
| `packVersion` | string | The short git commit of this repository the pack was built from, or `local` when the working tree has uncommitted changes. |
| `contributors` | array of strings, optional | Names of the git authors of `languages/<code>.xliff`, sorted, without email addresses. Left out when there are none. |
| `created` | string | When the pack was built, ISO 8601 in UTC. |

## How Voxel Max reads it

Voxel Max opens a pack from the Files app, AirDrop, Mail or **Settings → General → Preview a Translation…**. It rejects a pack whose entries are inside folders, whose `format` isn't `1`, or whose `language` doesn't match the XLIFF. Strings that would break the app, such as ones with mismatched placeholders, are left out and listed under **Show Issues**. Strings added to the app after `appVersion` show the shipped text.
