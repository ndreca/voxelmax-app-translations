# Voxel Max style guide · Spanish (es)

Model: Apple's own Spanish (Spain) UI in iOS, iPadOS and macOS (Finder, Archivos, Fotos, Keynote, Final Cut Pro, Motion) and the es-es Apple Support pages. The single `es` localisation is also what Latin American users see, so where Spain and Latin America differ we keep Apple's es-ES system word but avoid words that only exist on one side (no "ordenador", "vosotros", "coger"). When in doubt, write what an Apple system app would show. Terms live in `glossary/es.md`.

## Form of address
- Address the user with "tú" (tu, tus, te), as Apple's Spanish system UI and Support pages do ("Introduce tu contraseña", "Toca “OK”"). Never "usted" ("Seleccione", "Haga clic", "su escena") and never "vosotros"/"ustedes"; machine drafts in usted are rewritten.
- Instructions use the tú-imperative: "Elige …", "Toca “OK”.", "Haz clic …", "Arrastra …", "Introduce un nombre.", "Abre y guarda el proyecto …". "Enter" (type) is always "Introduce", never "Ingresa"/"Entra".
- Descriptions of what a control, intent or setting does use the third person: "Abre el gestor de recursos …", "Crea una escena."
- Tooltips (`ToolTip` keys, the 💡 hints) describe the control in the third person even when the English is imperative or passive ("Erases all voxels." = "Borra todos los vóxeles.", "Move the playhead back one frame." = "Retrocede el cursor de reproducción un fotograma."). A step the user takes stays tú-imperative ("Arrastra en un plano para …", "Mantén pulsada la tecla Opción para …"). 💡 is followed directly by the text, no space, as in the English.
- VoiceOver hints "Activate to …" = "Actívalo para …" ("Actívalo para seleccionar este fotograma clave"); "Double-tap to …" = "Toca dos veces para …". Announcements of a finished action use the participle: "Añadido a la selección", "%lld fotogramas clave copiados", "%lld fotogramas clave movidos". Hints that describe a gesture stay tú-imperative ("Arrastra en horizontal para ajustar el valor", "Toca dos veces para restablecer").
- Privacy strings (Info.plist) describe the use: "Se usa para …" / "Voxel Max usa … para …".

## Buttons, menu items, toolbar and segment titles
- Commands use the infinitive, as Apple does, normally without an article: "Copiar", "Eliminar escena", "Añadir fotograma clave", "Exportar…", "Seleccionar todo", "Mostrar propiedades". Never the imperative ("Copia") or usted ("Copie") in a button or menu item.
- Labels, column headers, section, tab and inspector titles are nouns: "Reproducción", "Interpolación", "Frecuencia de fotogramas", "Intervalo de vista previa". Preview as a noun is Apple's "vista previa"; the verb is "previsualizar" ("Previsualizar animación").
- Option names with the " - " separator keep it with plain spaces and translate both sides; the value starts with a capital and agrees with the noun: "Presión - Alta", "Contorno - Desactivado", "Sombras - Suaves", "Horizontal - 16:9". Drawing modes: "Modo caja", "Modo centrado", "Modo lineal", "Modo cara", "Modo volumen".
- Per-axis commands: "Flip X" = "Voltear en X", "Rotate X" = "Girar en X", "Center X" = "Centrar en X", "Mirror X" = "Simetría en X".
- Toggle values: Activado / Desactivado (agreeing with the noun: "Activada"). States: Seleccionado, Oculto, Visible, Bloqueado.
- A value button shown on its own (High, Low, Med, Off, None) agrees with the noun of its menu: pressure and speed are feminine ("Alta", "Baja", "Media", "Desactivada", "Ninguna"); a selection "New" is "Nueva".
- Settings screen rows use exactly the name of the matching app control, and their pick-list values agree with the setting title the same way ("Apariencia": Clara / Oscura / Automática; "Sombras": Duras / Suaves / Desactivadas; "Ayudas visibles": Desactivadas / Principales).
- Show / Hide: Mostrar / Ocultar. Show in Finder = "Mostrar en el Finder". Turn On / Turn Off X = "Activar X" / "Desactivar X" ("Activar IK"); never "Encender"/"Apagar".
- "New X" = "Nueva escena", "Nuevo objeto", "Nueva animación". Alert questions keep the article, as natural Spanish questions do: "¿Eliminar la escena?", "¿Eliminar las escenas?", "¿Eliminar “%@”?".
- Menu bar names (Mac): File = Archivo, Edit = Edición, View = Visualización, Window = Ventana, Help = Ayuda. A named view or mode is "Vista" ("Vista de presentador", "Vista de línea de tiempo"). The command Edit = "Editar".

## Apple terms (fixed, checked against Apple's es-ES strings)
Deshacer / Rehacer (Undo / Redo; "Deshacer %@" / "Rehacer %@"), Cortar, Copiar, Pegar, Duplicar, Eliminar (Delete), Quitar (Remove from a list or selection), Seleccionar todo, Anular selección (Clear Selection), Deseleccionar todo (Deselect All), Renombrar, Compartir, Exportar / Importar, Ajustes (iOS and the app's Settings), Ajustes del Sistema (macOS), Cancelar, Aceptar (OK, as Apple's Spanish writes it), OK (Done: es-ES UIKit shows "OK" for Done; es-419 "Listo" is not used), Guardar, Guardar como…, No guardar, Continuar, Siguiente / Anterior, Atrás (navigation Back), Omitir (Skip), Reintentar (Retry / Try Again), Cerrar, Abrir, Salir (Quit), Buscar, Acercar / Alejar (Zoom In / Out, as Apple writes it; the timeline zoom keeps Ampliar / Reducir), Tamaño real, Pantalla completa, Barra de herramientas, Barra lateral, Inspector, Sin título (Untitled), Vista rápida (Quick Look), Fotos, Archivos, Ahora no (Not Now), Más información (Learn More), Permitir / No permitir, Conservar (Keep), Reemplazar, Restablecer (Reset), Restaurar (Revert), Aplicar, Agrupar / Desagrupar, Bloquear / Desbloquear, Expandir / Contraer, Preajuste (Preset), Por omisión (Default), Eliminado recientemente, Recientes, Novedades (What's New), Funciones rápidas de teclado (Keyboard Shortcuts).

## Progress and status
- Ongoing work is the gerund with the ellipsis, as Apple writes it: "Cargando…", "Exportando…", "Guardando…", "Procesando…", "Preparando…", "Renderizando…", "Importando…", "Descargando…", "Calculando…". With an object: "Abriendo proyecto…", "Alineando imágenes…". Never an infinitive or a noun for progress, never three dots.
- Finished states use the past participle, agreeing with the noun: "Guardado", "Copiado", "Detalles del error copiados".
- Alert titles of the form "Keys Not Moved", "Animation Not Duplicated": "No se han movido los fotogramas clave", "No se ha duplicado la animación".
- Failures in sentences use Apple's es-ES perfect: "No se ha podido …". Things that are not possible: "No se puede …".
- Validation: "Introduce un nombre.", "Elige una velocidad entre 0,05 y 20".
- Developer and export errors stay precise and plain, no final period unless the English has one: "no válido", "no compatible", nodo, raíz, vértice, bloque (chunk), instantánea (snapshot), búfer, datos (payload), entorno de ejecución (runtime), vinculación (binding), autoridad (authority), ambiguo, en conflicto (conflicting), no finito (non-finite).

## Capitalisation
- Sentence case everywhere (buttons, menus, titles, headers): only the first word and proper nouns take a capital ("Copiar fotogramas clave seleccionados", "Solo canales animados"). English Title Case is never copied.
- Accented capitals keep their accent: "Área de trabajo", "Él".
- All-caps English badges may stay all caps ("GUARDANDO…").

## Punctuation and spacing
- Questions and exclamations open with ¿ and ¡: "¿Eliminar escena?", "¡Listo!".
- Quotes: “…” (U+201C, U+201D) for UI names, menu items and user content, as Apple's Spanish strings do: Toca “OK”. ¿Eliminar “%@”? Nested: ‘…’. Never « » or straight quotes.
- Ellipsis: the single character … (U+2026) with no space before it: "Exportar…", "Cargando…". If the English ends with …, the Spanish ends with … too. Ranges written with … in English ("%.0f…%.0f°") stay as in English.
- Keep separators exactly as in the English: " · ", " → ", "/", "%@ - %@". The " - " in VXActionDescription names is used by code to build Siri and search names; never turn it into a dash. Ranges "0–%lld" keep the en dash without spaces.
- Mirror the English final period: fragments, labels, accessibility hints and developer errors without; full sentences with.
- No space before . , : ; ? ! and never a space between a placeholder and the following period ("%@." not "%@ ."). Never double spaces around placeholders.

## Numbers and units
- Placeholders are formatted by the system. Literal decimals take a comma ("0,05"), as in Apple's es-ES.
- A space separates a number from its unit and from %: "%.2f s", "%@ fps", "%lld %%". Keep the English plain space where it has one; where Spanish adds a space the English lacks ("%.2fs" → "%.2f s"), a no-break space (U+00A0) is preferred. Degrees take no space: "45°".
- Imperial sizes in Object Capture help become metric: "Tamaño entre 8 cm y 1,8 m", "más de 8 cm".
- Units stay Latin: s, fps, px, °, %, MB, GB, cm. The frame shorthand "F%@" stays as in English.

## Plurals
- CLDR es: one = 1, other = everything else (0, 2, 1,5 …). Write both forms in full and make adjectives and participles agree: "%lld fotograma clave seleccionado" / "%lld fotogramas clave seleccionados". "Vóxel" has the plural "vóxeles"; "fotograma clave" pluralises only the noun ("fotogramas clave").
- When the English has a count but no plural forms, use a label with a colon ("Fotogramas clave: %lld") or a wording that reads for every number.

## Keyboard and gestures
- Keep glyphs exactly (⌘ ⌥ ⇧ ⌃ ⌫ ↩︎ ⎋). In prose use Apple's Spanish key names: Comando, Opción, Mayúsculas, Control, Retorno, Eliminar, Esc, Tabulador, barra espaciadora, teclas de flecha. Combinations as Apple Support writes them: "Comando + Z".
- Gestures: toca, toca dos veces, mantén pulsado, arrastra, desliza, pellizca, arrastra con dos dedos; Mac: haz clic, haz doble clic, haz clic con el botón secundario, haz clic con la tecla Opción pulsada.
- Gesture names in option labels are Apple's AssistiveTouch nouns: "Doble toque - Editar volumen", "Pulsación prolongada - Editar cara".
- Tooltip gestures: "Press and drag" = "Pulsa y arrastra", "Long press" = "Mantén pulsado", "Long pressing on a surface will…" = "Al mantener pulsada una superficie, …", "⌘-click" = "haz clic con la tecla ⌘ pulsada", a bold <bold>SHIFT</bold> = <bold>Mayúsculas</bold>. On a macOS variant that says "Tap", write "Haz clic".

## English terms left in Latin
- Never translate: Voxel Max, Foundry, MagicaVoxel, Qubicle, VoxEdit, Blockbench, VMAX, VOX, QB, GLTF/glTF, GLB, OBJ, FBX, STL, USDZ, DAE, SCNZ, PNG, MP4, iCloud, Apple Pencil, Replicate, Finder, Siri, Magic Mouse, Image Playground.
- Terms Spanish 3D and video users know, as Final Cut Pro writes them: clip, rig, pose, octree, pixel art, IK (feminine: "la IK", "Activar IK"; "Cinemática inversa" only as the full title), glTF terms (TRS, skin, MIME). "Voxel" is Spanish "vóxel" (plural "vóxeles"). A gizmo is a "manipulador". AR is "RA" in short labels and "realidad aumentada" in sentences. Apple writes "app" (la app).
- Animation "Key/Keyframe" is always "fotograma clave" (plural "fotogramas clave"); "Frame" is "fotograma" (never "marco", "cuadro" or "frame"); the playhead is "cursor de reproducción"; the timeline is "línea de tiempo".

## Length
- Menu items, buttons, segment and tab titles, column headers and toolbar labels stay short, about 1.3× the English at most. Drop articles as Apple's menus do and prefer the shorter natural wording ("Anular selección" over "Anular toda la selección actual"). "Fotograma clave" is long: in tight labels with a channel name, prefer "Fotograma clave de %@" only when nothing shorter is natural.
- Tooltips and help text may be full sentences but add nothing the English does not say.

## Things machine drafts get wrong (fix on sight)
- "usted" register, "Cambiar nombre" for Rename (Apple: "Renombrar"), "Encender/Apagar" for Turn on/off, "On"/"Off" left in English, "marco"/"cuadro"/"frameo" for a frame, "clave"/"llave"/"tecla" for an animation key, "rostro" for a face, "floración" for Bloom, "encuadernación" for binding, "Ítem" for item.
- Infinitives used as progress ("Cargar..."), three dots instead of …, « » quotes.
- Doubled spaces around placeholders, a space before a period or comma ("%@ ."), missing ¿ or ¡, English Title Case.
