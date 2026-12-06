# Voxel Max style guide · Brazilian Portuguese (pt-BR)

Model: Apple's own Brazilian Portuguese UI in iOS, iPadOS and macOS (Finder, Arquivos, Fotos, Notas, Keynote, Final Cut Pro, Motion) and the pt-br Apple Support pages. When in doubt, write what an Apple system app would show. Decisions were checked against the pt-BR strings Apple ships in macOS 27 (`review/apple_terms.py pt-BR …`). Terms live in `glossary/pt-BR.md`.

## Form of address
- Address the user as "você" (seu, sua, seus, suas), as Apple's pt-BR UI does ("Você também pode…", "Deseja substituí-lo?"). Never "tu", never "o senhor".
- Instructions use the você-imperative (third-person subjunctive form), as Apple writes them: "Toque em…", "Clique em…", "Arraste…", "Digite um nome.", "Escolha…", "Abra e salve o projeto…". "Enter" (type) is "Digite", never "Insira"/"Entre".
- Descriptions of what a control, intent or setting does use the third person present: "Abre o Gerenciador de recursos…", "Cria uma cena.", "Mostra ou oculta a linha do tempo."
- Tooltips (`ToolTip` keys, the 💡 hints) describe the control in the third person even when the English is imperative or passive ("Erases all voxels." = "Apaga todos os voxels.", "Move the playhead back one frame." = "Move o cursor de reprodução um quadro para trás."). A step the user takes stays imperative ("Arraste em um plano para…", "Mantenha a tecla Option pressionada para…"). 💡 is followed directly by the text, no space, as in the English.
- VoiceOver hints: "Double-tap to …" = "Toque duas vezes para …"; "Activate to …" = "Ative para …". Announcements of a finished action use the past participle, agreeing with the noun: "Adicionado à seleção", "%lld quadros principais copiados".
- Alert questions keep Apple's short form without an article: "Delete Scene?" = "Apagar cena?", "Delete “%@”?" = "Apagar “%@”?". Longer questions use "Deseja …?" ("Deseja substituí-lo?").
- Privacy strings (Info.plist) describe the use: "Usado para …" / "O Voxel Max usa … para …".

## Buttons, menu items, toolbar and segment titles
- Commands use the infinitive, as Apple's pt-BR menus and buttons do, without an article: "Copiar", "Colar", "Desfazer", "Refazer", "Duplicar", "Renomear", "Compartilhar", "Exportar…", "Apagar cena", "Adicionar quadro principal", "Mostrar propriedades". Never the imperative ("Copie") in a button or menu item.
- Labels, column headers, section, tab and inspector titles are nouns: "Reprodução", "Interpolação", "Taxa de quadros", "Intervalo de pré-visualização". Preview as a noun is "Pré-visualização"; the verb is "Pré-visualizar".
- Option names with the " - " separator keep it with plain spaces (never "–") and translate both sides; the value starts with a capital and agrees with the noun: "Pressão - Alta", "Contorno - Desativado", "Sombras - Suaves", "Modo de foco - Ativado", "Horizontal - 16:9". When the option name is a command ("Mirror X - On", "Voxelize - On") the value is the masculine "Ativado" / "Desativado".
- On / Off as values: Ativado / Desativado (agreeing: "Ativada", "Desativadas"). Turn On / Turn Off X = "Ativar X" / "Desativar X" ("Ativar IK"); never "Ligar"/"Desligar".
- Show / Hide = Mostrar / Ocultar. Show in Finder = "Mostrar no Finder". Toggle X = "Mostrar/ocultar X" or "Ativar/desativar X".
- "New X" = "Nova cena", "Novo objeto", "Nova animação". Per-axis commands: "Flip X" = "Virar em X", "Rotate X" = "Girar em X", "Center X" = "Centralizar em X", "Mirror X" = "Espelhar em X".
- Next / Previous follow the noun, as Apple does: "Quadro seguinte", "Quadro principal anterior", "Marcador seguinte". A bare Next button is "Seguinte"; navigation Back is "Voltar".
- Menu bar names (Mac): File = Arquivo, Edit = Editar, View = Visualizar, Window = Janela, Help = Ajuda, Format = Formatar. A named view or mode is "Visualização" ("Visualização do apresentador") or "Modo" when the English says Mode.
- Settings rows use exactly the name of the matching control in the app; section headers are nouns; subtitles mirror the English final period.

## Apple terms (fixed, checked against Apple's pt-BR strings)
Desfazer / Refazer ("Desfazer %@"), Cortar, Copiar, Colar, Duplicar, Apagar (Delete, Erase), Remover (Remove from a list or selection), Selecionar tudo, Desmarcar tudo (Deselect All), Limpar seleção (Clear Selection), Limpar (Clear), Renomear, Compartilhar, Exportar / Importar, Ajustes (the app's and iOS Settings), Ajustes do Sistema (macOS), Cancelar, OK (Done and OK: Apple's UIKit shows "OK" for Done), Salvar, Salvar como…, Não salvar, Continuar, Seguinte / Anterior, Voltar, Ignorar (Skip), Tentar novamente (Retry, Try Again), Fechar, Abrir, Abrir recente, Limpar menu, Encerrar (Quit; "Encerrar o Voxel Max"), Buscar (Search, Find), Ampliar / Reduzir (Zoom In / Out), Tamanho real, Tela cheia, Barra de ferramentas, Barra lateral, Inspetor, Sem título, Visualização rápida, Fotos, Arquivos, Agora não, Saiba mais, Permitir / Não permitir, Manter, Substituir, Redefinir (Reset), Reverter, Restaurar (Restore), Aplicar, Agrupar / Desagrupar, Bloquear / Desbloquear, Expandir / Contrair, Mostrar tudo, Pré-ajuste (Preset), Padrão (Default), Recentes, Apagados recentemente, Histórico, Novidades, Atalhos de teclado, Biblioteca, Aparência, Proporção (Aspect Ratio), Horizontal / Vertical / Quadrado, Escuro / Claro, Enviar feedback, Área de transferência (Clipboard), Personalizado (Custom), Retomar (Resume), Atualizar (Refresh, Update), Baixar (Download).

## Progress and status
- Ongoing work is the gerund with the ellipsis, as Apple writes it: "Carregando…", "Salvando…", "Exportando…", "Importando…", "Processando…", "Preparando…", "Renderizando…", "Baixando…", "Calculando…", "Abrindo…". With an object: "Abrindo projeto…". Never an infinitive or a noun for progress, never three dots.
- Finished states use the past participle, agreeing with the noun: "Salvo", "Copiado", "Detalhes da falha copiados".
- Alert titles of the form "Keys Not Moved", "Animation Not Duplicated", "Unable to …": "Não foi possível mover os quadros principais", "Não foi possível duplicar a animação". Things that cannot happen now: "Não é possível …".
- Validation: "Digite um nome.", "Escolha uma velocidade entre 0,05 e 20".
- Developer and export errors stay precise and plain, no final period unless the English has one: "inválido", "incompatível"/"sem suporte", nó, raiz, vértice, bloco (chunk), instantâneo (snapshot), buffer, dados (payload), runtime, vinculação (binding), ambíguo, conflitante, não finito, definido (authored), validado (qualified), limite (budget), próprio (owned), real (actual), origem (source), grafo (graph), acessor (glTF accessor), visualização de buffer (buffer view), intensidade (strength). Counts in parentheses read "(necessários: %2$@; encontrados: %3$@)".
- Placeholders such as "e.g. Bounce" read "ex.: Quicar".

## Capitalisation
- Sentence case everywhere (buttons, menus, titles, headers): only the first word and proper nouns take a capital ("Copiar quadros principais selecionados", "Mostrar no Finder"). Apple's macOS menus often use Title Case in pt-BR ("Selecionar Tudo"); Voxel Max keeps sentence case on every platform, as Apple's iOS strings increasingly do. English Title Case is never copied.
- Names of other UI elements quoted in prose keep the app's own capitalisation: Toque em “OK”.
- All-caps English badges may stay all caps ("SALVANDO…").

## Punctuation and spacing
- Quotes: “…” (U+201C, U+201D) for UI names and user content, as Apple's pt-BR strings do: Apagar “%@”? Nested: ‘…’. Never « » or straight quotes.
- Ellipsis: the single character … (U+2026) with no space before it: "Exportar…", "Carregando…". If the English ends with …, the Portuguese ends with … too. Ranges written with … in English ("%.0f…%.0f°") stay as in English.
- Keep separators exactly as in the English: " · ", " → ", "/", "%@ - %@". The " - " in VXActionDescription names is used by code to build Siri and search names; never turn it into a dash.
- Mirror the English final period: fragments, labels, accessibility hints and developer errors without; full sentences with.
- No space before . , : ; ? ! and never a space between a placeholder and the following punctuation. Never doubled spaces around placeholders.

## Numbers and units
- Placeholders are formatted by the system. Literal decimals take a comma ("0,05").
- A space separates a number from its unit, as in the English: "%.2f s", "%@ fps", "8 cm". Percent and degrees take no space: "25%", "45°". Where pt-BR adds a space the English lacks ("%.2fs"), use a no-break space (U+00A0).
- Units stay Latin: s, fps, px, °, %, MB, GB, cm. Imperial sizes in help become metric. The frame shorthand "F%@" stays as in English.

## Plurals
- CLDR pt: one = 0 and 1 (and 1,5), other = 2 and more. The `plural.one` form is shown for 0 as well, so it must read for 0 and 1 ("%lld quadro principal" reads acceptably for 0 in a count; avoid "um" spelled out). Write both forms in full and make adjectives and participles agree: "%lld quadro principal selecionado" / "%lld quadros principais selecionados". "Voxel" has the plural "voxels"; "quadro principal" pluralises as "quadros principais".
- When the English has a count but no plural forms, use a label with a colon ("Quadros principais: %lld") or a wording that reads for every number.

## Keyboard and gestures
- Keep glyphs exactly (⌘ ⌥ ⇧ ⌃ ⌫ ↩︎ ⎋). In prose use the key names Apple's pt-BR Support uses, which stay in English: Command, Option, Shift, Control, Return, Delete, Esc, Tab, barra de espaço, teclas de seta. Combinations: "Command + Z".
- Gestures: toque, toque duas vezes, mantenha pressionado, arraste, passe o dedo, faça pinça, arraste com dois dedos; Mac: clique, clique duas vezes, clique com o botão direito, clique com a tecla Option pressionada, ⌘ + clique.
- Gesture names in option labels are nouns: "Toque duplo - Editar volume", "Pressionar e manter - Editar face".
- Tooltip gestures: "Press and drag" = "Pressione e arraste", "Long press" = "Mantenha pressionado", a bold <bold>SHIFT</bold> = a tecla <bold>Shift</bold>. On a macOS variant that says "Tap", write "Clique".

## English terms left in Latin
- Never translate: Voxel Max, Foundry, MagicaVoxel, Qubicle, VoxEdit, Blockbench, VMAX, VOX, QB, GLTF/glTF, GLB, OBJ, FBX, STL, USDZ, DAE, SCNZ, PNG, MP4, iCloud, Apple Pencil, Replicate, Finder, Siri, Magic Mouse, Image Playground.
- Terms Brazilian 3D and video users know, as Final Cut Pro and Motion write them: voxel (plural voxels), clipe, rig, pose, octree, pixel art, ray tracing, wireframe, Bloom, loop, IK (feminine: "a IK", "Ativar IK"; "Cinemática inversa" only as the full title), glTF terms (TRS, skin, MIME). A gizmo is a "manipulador". AR is "RA" in short labels and "realidade aumentada" in sentences. Apple writes "app" (masculine: "o app").
- Animation "Key/Keyframe" is always "quadro principal" (plural "quadros principais"), as in Apple's Keynote, Final Cut Pro and Motion; "Frame" is "quadro" (never "moldura" or "frame"); the playhead is "cursor de reprodução"; the timeline is "linha do tempo"; a track or lane is "faixa".
- Product names take the article when the sentence needs it: "o Voxel Max", "no Finder", "o Foundry".

## Length
- Menu items, buttons, segment and tab titles, column headers and toolbar labels stay short, about 1.3× the English at most. Drop articles as Apple's menus do and prefer the shorter natural wording ("Limpar seleção" over "Limpar toda a seleção atual"). "Quadro principal" is long: keep tight labels short where the English abbreviates.
- Tooltips and help text may be full sentences but add nothing the English does not say.

## Things machine drafts get wrong (fix on sight)
- "tu" forms, "Ligar/Desligar" for Turn on/off, "Excluir"/"Deletar" for Delete (Apple: Apagar), "Configurações" for Settings (Apple: Ajustes), "Concluído" for Done (Apple UIKit: OK), On/Off left in English, "moldura"/"frame" for a frame, "chave"/"tecla" for an animation key, "rosto" for a face, "floração" for Bloom, "Ativo" for Asset (it is "recurso").
- Infinitives or nouns used as progress, three dots instead of …, « » or straight quotes, an en dash "–" in place of the " - " option separator, lowercase values after it.
- Doubled spaces around placeholders, a space after 💡 or before a period ("%@ ."), English Title Case, "VoxelMax" without the space.
