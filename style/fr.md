# Voxel Max style guide · French (fr)

Model: Apple's own French UI in iOS, iPadOS and macOS (Finder, Photos, Keynote, Final Cut Pro, Freeform) and the French Apple Support pages. When in doubt, write what an Apple system app would show. The decisions below were checked against the French strings Apple ships in macOS (AppKit, UIKit, Finder, Photos, Preview, Keynote, Final Cut Pro). Terms live in `glossary/fr.md`.

## Form of address
- Address the user with "vous" (votre, vos), as Apple's French system UI does. Never "tu".
- Instructions use the vous-imperative: "Choisissez …", "Touchez « Terminé ».", "Cliquez …", "Faites glisser …", "Saisissez un nom.", "Ouvrez et enregistrez le projet …".
- Descriptions of what a control, intent or setting does use the third person: "Ouvre le gestionnaire de ressources …", "Crée une scène."
- Tooltips (`VXSimpleAction.ToolTip.*`, the 💡 hints) describe the action in the third person even when the English is imperative ("Move the playhead back one frame." = "Recule la tête de lecture d’une image.", "Erases all voxels." = "Gomme tous les voxels."); a step the user takes stays vous-imperative ("Faites glisser sur un plan pour …"). The leading 💡 is followed directly by the text, as in English ("💡Crée des voxels …").
- VoiceOver hints: "Double-tap to …" = "Touchez deux fois pour …"; "Activate to …" = "Activez pour …" ("Activez pour sélectionner cette image clé"). Announcements of a finished action use the past participle: "Ajouté à la sélection", "%lld images clés copiées".
- Privacy strings (Info.plist) describe the use: "Utilisé pour …" / "Voxel Max utilise … pour …".

## Buttons, menu items, toolbar and segment titles
- Commands use the infinitive, as Apple does: "Copier", "Supprimer la scène", "Ajouter une image clé", "Exporter…", "Tout sélectionner". Never the imperative ("Copiez") in a button or menu item.
- Labels, column headers, section, tab and inspector titles are nouns: "Lecture", "Interpolation", "Fréquence d’images", "Plage d’aperçu".
- Tool and mode names in menus and the HUD are nouns or short infinitives: "Peinture - Couleur", "Gomme - Tout", "Mode Face - Adjacent". Keep the English " - " separator. Drawing modes capitalise the mode word: "Mode Boîte", "Mode Centré", "Mode Linéaire", "Mode Face", "Mode Volume". Values after the separator agree with the noun and take a capital: "Pression - Élevée", "Ombres - Désactivées", "Grille d’objet - Désactivée".
- Per-axis commands: "Flip X" = "Retourner sur X", "Center X" = "Centrer sur X", "Rotate X" = "Faire pivoter sur X". Per-axis toggles follow the same pattern: "Miroir sur X", "Étirement sur X - %@", "… sur tous les axes" for "All".
- Gesture option names: "Double Tap - Edit Volume" = "Toucher deux fois - Modifier le volume", "Long Press - Edit Face" = "Appui prolongé - Modifier la face".
- Settings: each row uses the same name as the matching app control ("Limiter au plan guide", "Apparence", "Indexé - Greedy"); value lists agree with the heading noun when the app option does ("Ombres" → Dures / Douces / Désactivées, "Vitesse de relecture" → Élevée / Moyenne / Faible); section headers are nouns ("Exportation"). Subtitles mirror the English final period.
- Toggle values: Activé / Désactivé (agree with the noun when one is shown: "Activée"). States: Sélectionné, Masqué, Affiché, Verrouillé.
- Show / Hide: Afficher / Masquer ("Afficher les propriétés", "Masquer la barre d’outils"). Show in Finder = "Afficher dans le Finder".
- "New X" button or menu item = "Nouvelle scène", "Nouvel objet", "Nouvelle animation". Alert questions: "Supprimer la scène ?", "Supprimer « %@ » ?".
- Turn On / Turn Off X = "Activer X" / "Désactiver X" ("Activer l’IK").
- Menu bar names (Mac): File = Fichier, Edit = Édition, View = Présentation, Window = Fenêtre, Help = Aide. A named view or mode is "Vue" ("Vue présentation", "Vue de la timeline"). The command Edit = "Modifier".

## Apple terms (fixed, checked against macOS French strings)
Annuler / Rétablir (Undo / Redo; "Annuler %@" / "Rétablir %@"), Couper, Copier, Coller, Dupliquer, Supprimer (Delete), Retirer (Remove from a list or selection), Tout sélectionner, Tout désélectionner, Renommer, Partager, Exporter / Importer, Réglages (iOS and the app's Settings), Réglages Système (macOS System Settings), Annuler (Cancel), OK, Terminé (Done), Enregistrer (Save), Enregistrer sous…, Ne pas enregistrer, Continuer, Suivant / Précédent, Retour (navigation Back), Ignorer (Skip), Réessayer (Retry / Try Again), Fermer, Ouvrir, Quitter, Rechercher, Zoom avant / Zoom arrière, Taille réelle, Plein écran, Barre d’outils, Barre latérale, Inspecteur, Sans titre (Untitled), Coup d’œil (Quick Look), Photos, Fichiers, Plus tard (Not Now), En savoir plus, Autoriser / Ne pas autoriser, Conserver (Keep), Remplacer, Réinitialiser (Reset), Rétablir (Revert), Appliquer, Grouper / Dissocier, Verrouiller / Déverrouiller.

## Progress and status
- Ongoing work is a noun with the ellipsis, as Apple writes it: "Chargement…", "Exportation…", "Enregistrement…", "Traitement…", "Préparation…", "Rendu…", "Importation…", "Téléchargement…", "Calcul…". With an object: "Ouverture du projet…", "Alignement des images…", "Suppression de la scène…". Never an infinitive ("Charger…") or three dots.
- Finished states use the past participle, agreeing with the noun: "Enregistré", "Copié", "Détails de l’erreur copiés".
- Alert titles of the form "Keys Not Moved", "Animation Not Duplicated", "Interpolation Not Changed": "Impossible de déplacer les images clés", "Impossible de dupliquer l’animation", "Impossible de modifier l’interpolation".
- Failures in sentences: "Impossible de … ." / "… n’a pas pu être …". Things that cannot be done: "Vous ne pouvez pas …" or "Impossible de …".
- Validation: "Saisissez un nom.", "Choisissez une vitesse comprise entre 0,05 et 20". "Enter …" is always "Saisissez …" (never "Entrez").
- Developer and export errors stay precise and plain: "non valide" (never "invalide"), "non pris en charge", "qualifié" for "qualified", "environnement d’exécution" for "runtime", "nœud", "sommet" (vertex), "bloc" (chunk), "instantané" (snapshot), "tampon" (buffer), "données" or "charge utile" (payload). No final period unless the English has one.

## Capitalisation
- Sentence case everywhere (buttons, menus, titles, headers): only the first word and proper nouns take a capital ("Copier les images clés sélectionnées", "Canaux animés uniquement"). English Title Case is never copied.
- Accented capitals keep their accent: "Éditeur", "Échelle", "À propos".
- All-caps English strings (badges like "SAVING…") may stay all caps; keep accents ("ENREGISTREMENT…").

## Punctuation and spacing
- Apple's French strings put a no-break space U+00A0 before : ; ! ? and inside « » (checked: thousands of cases in macOS, none with the narrow U+202F). Write U+00A0 there: "Supprimer la scène ?", "Lecture : %@", « Terminé ».
- Quotes: « … » with U+00A0 inside for UI names, menu items and user content: Touchez « Terminé ». Supprimer « %@ » ? Nested quotes: “…”.
- Apostrophe: the typographic ’ (U+2019), never the straight ' ("l’animation", "d’images").
- Ellipsis: the single character … (U+2026) with no space before it: "Exporter…", "Chargement…". If the English ends with …, the French ends with … too. Ranges written with … in English ("%.0f…%.0f°") stay as in English.
- Keep separators exactly as in the English: " · ", " → ", "/", "%@ - %@". The " - " in VXActionDescription names is used to build Siri and search names; never turn it into a dash. Ranges "0–%lld" keep the en dash without spaces.
- Mirror the English final period: fragments, labels, accessibility hints and developer errors without, full sentences with. A French rewrite that splits one English sentence into two may end with a period.
- Names of art kits, scenes and options keep the English " - " with plain spaces ("Citadelle - Remparts", "Maison - Murs"); never an en dash.
- Never double spaces around placeholders; one normal space where French needs a space, none otherwise.

## Numbers and units
- Placeholders are formatted by the system. Literal decimals take a comma ("0,05").
- A no-break space U+00A0 separates a number from its unit and from %: "%.2f s", "%@ ips", "%lld %%", "8 cm". Degrees take no space: "45°", "%.0f°".
- Units: s (seconds), ips (frames per second, as Final Cut Pro and Photos write fps), px, °, %, Mo / Go (MB / GB), Mio (MiB), octets (bytes), cm.
- The frame shorthand "F%@" stays as in English.

## Plurals
- CLDR fr: one = 0 and 1, other = 2 and more. The one form must read for both 0 and 1: "%lld image clé", "%lld objet sélectionné"; other: "%lld images clés", "%lld objets sélectionnés". Past participles agree.
- When the English has a count but no plural forms, use a label with a colon ("Images clés : %lld") or a wording that reads for every number.

## Keyboard and gestures
- Keep glyphs exactly (⌘ ⌥ ⇧ ⌃ ⌫ ↩︎ ⎋). In prose use Apple's French key names: Commande, Option, Majuscule, Contrôle, Retour, Supprimer, Échap, Tab, barre d’espace, touches fléchées. Combinations as Apple Support writes them: "Commande + Z".
- Modifier clicks: "Cliquez en maintenant la touche Option enfoncée", "Cliquez en maintenant la touche Contrôle enfoncée".
- Gestures: touchez (tap), touchez deux fois (double-tap), maintenez le doigt sur (touch and hold), faites glisser (drag), balayez (swipe), pincez / écartez (pinch), faites glisser avec deux doigts; Mac: cliquez, double-cliquez.

## English terms left in Latin
- Never translate: Voxel Max, Foundry, MagicaVoxel, Qubicle, VoxEdit, Blockbench, VMAX, VOX, QB, GLTF/glTF, GLB, OBJ, FBX, STL, USDZ, DAE, SCNZ, PNG, MP4, iCloud, Apple Pencil, Replicate, Finder, Siri, Magic Mouse, Image Playground.
- Terms French 3D and video users know, as Final Cut Pro writes them: voxel, timeline, clip (animation clip), IK (feminine: "l’IK", "Activer l’IK"; "Cinématique inverse" only as the full title), pixel art, raster, octree, glTF terms (TRS, skin, MIME). A gizmo is a "manipulateur". AR is "RA" in short labels and "réalité augmentée" in sentences. Apple writes RVB for RGB and "l’app" for the app.
- Object Capture screens follow Apple's guidance tone: vous-imperative ("Rapprochez-vous", "Éloignez-vous", "Retournez l’objet sur le côté et capturez à nouveau."), buttons named in « » ("Touchez « Continuer »"), segment = "segment", Area/Object Mode = "Mode Zone" / "Mode Objet"; imperial sizes become metric ("Taille entre 7,5 cm et 1,8 m").
- Animation "Key/Keyframe" is always "image clé" (plural "images clés"); "Frame" is "image" (never "cadre").

## Length
- Menu items, buttons, segment and tab titles, column headers and toolbar labels stay short, about 1.3× the English at most. Drop articles where Apple does in short labels, and prefer the shorter natural wording ("Effacer la sélection" over "Effacer toute la sélection actuelle").
- Tooltips and help text may be full sentences but add nothing the English does not say.

## Things machine drafts get wrong (fix on sight)
- "cadre" for an animation frame, "clé"/"touche" for an animation key, "visage" for a face, "Avant-garde" for Wavefront, "calendrier" for timing, "maçonnerie" for mesh, "facile" for easing, "Allumez" for Turn on.
- Infinitives or gerund-like nouns used as progress ("Calculer...") and three dots instead of ….
- Straight apostrophes, normal spaces before : ? ! ; or inside « », spaces doubled around placeholders, a space between a placeholder and its closing period ("%@ .").
- Imperative in buttons, "tu" register, English Title Case.
