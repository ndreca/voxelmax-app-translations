# Voxel Max style guide · Japanese (ja)

Model: Apple's own Japanese UI in iOS, iPadOS and macOS (Finder, Photos, Keynote, Motion, Final Cut Pro). When in doubt, write what an Apple system app would show. Terms live in `Localization/glossary/ja.md`.

## Register and address
- Full sentences (alerts, descriptions, help text, tooltips, VoiceOver hints, privacy strings) use です/ます: 「シーンを保存できませんでした。」「ドラッグしてカメラを回転します。」
- Never address the user as あなた; leave the subject out as Apple does.
- Requests use 〜してください only where English asks the user to do something; plain descriptions end in 〜します.
- VoiceOver hints follow Apple's pattern: 「ダブルタップすると開きます。」/「〜します。」 English "Activate to …" hints become 「実行すると〜します」 (実行するとこのキーフレームを選択します). VoiceOver announcements of a finished action use 〜しました (選択に追加しました).
- Technical error strings (export, runtime, glTF) stay precise and plain: 「〇〇があいまいです」「〇〇が見つかりません」「〇〇を利用できません」. Export as a noun is 書き出し (never エクスポート), matrix is 行列, transform is トランスフォーム, actor is アクター, runtime is ランタイム. Add 。 only when the English sentence has a period.

## Buttons, menu items, toolbar and segment titles
- Sino-Japanese verbs drop する: 削除, 複製, 保存, 選択, 表示, 共有, 作成, 圧縮. Katakana verbs drop する too: コピー, ペースト, リセット, ダウンロード.
- Native Japanese verbs keep the dictionary form, as Apple's menus do: 開く, 閉じる, 書き出す, 読み込む, 取り消す, やり直す, 続ける, 戻る.
- With an object: 〇〇を＋verb: 「シーンを削除」「パレットをコピー」「シーンを書き出す…」「ツールバーを非表示」. Never 〜する or 〜します in a button or menu title.
- Labels, column headers, tab and section titles are nouns: 「再生」「補間」「フレームレート」「プレビュー範囲」.
- Toggle values: オン / オフ. States: 有効 / 無効, 表示 / 非表示, 選択済み.
- New 〇〇 is 新規〇〇 (新規シーン, 新規アニメーション). About Voxel Max is 「Voxel Maxについて」; the About screen title alone is 情報.
- Exception: "Turn On/Off X" keeps 〜をオンにする／〜をオフにする, as Apple's own menus do (IKをオンにする).
- Option names in the "Group - Option" pattern keep the English " - " separator and translate both sides (筆圧 - 高, 輪郭線 - オフ, 横向き - 16:9). Levels are 高 / 中 / 低.
- Per-axis commands name the axis first: X軸で反転, X軸で回転, X軸で中央に配置, X軸ミラー, X方向にストレッチ. "… Selected" items read 選択項目を〜 (選択項目を削除, 選択項目をコピー).
- Format labels put the format first: PNG画像, GIFアニメーション, VMAXアセットパック; brand + format stays Latin (Autodesk FBX, Pixar USDZ, Adobe Swatch ASE).

## Progress and status
- Progress uses Apple's 〜中… pattern: 読み込み中…, 書き出し中…, 保存中…, 処理中…, 準備中…, レンダリング中…, ダウンロード中….
- With an object: 「プロジェクトを開いています…」 or 「〇〇を書き出し中…」; keep the 〜中… form when it is shorter.
- Finished states use 〜しました (保存しました, コピーしました); short badges may use a noun (完了, 準備完了, 利用不可).
- Errors: 「〇〇できませんでした。」 for failures, 「〇〇できません。」 for things that are not possible.
- Alert titles of the form "Keys Not Moved", "Interpolation Not Changed" read 「キーフレームを移動できませんでした」「補間を変更できませんでした」.
- Validation messages ("Enter a name", "Choose a speed from 0.05 to 20") end in 〜してください; ranges use 〜 (0.05〜20, 0〜%lld).
- Undo action names and status prefixes ("Playback: %@") use the full-width colon: 「再生：%@」.
- Compact progress HUD labels stay short nouns: SPP サンプル, Pct. 進捗, ETA 残り, Avg. 平均.

## Punctuation and spacing
- Japanese text uses full-width punctuation: 、。「」（）：！？ and ／ between Japanese words (取り消す／やり直す).
- Quote UI names, menu items and user-entered names with 「」: 「グループの関節ピボットを設定」を選択してください。「%@」を削除しますか？
- Questions end with ？ (シーンを削除しますか？). Avoid ！ unless the English is an exclamation that must stay one.
- Fragments (labels, buttons, short status) take no 。; full sentences end with 。.
- Settings subtitles and tooltips mirror the English final period: add 。 only when the English sentence ends with one.
- No space between Japanese and Latin text or numbers: Finderに表示, iCloudに保存, IKをオン, %lld個のキーフレーム, フレーム%@. Keep spaces inside Latin phrases (Foundry AI, Apple Pencil, Wavefront OBJ).
- Separators copied from English layout strings stay as they are, with their spaces: " · ", " → ", " – ", "%@ - %@". Do not add spaces around placeholders beyond what the English has between non-Japanese parts.
- Pure format strings with no words (%@, %@ %@, %@, %@) stay unchanged.

## Ellipsis
- Always the single character … (U+2026), never three dots, never a space before it.
- If the English ends with …, the Japanese ends with … too: 「書き出す…」「名前を変更…」「読み込み中…」.

## Numbers, units, counters
- Half-width Arabic numerals. Japanese counters follow the number without a space: %lld個のオブジェクト, %lldフレーム, %lld回, %lld件.
- Seconds in Japanese text: %.2f秒. Units that Apple leaves in Latin keep the English form and spacing: fps, MB, px, °, %.
- Frame shorthand F%@ (current frame) stays as in English.

## Plurals
- Japanese has only `plural.other`. Write one form that reads for every number, using a counter (「%lld個のキーフレーム」「%lldフレーム」) rather than a plural noun.

## Keyboard shortcuts
- Keep glyphs exactly (⌘ ⌥ ⇧ ⌃ ⌫ ↩︎ ⎋). In prose use Apple's key names: Command, Option, Shift, Control, Return, Delete, Esc, Tab, スペースバー, 矢印キー; join with ＋ as Apple Support does (Command＋Z), or copy the English form when the string shows glyphs.

## English terms left in Latin
- Never translate: Voxel Max, Foundry, MagicaVoxel, Qubicle, VoxEdit, Blockbench, VMAX, VOX, QB, GLTF/glTF, GLB, OBJ, FBX, STL, USDZ, DAE, SCNZ, PNG, MP4, iCloud, Apple Pencil, Replicate, Finder, Siri, Magic Mouse, AR, IK, fps, URL.
- Write IK as IK (インバースキネマティクス only in the full title "Inverse Kinematics").
- Katakana spelling follows Apple: フォルダ, エディタ, ユーザ, フィルタ, パラメータ, ブラウザ, スライダ, コンピュータ, マネージャ, レンダラ, ジェスチャ; but レイヤー, マーカー, カラー, プレビュー, ツールバー, ワイヤーフレーム.

## Object Capture screens
- Guidance is polite and direct: 「被写体にカメラを向けてください。」「ゆっくり動いてください」; "recommended" is おすすめします; "flip the object" is 裏返す; button names inside sentences take 「」 and match the button (「続ける」「完了」「スキップ」). Units stay as in English (3インチ, 8 cm).

## Length
- Menu items, buttons, segment and tab titles, column headers and toolbar labels stay short; prefer the shorter of two natural wordings (「名前を変更」 over 「名前を変更する」, 「拡大」 over 「ズームインする」).
- Tooltips and help text may be full sentences but should not add content the English does not have.

## Things machine drafts get wrong (fix on sight)
- Verbs ending in する/します in buttons and menu items; 〜ている/〜されている states in labels (隠されている → 非表示).
- Literal word sense: Order 注文 → 順序, Ascending 上昇する → 昇順, Editor 編集者 → エディタ, Primary 一次元 → プライマリ.
- Progress text as a noun or gerund (ロード場所... → 場所を読み込み中…).
- Half-width punctuation and stray spaces around placeholders in Japanese text.
