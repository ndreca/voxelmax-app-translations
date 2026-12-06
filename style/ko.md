# Voxel Max style guide · Korean (ko)

Model: Apple's own Korean UI in iOS, iPadOS and macOS (Finder, 사진, Keynote, Freeform, Final Cut Pro, Pixelmator Pro). When in doubt, write what an Apple system app would show. Terms live in `glossary/ko.md`.

## Register and address
- Full sentences (alerts, descriptions, help text, tooltips, VoiceOver hints, privacy strings) use the formal 합니다체, as Apple does: `장면을 저장할 수 없습니다.` `드래그하여 카메라를 회전합니다.`
- Requests and instructions use 하십시오, Apple's form throughout macOS and iOS (`다시 시도하십시오.` `이름을 입력하십시오.` `먼저 VoxEdit에서 프로젝트를 열고 저장하십시오.`). Gentle suggestions ("Try …") use 해 보십시오. Never mix in 해요체 (하세요, 해요, 돼요).
- Leave the subject out as Apple does. Never 당신/여러분; where a person must be named, use 사용자 (`사용자의 Mac`).
- Questions use 하겠습니까?: `‘%@’을(를) 삭제하겠습니까?` `변경 사항을 저장하겠습니까?`
- Tooltips and help text describe in the third person with 합니다 (`선택한 오브젝트를 복제합니다`). Mirror the English final period: add `.` only when the English has one.
- Toggle descriptions open "When enabled, …" with `켜면 …` and "When disabled, …" with `끄면 …` (`켜면 기존 복셀 위에만 그립니다`). Settings subtitles follow the same rule and, like every row, take a final `.` only when the English has one.
- VoiceOver hints follow Apple: `선택하려면 두 번 탭하십시오.`; English "Activate to …" becomes `…하려면 활성화하십시오.` Announcements of a finished action are short states (`선택 항목에 추가됨`, `복사됨`) or `…했습니다.` when the English is a sentence.

## Buttons, menu items, toolbar and segment titles
- Noun forms, as Apple's menus: Sino-Korean verbs drop 하다/하기 (삭제, 복제, 복사, 저장, 공유, 선택, 생성, 이름 변경, 실행 취소, 실행 복귀); native verbs use the -기 noun (열기, 닫기, 보기, 가리기, 지우기, 켜기, 끄기, 뒤집기, 늘이기, 붙여넣기, 오려두기, 내보내기, 가져오기, 건너뛰기). Never 하기/합니다 in a title: 복사 (not 복사하기), 삭제 (not 삭제하기).
- With an object: object + command, no particle: `장면 삭제`, `팔레트 복사`, `장면 내보내기…`, `도구 막대 가리기`, `Finder에서 보기`. Use a particle only where Apple does for direction (`맨 앞으로 가져오기`, `클립보드에서 새로 만들기`, `%@(으)로 이동`).
- Labels, column headers, tab and section titles are nouns: 재생, 보간, 프레임률, 미리보기 범위.
- Toggle values: 켬 / 끔. States: 활성화됨 / 비활성화됨, 표시됨 / 가려짐, 선택됨. "Turn On/Off X" is `X 켜기` / `X 끄기`; "Enable/Disable X" is `X 활성화` / `X 비활성화`.
- New X is `새로운 X` (Apple: 새로운 폴더, 새로운 프로젝트); a bare "New" button is 신규. About Voxel Max is `Voxel Max에 관하여`; the About screen title alone is 정보.
- "Selected X" reads `선택한 X` (Apple's dominant form): 선택한 키 프레임 복사, 선택한 오브젝트 삭제. "… Selected" with no noun reads `선택 항목 …` (선택 항목 삭제).
- Option names in the "Group - Option" pattern keep the English " - " separator and translate both sides (`압력 - 높음`, `윤곽선 - 끔`, `가로 - 16:9`). Levels are 높음 / 중간 / 낮음.
- Per-axis commands name the axis first: `X축 뒤집기`, `X축 회전`, `X축 미러`, `X축 늘이기`.
- Format labels put the format first, Latin names unchanged: `PNG 이미지`, `GIF 애니메이션`, `VMAX 에셋 팩`, `Autodesk FBX`.

## Progress and status
- Progress uses Apple's `… 중…` pattern: 로드 중…, 저장 중…, 내보내는 중…, 가져오는 중…, 여는 중…, 처리 중…, 준비 중…, 렌더링 중…, 다운로드 중…, 연결 중…, 대기 중…. With an object: `프로젝트 여는 중…`, `‘%@’ 여는 중…`, `장면 내보내는 중…`. Without an English ellipsis keep none (처리 중, 녹화 중).
- Finished short states use 됨 (저장됨, 복사됨, 삭제됨, 취소됨, 완료됨); short badges may use a noun (완료, 준비됨, 사용할 수 없음, 실패).
- Errors in sentences: `…할 수 없습니다.` for failures and impossibilities; `…이(가) 없습니다.`, `…을(를) 찾을 수 없습니다.` for missing things.
- Alert titles drop the verb ending, as Apple does: `문서를 열 수 없음`, `장면을 저장할 수 없음`. "Keys Not Moved", "Interpolation Not Changed" read `키 프레임을 이동할 수 없음`, `보간을 변경할 수 없음`.
- Validation messages end in 하십시오: `이름을 입력하십시오.` `0.05~20 사이의 속도를 선택하십시오.` Ranges in sentences use `~`; compact labels keep the English `–` (0–%lld).
- Undo action names and status prefixes keep a half-width colon and a space: `재생: %@`.

## Technical error strings (export, import, runtime, glTF)
- English sentences become 합니다 sentences (`…할 수 없습니다`, `…이(가) 모호합니다`, `…이(가) 충돌합니다`); "Invalid X" fragments read `유효하지 않은 X`; "… is not qualified" reads `…은(는) 아직 지원되지 않습니다`. Add `.` only when the English has one.
- Terms: matrix 행렬, math transform 변환 (UI transform channel/tool 변형), node 노드, root 루트, actor 액터, runtime 런타임, native 네이티브, portable 이식 가능한, qualified 검증된, authored 작성된, budget 한도, payload 페이로드, binding 바인딩, ancestry 상위 계층, parent 상위 항목, vertex 꼭짓점, emission 발광, rest pose 기본 자세, directory 디렉토리.

## Object Capture screens
- The physical thing being scanned is 물체 (피사체 when the camera is aimed at it); a capture pass is 구간. Guidance uses 하십시오 (`물체 주위를 천천히 이동하십시오.`); button names inside sentences take ‘ ’ and match the button (‘계속’, ‘완료’, ‘건너뛰기’). Units read 3인치(8 cm).

## Punctuation and spacing
- Korean uses half-width punctuation: . , ? ! : ( ) with a space after , . ? ! : when text follows. No full-width forms.
- Quote UI names, menu items and user-entered names with Apple's single curly quotes ‘ ’: `‘%@’을(를) 삭제하겠습니까?` `‘그룹 관절 피벗 설정’을 선택하십시오.` Never straight quotes or 「」.
- Particles after placeholders use Apple's paired forms with no space: 을(를), 이(가), 은(는), 와(과), (으)로, (이)라는, (이)며. After a known Latin word pick the real particle by its Korean reading: Voxel Max를, Foundry를, IK를, iCloud에, Finder에서, Mac에서, iPhone으로, MagicaVoxel로, VoxEdit을.
- Standard Korean word spacing (띄어쓰기). No space between a Latin word, number or placeholder and an attached particle, counter or unit (iCloud에, %lld개, %.2f초, 3D로, F%@). A space between a Latin name and a following Korean noun (Blockbench 모델, PNG 이미지, IK 목표, Foundry 모델).
- Separators copied from English layout strings stay as they are, with their spaces: " · ", " → ", " – ", "%@ - %@". Never add spaces around placeholders beyond the English (`%1$@, %2$@`, not `%1$@ , %2$@`).
- Pure format strings with no words (%@, %@ %@, %@, %@) stay unchanged.

## Ellipsis
- Always the single character … (U+2026), never three dots, never a space before it.
- If the English ends with …, the Korean ends with … too: `이름 변경…`, `내보내기…`, `로드 중…`.

## Numbers, units, counters
- Arabic numerals. Counts put the number first, as Apple does: `%lld개의 오브젝트` in sentences, `%lld개 항목`, `%lld개 선택됨` in compact labels. Frames and seconds take their own counter: `%lld프레임`, `%.2f초`, `%lld회`.
- Units Apple leaves in Latin keep the English form and spacing: fps, MB, px, °, %.
- Frame shorthand F%@ (current frame) stays as in English.

## Plurals
- Korean has only `plural.other`. Write one form that reads for every number, with a counter, never a plural marker 들 on counted nouns.

## Keyboard shortcuts
- Keep glyphs exactly (⌘ ⌥ ⇧ ⌃ ⌫ ↩︎ ⎋). In prose use Apple's key names in Latin: Command, Option, Shift, Control, Return, Delete, Esc, Tab; 스페이스 바, 화살표 키. Combinations follow Apple Support: Command-Z.

## Gestures and time direction
- Gestures in hints: 탭, 두 번 탭, 길게 누르기, 쓸어넘기기 (never 스와이프), 드래그, 이중 클릭, 오른쪽 클릭, ⌘-클릭.
- Playhead Back / Forward follow Final Cut Pro: `10프레임 뒤로`, `한 프레임 앞으로`. Moving keys Earlier / Later keep the glossary titles (`선택 항목을 1프레임 앞으로 이동`); tooltip sentences use the unambiguous `앞당깁니다` / `늦춥니다`.

## English terms left in Latin
- Never translate: Voxel Max, Foundry, MagicaVoxel, Qubicle, VoxEdit, Blockbench, VMAX, VOX, QB, GLTF/glTF, GLB, OBJ, FBX, STL, USDZ, DAE, SCNZ, PNG, MP4, iCloud, Apple Pencil, Replicate, Finder, Siri, Mac, iPhone, iPad, Magic Mouse, AR, IK, fps, URL.
- Loanword spelling follows Apple: 메쉬, 텍스처, 프리셋, 오프셋, 피벗, 레이어, 팔레트, 브러시, 렌더링, 타임라인, 키 프레임, 재생헤드, 윈도우, 도구 막대, 그라디언트, 스포이드, 인스펙터, 사이드바.

## Length
- Menu items, buttons, segment and tab titles, column headers and toolbar labels stay short; aim for no more than about 1.3x the English length under 25 characters. Prefer the shorter of two natural wordings (`이름 변경` over `이름 변경하기`, `확대` over `확대하기`).
- Tooltips and help text may be full sentences but should not add content the English does not have.

## Things machine drafts get wrong (fix on sight)
- 해요체 or mixed endings; 하기/합니다 in buttons; 숨기기 (Apple: 가리기); 수출 for Export (내보내기); 키프레임 without the space (Apple: 키 프레임).
- Literal word sense: 예비 for Preview (미리보기), 무료 for "free" space (사용 가능), 사지 for an IK limb (팔다리), 개체 for Object (오브젝트), 공백 for Spacing (간격).
- Stray spaces around placeholders and before counters (`%1$@ , %2$@`, `%lld 프레임`).
- Missing or wrong particles after placeholders (`%@는` → `%@은(는)`).
