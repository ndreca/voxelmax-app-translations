# Voxel Max style guide · German (de)

Model: Apple's own German UI in iOS, iPadOS and macOS (Finder, Fotos, Keynote, Motion, Final Cut Pro) and the German Apple Support pages. When in doubt, write what an Apple system app would show. Terms live in `glossary/de.md`.

## Form of address
- Address the user with "du" (lower case: du, dein, dich, dir), as Apple's German system UI and Support pages do ("Mithilfe bestimmter Tastenkombinationen kannst du …", "Wähle „Format“ > „Formen und Linien“"). Never "Sie"/"Ihr"; machine drafts that use "Sie" are rewritten.
- Instructions use the du-imperative: "Wähle …", "Tippe auf „Fertig“.", "Klicke …", "Ziehe …", "Gib einen Namen ein.", "Öffne und sichere das Projekt …".
- Descriptions of what a control or intent does stay third person: "Öffnet den Asset-Manager …", "Erstellt eine neue Szene."
- VoiceOver hints "Activate to …" become "Aktivieren, um …" ("Aktivieren, um diesen Keyframe auszuwählen"). Gesture hints follow Apple's infinitive hint pattern: "Zum Zurücksetzen doppeltippen.", "Ziehen, um die Größe zu ändern." Announcements of a finished action use the participle: "Zur Auswahl hinzugefügt", "%lld Keyframes kopiert".
- Validation messages address the user: "Gib einen Namen ein", "Gib einen Frame von 0 bis %lld ein"; a hover title that names the action uses the infinitive ("Genauen Frame eingeben").
- Tooltips and 💡 hints (`ToolTip` keys) describe the control in the third person, even when the English is imperative or passive: "Radiert alle Voxel.", "Verschiebt die Abspielposition der Animation um einen Frame zurück.", "Verkleinert die Auswahl." A sentence that tells the user how to do something stays du-imperative: "Drücke und ziehe, um …", "Tippe erneut auf das Symbolleistenelement, um …", "Du kannst einen Drehpunkt wählen, indem du …". 💡 sits directly before the first word, no space, as in the English. The toolbar control is "Symbolleistenelement"; Mac right-click is "Führe einen Sekundärklick auf … aus"; Shift in prose is "Umschalttaste".

## Buttons, menu items, toolbar and segment titles
- Commands use the infinitive with the object first, as Apple does: "Kopieren", "Szene löschen", "Keyframe hinzufügen", "Exportieren …", "Auswahl aufheben". Never the imperative ("Lösche") or "Sie"-form in a button.
- Labels, column headers, section and tab titles are nouns: "Wiedergabe", "Interpolation", "Bildrate", "Vorschaubereich".
- German infinitives also work as nouns, so tool and mode names that appear in menus, the toolbar HUD and undo names use the bare infinitive or a noun: "Malen - Farbe", "Radieren - Alles", "Flächenmodus - Angrenzend". The value after " - " starts with a capital letter, as a list value: "Druck - Hoch", "Querformat - 16:9", "Schatten - Weich".
- Toggle values: Ein / Aus. States: Aktiviert / Deaktiviert, Eingeblendet / Ausgeblendet, Ausgewählt.
- Show / Hide in commands: Einblenden / Ausblenden ("Eigenschaften einblenden"), as in macOS menus. Show in Finder = "Im Finder zeigen".
- Settings toggles may use an infinitive phrase as Apple Settings does ("Bewegung reduzieren"), or a noun.
- A Settings row and the matching app control use the same German name ("Bloom", "Anti-Aliasing", "Tooltips", "Integrierter Farbeditor", "Auf Hilfsebene beschränken"). Switch rows that show something use "X anzeigen" ("Beispielszenen anzeigen"). Settings footers (`.tooltip`) are du-form sentences and mirror the English final period: "Wenn die Option an ist, …", "Doppeltippe im Szeneneditor auf ein Objekt, um es zu bearbeiten".
- On/off action names: "Bloom - Ein", "Kontur - Aus"; per-axis toggles compound the axis letter: "X-Spiegelung - Ein", "Y-Dehnung - %@"; the "All" variant is plural: "Alle Spiegelungen", "Alle Dehnungen".
- "New X" = "Neue Szene", "Neues Objekt", "Neue Animation". Alert questions: "Szene löschen?", "„%@“ löschen?".
- Turn On/Off X: "X aktivieren" / "X deaktivieren" ("IK aktivieren").

## Apple terms (fixed)
Widerrufen / Wiederholen (Undo / Redo), Ausschneiden, Kopieren, Einsetzen (Paste), Duplizieren, Löschen (Delete), Entfernen (Remove), Alles auswählen, Umbenennen, Teilen, Exportieren / Importieren, Einstellungen, Abbrechen, Fertig, OK, Fortfahren (Continue), Weiter (Next), Zurück (navigation Back), Überspringen, Erneut versuchen, Verwerfen, Schließen, Öffnen, Beenden, Suchen, Vergrößern / Verkleinern (Zoom In / Out), Vollbild, Symbolleiste, Seitenleiste, Ohne Titel (Untitled), Zuletzt gelöscht, Übersicht (Quick Look), Fotos, Dateien.
- Save: Apple writes "Sichern" for saving a document, copy, preset or recording ("Sichern", "Kopie sichern", "Sichern unter …", "Nicht sichern", "Bild sichern"). "Speichern"/"Speicher" only for storage ("Speicherort", "Speicherplatz", "in iCloud speichern").
- Menu bar names: File = Ablage, Edit = Bearbeiten, View = Darstellung, Window = Fenster, Help = Hilfe. A named view or mode is "Ansicht" ("Präsentationsansicht", "Timeline-Ansicht").
- Move objects, keys, the camera = "Verschieben"; moving a file to a folder = "Bewegen".

## Progress and status
- Ongoing work uses Apple's passive pattern with the ellipsis: "Wird geladen …", "Wird exportiert …", "Wird gesichert …", "Wird verarbeitet …", "Wird gerendert …", "Wird vorbereitet …". With a subject: "Projekt wird geöffnet …", "Bilder werden ausgerichtet …". Never a bare noun or "Laden..." for progress.
- Finished states use the participle: "Gesichert", "Kopiert", "Fehlerdetails kopiert".
- Alert titles of the form "Keys Not Moved", "Animation Not Duplicated": "Keyframes nicht verschoben", "Animation nicht dupliziert".
- Failures in sentences: "… konnte nicht … werden." / "… kann nicht … werden."
- Validation: "Gib einen Namen ein.", "Wähle eine Geschwindigkeit zwischen 0,05 und 20."

## Capitalisation and word formation
- German grammar decides: nouns capitalised, everything else lower case. English Title Case is never copied ("Ausgewählte Keyframes kopieren", "Nur animierte Kanäle").
- Prefer one compound word to an English-style word chain: "Animationseinstellungen", "Pinselgröße", "Szenenordner". Join English words, abbreviations and digits with a hyphen: "Asset-Manager", "Timeline-Ansicht", "IK-Ziel", "glTF-Knoten", "3D-Export", "MP4-Video". Never leave a bare space inside a compound ("IK Ziel", "glTF Knoten").
- Placeholders are not inflected. Axis letters may be compounded ("%@-Achse"); for names that can contain spaces, put the noun first ("Kanal %@", "Animation %@", "für %@").

## Punctuation
- Quotes: „…“ (U+201E, U+201C) for UI names, menu items and user content: Tippe auf „Fertig“. „%@“ löschen? Nested: ‚…‘.
- Ellipsis: the single character … (U+2026), never three dots. Apple German puts a no-break space (U+00A0) before it in menu items and progress text: "Exportieren …", "Sichern unter …", "Wird geladen …". If the English ends with …, the German ends with … too. Ranges written with … in English ("%.0f…%.0f°") stay as in English.
- Keep separators exactly as in the English: " · ", " → ", "/", "%@ - %@". The " - " (hyphen with spaces) in VXActionDescription names is used by code to build Siri and search names; never turn it into a dash. Ranges "0–%lld" keep the en dash without spaces.
- Mirror the English final period: fragments, labels and developer errors without a period stay without; full sentences that end with a period in English end with one in German.
- No space before ? ! : ;.

## Numbers and units
- Placeholders are formatted by the system (decimal comma). Literal numbers in text use the German decimal comma ("0,05").
- A no-break space (U+00A0) separates a number from its unit: "%.2f s", "%@ fps", "%lld %%". Units stay Latin: s, fps, px, °, %, MB, cm.
- The frame shorthand "F%@" stays as in English.

## Plurals
- CLDR for de: one = exactly 1, other = everything else (0, 2, 1,5 …). Write both forms in full: "%lld Keyframe" / "%lld Keyframes", "%lld Kanal" / "%lld Kanäle", "%lld Objekt ausgewählt" / "%lld Objekte ausgewählt". "Voxel" has the plural "Voxel".
- When the English has a count but no plural forms, use a label with a colon ("Keyframes: %lld") or a form that reads for every number.

## Keyboard and gestures
- Keep glyphs exactly (⌘ ⌥ ⇧ ⌃ ⌫ ↩︎ ⎋). In prose use Apple's key names: Befehlstaste, Wahltaste, Umschalttaste, Control-Taste, Zeilenschalter, Rückschritttaste, Esc-Taste, Leertaste, Tabulatortaste, Pfeiltasten; combinations as Apple Support writes them: "Befehlstaste-Z".
- Gestures: tippen, doppeltippen, berühren und halten, ziehen, streichen, mit zwei Fingern ziehen, auseinander-/zusammenziehen (pinch); Mac: klicken, doppelklicken, Sekundärklick.
- Gesture names in labels are nominal infinitives: "Doppeltippen - Volumen bearbeiten", "Berühren und halten - Fläche bearbeiten", "Gesten - Berühren und halten" (never "Langes Drücken" or "Lange Presse"). Tooltips for gesture options: "Wenn aktiviert, kannst du auf ein Objekt doppeltippen, um es zu bearbeiten."

## English terms left in Latin
- Never translate: Voxel Max, Foundry, MagicaVoxel, Qubicle, VoxEdit, Blockbench, VMAX, VOX, QB, GLTF/glTF, GLB, OBJ, FBX, STL, USDZ, DAE, SCNZ, PNG, MP4, iCloud, Apple Pencil, Replicate, Finder, Siri, Magic Mouse, Image Playground.
- Industry terms German 3D and animation users know in English (Apple Motion uses several of them): Voxel, Keyframe, Timeline, Frame, Clip, Marker, Rig, Pose, Asset, Mesh, Gizmo, Bloom, Raytracing, Rendering, Tooltip, IK, AR (Augmented Reality in sentences), Pixel-Art.
- Animation "Key" is always "Keyframe" (never "Taste" or "Schlüssel").

## Length
- Menu items, buttons, segment and tab titles, column headers and toolbar labels stay short, about 1.3× the English at most; prefer the shorter of two natural wordings ("Auswahl aufheben" rather than "Die Auswahl aufheben").
- Tooltips and help text may be full sentences but add nothing the English does not say.

## Developer and export error strings
- Keep them precise and plain, no final period unless the English has one: "Ungültige glTF-Exportknotenmatrix", "Bearbeitbarer glTF-Quellknoten fehlt", "… konnte nicht zugewiesen werden".
- Fixed renderings: node = Knoten, root = Wurzel, actor = Akteur, runtime = Laufzeit, qualified = freigegeben, authority = Autorität, binding = Bindung, payload = Daten, chunk = Chunk, buffer = Puffer, non-finite = nicht endlich, ambiguous = mehrdeutig, conflicting = widersprüchlich, authored = festgelegt / erstellt.
- Gallery "Recents" is Apple's "Verlauf" (Dateien app); the section title "Recent projects" is "Letzte Projekte".

## Things machine drafts get wrong (fix on sight)
- "Sie" register, "Rahmen" for an animation frame, "Taste" or "Schlüssel" for a key, "Fahrspur" for a lane, "Gesicht" for a face, "Lautstärke" for a volume, "Aktien" for Share, "Blühen" for Bloom.
- Doubled or missing spaces around placeholders ("%1$@  ·  %2$@"), "..." instead of …, bare spaces in compounds.
- English left in the German ("On", "Off", "Ambiguous editable …").
