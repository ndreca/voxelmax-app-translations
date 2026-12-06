# Voxel Max style guide · Italian (it)

Model: Apple's own Italian UI in iOS, iPadOS and macOS (Finder, Foto, Note, Freeform, Keynote, Final Cut Pro) and the it-it Apple Support pages. When in doubt, write what an Apple system app would show. Every decision below was checked against the Italian strings Apple ships in macOS 27 (AppKit, UIKitCore for iOS and Mac Catalyst, Finder, Foto, Note, Keynote, Pages, Final Cut Pro, Pixelmator Pro): about 178,000 en→it pairs. Terms live in `glossary/it.md`.

## Form of address
- Address the user with "tu" (tuo, tua, ti), as Apple's Italian system UI does ("Vuoi continuare l’esportazione?", "Tocca due volte per modificare"). Never "Lei" ("Selezioni", "Faccia clic", "la Sua scena") and never the impersonal infinitive for instructions ("Toccare per…", "Selezionare…"); machine drafts in those forms are rewritten.
- Instructions use the tu-imperative: "Scegli…", "Tocca “Fine”.", "Fai clic…", "Trascina…", "Inserisci un nome.", "Apri e salva il progetto…". "Enter" (type) is "Inserisci".
- Descriptions of what a control, intent or setting does use the third person: "Apre il gestore risorse…", "Crea una scena.", "Mostra o nasconde la timeline."
- Tooltips (`ToolTip` keys, the 💡 hints) describe the control in the third person even when the English is imperative ("Erases all voxels." = "Cancella tutti i voxel.", "Opens the palette." = "Apre la tavolozza."). For -are verbs the third person and the tu-imperative look the same ("Sposta", "Copia"); for -ere/-ire verbs write the third person ("Apre", "Chiude", "Riduce", "Mette in pausa"). A step the user takes stays tu-imperative ("Trascina su un piano per…", "Tieni premuto il tasto Opzione per…"). The 💡 is followed directly by the text, no space, as in English ("💡Crea voxel…").
- Tooltips whose English is an instruction to enter or pick a value describe what the control allows: "Enter an exact animation frame." = "Consente di inserire un fotogramma esatto dell’animazione." Tooltip steps for the Mac variant say "Fai clic" even where the English slipped to "Tap".
- Drawing-mode tooltips: "Press and drag to …" = "Tieni premuto e trascina per …"; "Long press …" = "Tieni premuto …"; "Right-click …" = "Fai clic con il tasto destro su …"; "⌘-click" = "fai clic tenendo premuto ⌘"; a bold <bold>SHIFT</bold> is "il tasto <bold>Maiuscole</bold>".
- VoiceOver hints: "Double-tap to …" = "Tocca due volte per …"; "Activate to …" = "Attiva per …". Announcements of a finished action use the past participle, agreeing with the noun: "Aggiunto alla selezione", "%lld fotogrammi chiave copiati".
- Alert questions use Apple's "Vuoi …?": "Delete Scene?" = "Vuoi eliminare la scena?", "Delete “%@”?" = "Vuoi eliminare “%@”?".
- Privacy strings (Info.plist) describe the use: "Serve per …" / "Voxel Max usa … per …".

## Buttons, menu items, toolbar and segment titles
- Commands use the tu-imperative, as Apple's Italian menus do: "Copia", "Incolla", "Esporta…", "Seleziona tutto", "Elimina scena", "Mostra la barra strumenti", "Esci da Voxel Max". Never the infinitive ("Copiare", "Eliminare") and never a noun where Apple has a verb. Articles are usually dropped in short commands ("Duplica animazione", "Aggiungi fotogramma chiave").
- Labels, column headers, section, tab and inspector titles are nouns: "Riproduzione", "Interpolazione", "Frequenza fotogrammi", "Intervallo di anteprima".
- Option names with the " - " separator keep it with plain spaces and translate both sides; the value starts with a capital and agrees with the noun: "Pressione - Alta", "Ombre - Morbide", "Griglia oggetto - Non attiva", "Orizzontale - 16:9". Drawing modes: "Modalità riquadro", "Modalità centrata", "Modalità lineare", "Modalità faccia", "Modalità volume".
- Per-axis commands: "Flip X" = "Capovolgi su X", "Rotate X" = "Ruota su X", "Center X" = "Centra su X", "Mirror X" = "Specchia su X"; "All" = "su tutti gli assi".
- On / Off: as option values "Attivo" / "Non attivo", agreeing with the noun ("Ombre - Attive", "Pressione - Non attiva"); a bare On/Off value in a list or switch summary is "Sì" / "No", as iOS Settings shows. Turn On / Turn Off X = "Attiva X" / "Disattiva X" ("Attiva IK"); never "Accendi"/"Spegni". When the option name is a command rather than a noun ("Mirror X - On", "Restore View - Off", "Voxelize - On"), the value is the masculine "Attivo" / "Non attivo" ("Specchia su X - Attivo"); a gesture option agrees with the gesture ("Doppio tocco - Modifica volume - Attivo", "Pressione prolungata - Modifica faccia - Non attiva").
- Show / Hide = Mostra / Nascondi. Show in Finder = "Mostra nel Finder". Toggle X = "Mostra/nascondi X" or "Attiva/disattiva X".
- "New X" = "Nuova scena", "Nuovo oggetto", "Nuova animazione".
- Menu bar names (Mac, current macOS): File = File, Edit = Modifica, View = Vista, Window = Finestra, Help = Aiuto, Format = Formato. A named view or mode is "Vista" ("Vista presentazione", "Vista timeline"). The command Edit = "Modifica".
- Settings rows use exactly the name of the matching control in the app; section headers are nouns ("Esportazione"); subtitles mirror the English final period.

## Apple terms (fixed, checked against Apple's it strings)
Annulla / Ripristina (Undo / Redo; "Annulla %@" / "Ripristina %@" — current Apple Italian uses Ripristina for Redo, not the older "Ripeti"), Taglia, Copia, Incolla, Duplica, Elimina (Delete), Rimuovi (Remove from a list or selection), Seleziona tutto, Deseleziona tutto, Cancella selezione (Clear Selection), Rinomina, Condividi, Esporta / Importa, Impostazioni (iOS and the app's Settings), Impostazioni di Sistema (macOS), Annulla (Cancel), OK, Fine (Done), Salva, Salva col nome…, Non salvare, Continua, Avanti / Indietro (navigation Next / Back), Precedente / Successivo (previous / next item), Salta (Skip), Riprova (Retry / Try Again), Chiudi, Apri, Apri recenti, Cancella menu, Esci (Quit; "Esci da %@"), Cerca, Trova, Ingrandisci / Riduci (Zoom In / Out), Dimensioni reali, A tutto schermo, Barra strumenti, Barra laterale, Inspector, Senza titolo (Untitled), Visualizzazione rapida (Quick Look), Foto, File (Files app), Appunti (Clipboard), Non ora (Not Now), Scopri di più (Learn More), Consenti / Non consentire, Mantieni (Keep), Sostituisci, Reimposta (Reset: “Reimposta posizione”, “Tocca due volte per reimpostare”; this keeps Reset apart from Redo), Ripristina (Restore, Revert), Applica, Raggruppa / Separa (Group / Ungroup), Blocca / Sblocca, Espandi / Contrai, Mostra tutto, Preset, Default ("Ripristina default"), Recenti, Cronologia (History), Novità (What's New), Scorciatoie da tastiera (Keyboard Shortcuts), Libreria, Aspetto (Appearance), Proporzioni (Aspect Ratio), Orizzontale / Verticale / Quadrato, Scuro / Chiaro, Invia feedback.

## Progress and status
- Ongoing work uses Apple's Italian first-person present with the ellipsis, as iOS and macOS write it ("Carico…" ×45, "Preparo…", "Salvo…", "Esporto…", "Elaboro…", "Importo…", "Scarico…", "Calcolo…"; noun forms like "Caricamento…" are rare in Apple's strings). With an object: "Apro il progetto…", "Salvo la ripresa…", "Elimino la scena…". Never an infinitive ("Caricare…") and never three dots. A progress label whose English has no ellipsis ("Exporting", "Adjusting") still takes Apple's Italian progress form with …: "Esporto…", "Regolazione…" ("Regolo…" would read as the noun).
- An item's own status in a VoiceOver value uses Apple's "in …" form: "In caricamento su iCloud, %lld percento".
- Finished states use the past participle, agreeing with the noun: "Salvato", "Copiato", "Dettagli dell’errore copiati".
- Alert titles of the form "Keys Not Moved", "Animation Not Duplicated": "Impossibile spostare i fotogrammi chiave", "Impossibile duplicare l’animazione".
- Failures in sentences: "Impossibile …" (Apple's usual form), or "Non è stato possibile …". Things that are not possible: "Non puoi …" / "Impossibile …".
- Short toolbar button values agree with the option's noun: pressure and replay speed "Alta / Media / Bassa", helpers "Principali", a mode "Predefinita" / "Singola"; a bare Off stays "No".
- Validation: "Inserisci un nome.", "Scegli una velocità compresa tra 0,05 e 20".
- Developer and export errors stay precise and plain, no final period unless the English has one: "non valido", "non supportato", nodo, radice, vertice, blocco (chunk), istantanea (snapshot), buffer, dati / payload, runtime, binding, ambiguo, in conflitto, non finito (non-finite).

## Capitalisation
- Sentence case everywhere (buttons, menus, titles, headers), as Apple's Italian menus do ("Apri recenti", "Porta tutto in primo piano"): only the first word and proper nouns take a capital. English Title Case is never copied.
- Accented capitals use the accented letter: "È", never "E’".
- All-caps English badges may stay all caps ("SALVO…").

## Punctuation and spacing
- Quotes: “…” (U+201C, U+201D) for UI names, menu items and user content, exactly as Apple's Italian strings do (13,500 cases, none with « »): Tocca “Fine”. Vuoi eliminare “%@”? Nested: ‘…’. Never « » and never straight quotes.
- Apostrophe: the typographic ’ (U+2019), never the straight ' ("l’animazione", "dell’oggetto"; Apple ≈ 55 to 1).
- Ellipsis: the single character … (U+2026) with no space before it: "Esporta…", "Carico…". If the English ends with …, the Italian ends with … too. Ranges written with … in English ("%.0f…%.0f°") stay as in English.
- Keep separators exactly as in the English: " · ", " → ", "/", "%@ - %@". The " - " in VXActionDescription names is used by code to build Siri and search names; never turn it into a dash. Ranges "0–%lld" keep the en dash without spaces.
- Mirror the English final period: fragments, labels, accessibility hints and developer errors without; full sentences with.
- No space before . , : ; ? ! and never a space between a placeholder and the following punctuation ("%@." not "%@ ."). Never doubled spaces around placeholders.

## Numbers and units
- Placeholders are formatted by the system. Literal decimals take a comma ("0,05").
- A no-break space (U+00A0) separates a number from its unit: "%.2f s", "%@ fps". Percent and degrees take no space, as in Apple's Italian strings: "25%", "%lld%%", "45°".
- Units stay Latin as Final Cut Pro writes them: s, fps, px, °, %, MB, GB, cm. The frame shorthand "F%@" stays as in English.

## Plurals
- CLDR it: one = 1, other = everything else (0, 2, 1,5 …). Write both forms in full and make adjectives and participles agree: "%lld fotogramma chiave selezionato" / "%lld fotogrammi chiave selezionati", "%lld parte" / "%lld parti". "Voxel" and "clip" are invariable ("1 voxel", "3 voxel"); "fotogramma chiave" pluralises only the noun ("fotogrammi chiave").
- When the English has a count but no plural forms, use a label with a colon ("Fotogrammi chiave: %lld") or a wording that reads for every number.

## Keyboard and gestures
- Keep glyphs exactly (⌘ ⌥ ⇧ ⌃ ⌫ ↩︎ ⎋). In prose use Apple's Italian key names: Comando, Opzione, Maiuscole, Controllo, Invio, Elimina, Esc, Tab, barra spaziatrice, tasti freccia. Combinations as Apple Support writes them: "Comando-Z".
- Gestures: tocca, tocca due volte, tocca e tieni premuto (or tieni premuto), trascina, scorri, pizzica, trascina con due dita; Mac: fai clic, fai doppio clic, fai clic tenendo premuto il tasto Opzione / Controllo.
- Gesture names in option labels are nouns: "Doppio tocco - Modifica volume", "Pressione prolungata - Modifica faccia".

## English terms left in Latin
- Never translate: Voxel Max, Foundry, MagicaVoxel, Qubicle, VoxEdit, Blockbench, VMAX, VOX, QB, GLTF/glTF, GLB, OBJ, FBX, STL, USDZ, DAE, SCNZ, PNG, MP4, iCloud, Apple Pencil, Replicate, Finder, Siri, Magic Mouse, Image Playground.
- Terms Italian 3D and video users know, as Final Cut Pro and Keynote write them: voxel (invariable), clip (feminine: "la clip"), timeline (feminine), mesh, texture, rig, rendering, ray tracing, preset, loop, pixel art, octree, IK (feminine: "l’IK", "Attiva IK"; "Cinematica inversa" only as the full title), glTF terms (TRS, skin, MIME). A gizmo is a "manipolatore". AR is "RA" in short labels and "realtà aumentata" in sentences. Apple writes "app" (feminine: "l’app").
- Animation "Key/Keyframe" is always "fotogramma chiave" (plural "fotogrammi chiave"); "Frame" is "fotogramma" (never "frame", "cornice" or "quadro"); the playhead is "testina di riproduzione"; the 3D view camera is "fotocamera".

## Length
- Menu items, buttons, segment and tab titles, column headers and toolbar labels stay short, about 1.3× the English at most. Drop articles as Apple's menus do and prefer the shorter natural wording ("Cancella selezione" over "Cancella tutta la selezione attuale"). "Fotogramma chiave" is long: in tight labels it may become "Chiave" only where the English itself abbreviates.
- Tooltips and help text may be full sentences but add nothing the English does not say.

## Things machine drafts get wrong (fix on sight)
- Lei or impersonal-infinitive register ("Toccare per…", "Selezionare"), "Accendi/Spegni" for Turn on/off, On/Off left in English, "frame"/"cornice"/"telaio" for a frame, "chiave"/"tasto" for an animation key, "volto" for a face, "parente" for parent, "Clones" and other English verbs left in the text.
- Infinitives or nouns used as progress, three dots instead of …, « » or straight quotes, straight apostrophes.
- Doubled spaces around placeholders, a space after 💡 or before a period ("%@ ."), missing spaces around <bold> tags, English Title Case.
