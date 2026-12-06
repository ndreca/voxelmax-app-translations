# Romanian (ro) style guide

Voxel Max speaks Romanian the way Apple's own iOS, iPadOS and macOS system apps do. When in doubt, copy the wording of the Romanian system UI (Configurări, Poze, Fișiere, Finder menus) rather than Android or Windows conventions.

## Form of address and verb mood
- Formal address, second person plural ("dumneavoastră"), as Apple does everywhere in Romanian: "Doriți să ștergeți scena?", "Puteți alege un alt nume.", "Introduceți un nume". Never the informal "tu" forms ("Anulează", "Șterge", "Alege") that Google and Android use.
- Buttons, menu items, toolbar commands and VoiceOver actions use the formal imperative: Anulați, Ștergeți, Partajați, Exportați, Duplicați, Redenumiți, Copiați, Lipiți, Afișați/Ascundeți. Reason: this is exactly Apple's Romanian pattern (Cancel = Anulați, Share = Partajați, Duplicate = Duplicați), so the app reads like the system around it.
- Labels, headers, segment and tab titles, settings rows and picker values are nouns or adjectives, not verbs: "Export" (section) vs "Exportați" (command), "Redare" (Playback) vs "Redați" (Play), "Selecție" vs "Selectați".
- VoiceOver hints "Activate to …" become "Activați pentru a …".
- Descriptions and tooltips are full sentences in the same formal register ("Trageți pentru a ajusta valoarea.").
- English descriptions in the third person ("Creates a new scene", "Opens the project", Shortcuts intent descriptions, hints like "Discards this take") stay third person indicative: "Creează o scenă nouă", "Deschide proiectul", "Renunță la această dublă".
- VoiceOver announcements of a finished action use participle + noun: "Copied %lld keys" = "%lld chei copiate"; "Added to selection" = "Adăugat la selecție".

## Articles in commands
- Command acting on an existing, specific item: definite article. "Copiați cheia", "Ștergeți scena", "Redenumiți animația".
- Command that creates or adds something new: bare noun. "Adăugați cheie", "Adăugați marcaj", "Scenă nouă", "Animație nouă".
- Counted commands use the count form: "Copiați %lld chei", "Ștergeți %lld de chei".

## Capitalisation
- Sentence case everywhere: only the first word and proper names are capitalised ("Selectați tot", "Configurări animație", "Ajutor Foundry"). English Title Case is never carried over.
- Labels deliberately in ALL CAPS in English stay in ALL CAPS ("MOD OBIECT").
- After a colon or the "·" separator, continue in the case the sentence needs; a new label after "·" starts with a capital as in English. The same holds for option labels joined by " - " ("Turbo - Rapid, precizie redusă", "Presiune - Ridicată").

## Punctuation
- Quotes: Romanian „…” (U+201E, U+201D) around names and placeholders: „%@”. Nested quotes: «…».
- Control, menu, setting and location names quoted inside running text are always in „…”, so two imperatives never sit side by side: "Atingeți „Finalizați”", "Folosiți „Salvați o copie…”", "Accesați „Șterse recent”", "glisorul „Netezime”". Keep the control name in its exact UI form; never inflect it ("urma redarea animației", not "urma Redarea").
- The number sign "#" before an index is written "nr.": "Material nr. %@", "Cameră nr. %@". Keep "#" only for hex colour codes.
- Ellipsis: always the single character "…" (U+2026) attached to the word, no space: "Configurări…", "Se încarcă…". If the English ends with "…", the Romanian ends with "…". Menu items that open a dialog keep the "…".
- Diacritics: comma-below ș ț Ș Ț (U+0219, U+021B, U+0218, U+021A) only, never the cedilla forms ş ţ. Always write ă, â, î with diacritics.
- Dashes, "·", "→", "×" and "–" in ranges are kept as in the English.
- No space before ? ! : ; (unlike French).

## Progress and status text
- Ongoing work follows Apple's Romanian pattern "Se + verb, 3rd person…": "Se încarcă…", "Se exportă…", "Se salvează…", "Se deschide proiectul…", "Se calculează…".
- Finished state: past participle agreeing with the noun: "Salvat", "Scenă ștearsă", "Cheile nu au fost mutate".
- "X Not Changed" titles: "X nu a fost modificat(ă)" or "X nemodificat(ă)" when space is short.

## Numbers, units, plurals
- Placeholders are formatted by the system (decimal comma, dot thousands). Literal numbers in text use the decimal comma: "0,05".
- Units stay as in the English: s, fps, px, °, %. Write a space between number and unit where the English has one.
- CLDR plural categories for ro: one = 1; few = 0, 2–19 (and 101–119 …); other = 20 and more. The other form needs "de" between number and noun: one "%lld cheie", few "%lld chei", other "%lld de chei". Adjectives agree: "%lld cheie selectată", "%lld chei selectate", "%lld de chei selectate".
- When an English string has a count but no plural forms, avoid agreement with a label and colon: "Chei: %lld", "Animații: %lld", or put the noun first. A counted command without plural forms puts the count in parentheses: "Copy %lld Keys" = "Copiați cheile (%lld)". Durations listed in menus use the unit symbol ("%g s"), never "%g secunde" (30 needs "de").
- Imperial sizes in help text become metric ("3 in (8 cm)" = "8 cm", "6 ft" = "1,8 m").
- Placeholders whose gender or case is unknown (%@ names) must not need agreement: prefer "pentru %@", "de la %@", "%@:" or a noun in front ("Axa %@", "Valoarea %@", "Canalul %@"). Never inflect a placeholder.
- Reorder placeholders only with positional forms (%1$@, %2$@).
- A literal "%" followed by a space and d, i, u, x, f, g, e, s or c reads as a placeholder ("25% din" = "% d"). Put the percentage last ("Pensulă la 25%") or write "25 la sută" in sentences.

## Keyboard shortcuts
- Keep the glyphs ⌘ ⌥ ⇧ ⌃ and key caps exactly. Spelled-out keys: Spațiu, Tab, Esc, Retur, Săgeată stânga/dreapta.
- "Drag", "Tap", "Click" in hints: Trageți, Atingeți, Faceți clic; "double-tap" = atingeți de două ori; "pinch" = ciupiți; "two-finger" = cu două degete.

## English terms
- Never translate product and format names: Voxel Max, Foundry, MagicaVoxel, Qubicle, VoxEdit, Blockbench, VMAX, VOX, QB, GLTF/glTF, GLB, OBJ, FBX, STL, USDZ, DAE, SCNZ, PNG, MP4, iCloud, Apple Pencil, Replicate, Finder, Siri, Image Playground, Mail.
- Apple system names in Romanian: Photos = Poze, Files = Fișiere, Settings = Configurări, Shortcuts (app) = Scurtături.
- Industry terms kept in English because Romanian 3D users know them that way: Raytracing, Wireframe, Rig, Bézier, Octree, EDR, IK (cinematică inversă when spelled out), pixel art, glTF node/TRS in developer errors.
- AR: "realitate augmentată" in sentences, "AR" in short labels.
- "Key" (animation key) = cheie / chei. "Keyframe" spelled out = cadru cheie / cadre cheie. "Frame" = cadru; the short "F12" frame label stays "F12".

## Length
- Menu items, buttons, segments, column headers and toolbar labels: aim for ≤ 1.3× the English. Drop articles and use the shorter synonym ("Deselectați" instead of "Anulați selecția", "sens orar" instead of "în sensul acelor de ceasornic").
- Use a noun phrase without "de" chains where clear: "Configurări animație", "Dimensiune pensulă".
- Tooltips, alerts and help text may be full sentences; keep them direct.

## Settled wording to reuse
- Undo = Infirmați, Redo = Refaceți (Apple's Romanian macOS strings); "Undo %@" = "Infirmați %@". Cancel stays Anulați, so the two never clash.
- Cancel = Anulați, Done = OK (Apple uses OK for Done in Romanian), OK = OK, Continue = Continuați, Retry = Reîncercați, Discard = Renunțați.
- Show / Hide = Afișați / Ascundeți; Shown / Hidden = Afișat / Ascuns.
- On / Off values = Activat / Dezactivat.
- View menu title = Vizualizare, as in Apple's Romanian menus; a named view mode is also Vizualizare ("Vizualizare prezentator").
- Navigation Back = Înapoi; camera face Back = Spate; Front = Față.

## Editor tools, modes and toggles
- Tool and mode names in the object and scene editors (the toolbar tool list, the object tool menu, drawing modes) are nouns, because the same strings also appear as action names after "Anulați %@" and in the toolbar HUD: "Ștergere - Culoare", "Selectare - Extindere", "Mod fețe - Adiacent". Context-menu and asset-menu commands stay imperative ("Oglindiți obiectul…", "Centrați tot").
- In "Name - Value" labels the value agrees with the head noun: "Umbre - Dezactivate", "Contur - Dezactivat", "Presiune gamă - Ridicată", "Ajutoare vizuale - Principale".
- macOS tooltip variants say "Faceți clic" / "Faceți dublu clic" even where the English macOS string still says "Tap".
- Instructions for a long press use Apple's "Țineți apăsat pe …"; the setting label is "Apăsare lungă".

## Settings screen
- Rows whose English is a verb ("Show Touches", "Simulate Save Failure") become nouns ("Afișare atingeri", "Simulare eroare de salvare"), except where the app already names the same toggle as a command ("Use Magic Mouse" = "Folosiți Magic Mouse"). Action rows stay commands ("Restaurați valorile implicite").
- A setting keeps the exact name its app toggle uses ("Editare volum", "Editare fețe", "Comutare proiecție", "SN netede", "MC fațetat"). Picker values agree with the row title ("Umbre" → "Dezactivate", "Contur" → "Dezactivat").
- "When enabled/disabled, …" in Settings subtitles and tooltips: "Când opțiunea este activată/dezactivată, …", which avoids agreement with the setting name.
