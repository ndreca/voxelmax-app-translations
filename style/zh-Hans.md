# Voxel Max style guide · Simplified Chinese (zh-Hans)

Model: Apple's own Simplified Chinese UI in iOS, iPadOS and macOS (Finder/访达, Photos, Keynote, Motion, Final Cut Pro). When in doubt, write what an Apple system app would show. Terms live in `Localization/glossary/zh-Hans.md`.

## Register and address
- Leave the subject out wherever the sentence works without it, as Apple does: `无法存储场景。`, `拖移以旋转相机。`
- When the user must be named, use 您 (as macOS and Apple's permission prompts do: `您的更改将会丢失。`). Never 你.
- Requests use 请 only where the English asks the user to do something: `请输入名称。`, `请先在最新版 VoxEdit 中打开并存储该项目。` Plain descriptions need no 请.
- VoiceOver hints: English "Activate to …" becomes `激活以…` (激活以选择此关键帧). Announcements of a finished action use 已… (已添加到所选内容, 已开始录制表演).
- Technical error strings (export, runtime, glTF) stay precise and plain: `…不明确`, `找不到…`, `缺少…`, `…无效`, `…不可用`, `不支持…`. Matrix is 矩阵, transform is 变换, actor is 角色, runtime is 运行时, node is 节点, root is 根, authored is 已创作的, emission is 自发光, "not qualified" is 不受支持 / 尚不支持. Add 。 only when the English sentence has a period.

## Buttons, menu items, toolbar and segment titles
- Verb + object, no particles, no 进行/一下: `删除场景`, `拷贝调色板`, `导出场景…`, `隐藏工具栏`.
- Labels, column headers, tab and section titles are nouns: `播放`, `插值`, `帧速率`, `预览范围`.
- Toggle values: 打开 / 关闭 (Apple's Settings values); short segment values may use 开 / 关 only where space is very tight. States: 已启用 / 已停用, 已隐藏, 已选择. Announcements such as "Snap to Frames on" read 帧吸附已开启 / 帧吸附已关闭.
- New X is 新建 X (新建场景, 新建动画). About Voxel Max is `关于 Voxel Max`.
- "Turn On/Off X" is 打开 X / 关闭 X (打开 IK); "Enable IK" is 启用 IK.
- "Choose" in a button, menu item or picker title is 选取 (Apple: 选取文件…; 选取部件, 选取“%@”); in a sentence use the natural verb (请选择…, 请输入…). "Select" is 选择; "Select All" is 全选; "Deselect All" is 取消全选; "Selected X" labels read 所选 X (所选节点, 所选分支).
- Option names in the "Group - Option" pattern keep the English " - " separator and translate both sides (压力 - 高, 轮廓 - 关闭, 要塞 - 建筑). Levels are 高 / 中 / 低.
- Per-axis commands name the axis first: 沿 X 轴翻转, 绕 X 轴旋转, X 轴镜像. "… Selected" items read 删除所选项, 拷贝所选关键帧.
- Format labels put the format first, Latin names unchanged: PNG 图像, GIF 动画, VMAX 素材包, Autodesk FBX.

## Progress and status
- Progress uses Apple's 正在… pattern with the single …: 正在加载…, 正在导出…, 正在存储…, 正在处理…, 正在准备…, 正在渲染…, 正在下载…, 正在打开项目…. Without an English ellipsis the status keeps none (正在处理, 正在录制, 正在确认).
- Finished states use 已… (已存储, 已拷贝, 已删除, 已取消); short badges may use a noun or adjective (完成, 就绪, 不可用, 失败, 成功).
- Errors: `无法…。` for failures and for things that are not possible.
- Alert titles of the form "Keys Not Moved", "Interpolation Not Changed", "Animation Not Duplicated" read `无法移动关键帧`, `无法更改插值`, `无法复制动画`.
- Validation messages ("Enter a name", "Choose a speed from 0.05 to 20") read `请输入名称`, `请选择 0.05 到 20 之间的速度`; ranges in compact labels use – as in English (0–%lld).
- Undo action names and status prefixes ("Playback: %@") use the full-width colon: `播放：%@`.

## Punctuation and spacing
- Chinese text uses full-width punctuation: ，。、：；？！（）. Use 、 between list items inside a sentence. Keep the ASCII slash between paired commands as Apple's menus do (撤销/重做, 导入/导出, 目标/通道).
- Quote UI names, menu items and user-entered names with “ ” (Apple's zh-Hans quotes): 轻点“完成”，确定要删除“%@”吗？ Never corner quotes or ASCII "".
- Questions end with ？. Avoid ！ unless the English is an exclamation that must stay one.
- Fragments (labels, buttons, short status) take no 。; full sentences end with 。. Tooltips and Settings subtitles mirror the English final period.
- Apple's zh-Hans UI puts one half-width space between Chinese and Latin words or Arabic numerals: 在访达中显示, 打开 IK, 存储到 iCloud 云盘, 3 个对象, 第 %@ 帧, %.2f 秒, Foundry 模型. No space next to full-width punctuation (“Foundry”的设置, IK：打开).
- Number, ID and axis placeholders (%lld, %d, %.2f, a frame number, an identifier or axis letter in %@) take that space on both sides where they meet Chinese text. Name and text placeholders (%@ for a part, channel, interpolation or tool name) take no space: 添加%@关键帧, %@的值, %@通道; in full sentences quote user-entered names: 无法打开“%@”。
- Separators copied from English layout strings stay as they are, with their spaces: " · ", " → ", " – ", "%@ - %@". Never double spaces. Leading and trailing spaces in the English are kept.
- Pure format strings with no words (%@, %@ %@, %@, %@) stay unchanged.

## Ellipsis
- Always the single character … (U+2026), never three dots, never a space before it.
- If the English ends with …, the Chinese ends with … too: `导出…`, `重新命名…`, `正在加载…`.

## Numbers, units, counters
- Half-width Arabic numerals with a measure word where Chinese needs one: %lld 个对象, %lld 个关键帧, %lld 帧, %lld 次, %lld 项. Ordinals: 第 %@ 帧. Spelled-out English numbers in errors become numerals (version four → 第 4 版).
- Seconds in Chinese text: %.2f 秒. Units that Apple leaves in Latin keep the English form: fps, MB, px, °, %. Imperial and metric lengths in prose use Chinese units: 3 英寸, 6 英尺, 8 厘米.
- Frame shorthand F%@ (current frame) stays as in English: 当前 F%@.
- Percentages stay 50% (no space); spoken VoiceOver percentages may read 百分之 %lld.

## Plurals
- Chinese has only `plural.other`. Write one form that reads for every number, with a measure word (`%lld 个关键帧`), never 们 or a plural marker.

## Keyboard shortcuts and gestures
- Keep glyphs exactly (⌘ ⌥ ⇧ ⌃ ⌫ ↩︎ ⎋). In prose use Apple's key names as Apple Support zh-cn does: Command, Option, Shift, Control, Return, Delete, Esc, Tab, 空格键, 箭头键; combinations with a hyphen (Command-Z).
- Gestures follow Apple's zh-Hans user guides: tap 轻点, double-tap and double-click 连按两下, drag 拖移, swipe 轻扫, click 点按, two-finger tap 双指轻点, pinch 双指捏合.
- Modifier clicks: ⌘-click is 按住 ⌘ 点按; Right-click is 右键点按; long press is 长按. A toolbar "element" in tips is 工具栏项目.
- Timeline direction: keys move earlier/later = 前移/后移; the playhead moves back/forward = 后退/前进.

## English terms left in Latin
- Never translate: Voxel Max, Foundry, MagicaVoxel, Qubicle, VoxEdit, Blockbench, VMAX, VOX, QB, GLTF/glTF, GLB, OBJ, FBX, STL, USDZ, DAE, SCNZ, PNG, MP4, iCloud, Apple Pencil, Replicate, Siri, Sketchfab, AR, IK, REC, UUID, TRS, MoLang, fps, URL, JSON, MIME.
- Apple's own zh-Hans hardware names are used: Magic Mouse is 妙控鼠标 (使用妙控鼠标), as on Apple's China site and in macOS 系统设置.
- Settings rows use exactly the name of the matching app control (泛光, 轮廓, 可见辅助项, 重播速度, 约束到参考平面, 像素等距); Settings picker "Off" values read 关闭 to match the app's "X - 关闭" items.
- Finder is 访达 and the Files app is “文件” (“文件”App), as in Apple's zh-Hans UI. iCloud Drive is iCloud 云盘; app is App.
- IK stays IK; the full title "Inverse Kinematics" is 反向动力学. GenAI is 生成式 AI.

## Object Capture screens
- Guidance is polite and direct: `请将相机对准物体。`, `请移动得慢一些`. Capture is 捕捉, object is 物体, segment is 分段, "recommended" is 建议; button names inside sentences take “” and match the button (“继续”“完成”“跳过”).

## Length
- Menu items, buttons, segment and tab titles, column headers and toolbar labels stay short; Chinese is usually shorter than English, so aim for the shortest natural wording (`重新命名` not `对其进行重新命名`, `放大` not `进行放大`).
- Tooltips and help text may be full sentences but should not add content the English does not have.

## Things machine drafts get wrong (fix on sight)
- 你 instead of 您 or no subject; 的 chains; 进行/执行 padding in buttons; repeated words (自动自动, 连续连续).
- Literal word sense: Key 钥匙/键 → 关键帧, Frame 框架 → 帧, Channel 频道 → 通道, Actor 演员 → 角色, Bake 烤 → 烘焙, Order 订单 → 顺序, Editor 编辑 → 编辑器, Resume 简历 → 继续, Scale 天平 → 缩放, Tap 磁带 → 轻点, Emission 发射 → 自发光, Contract 合同 → 收缩.
- Half-width , : ( ) ? in Chinese text, three dots, double spaces and stray spaces around name placeholders.
- Progress text as a bare noun (加载 → 正在加载…); Copy as 复制 (复制 is Duplicate; Copy is 拷贝); Save as 保存 (Apple uses 存储: 存储, 存储为…, 存储副本…, 已存储, 未存储); Rename as 重命名 (Apple uses 重新命名); Share as 分享 (Apple uses 共享).
