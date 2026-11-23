# 글 표지 지시문 · `cover_pv`

| 항목 | 값 |
|---|---|
| 페이지 | 특별편 · 맞다는 건가, 틀리다는 건가? — 매번 헷갈리는 p-value, 한 번에 이해하기 |
| 키 | `cover_pv` |
| 판 | L (1920×1080 이상, 16:9) |
| 반영 | 픽셀아트 원래 격자(보통 생성 PNG를 4로 나눈 크기, 예 480×270)를 찾아 `NEAREST` 정수배로만 키운 무손실 WebP 1920×1080 |
| 주제 은유 | **회의실 말다툼과 말리기** — 같은 p = 0.03을 두고 여섯 명이 다투고 세 명이 말린다 |
| 등장 | 아홉 명 (인턴 시아 · 인턴 모아 · 조수 하루 · 미공개 X1~X3 · 박사 · 초파리 연구원 · 주판봇) |
| 그림체 | 16비트 RPG풍 픽셀아트, 흰 배경 계열의 낮의 연구실 |
| 안전 영역 | 왼쪽 아래 28%는 제목이 얹히므로 단순하게 비운다. 얼굴은 가장자리에서 60px 안쪽 |

## Genspark 등에 붙여 넣기

### 한국어 지시

첨부한 캐릭터 기본 그림(박사·조수 하루·초파리 연구원·주판봇·인턴 시아·인턴 모아·미공개 실루엣 X1~X3)과 **같은 캐릭터, 같은 그림체**로 16:9 가로 표지 한 장을 만들어 주세요.

- 그림체는 16비트 RPG풍 픽셀아트입니다. 굵은 어두운 외곽선, 명암 2~3단계, 작은 반사광.
- 장소는 낮의 연구실 회의실입니다. 오른쪽 위 큰 창으로 자연광이 들어오고, 흰 벽에 연보라·민트 소품이 있습니다. 밤·어둠·네온 분위기는 쓰지 마세요.
- 가운데 긴 회의 탁자 위에 **작은 화분 두 줄**(왼쪽 줄은 조금 더 크게 자람)이 놓여 있고, 뒤쪽 칠판에는 **글자 없는 종 모양 곡선 하나**와 오른쪽 끝을 칠한 작은 꼬리가 그려져 있습니다.
- 탁자 왼쪽에는 인턴 시아·인턴 모아·조수 하루가, 오른쪽에는 실루엣 세 명(X1~X3)이 서서 서로를 향해 손가락으로 가리키며 다툽니다. 모두 화가 났다기보다 진지하게 우기는 표정입니다.
- 탁자 가운데 앞쪽에서 박사가 두 손바닥을 펴 양쪽을 말리고, 초파리 연구원은 탁자 위 화분 하나를 돋보기로 들여다보고, 주판봇은 나무 주판을 들어 “계산해 보자”는 몸짓을 합니다.
- 실루엣 X1~X3은 남흑색 몸 + 흰 점 눈 + 포인트 소품 하나(X1 분홍 리본, X2 청록 안경 반사, X3 노란 방울)만 보이게 해 주세요. 얼굴·성별·나이를 짐작할 단서는 넣지 마세요.
- 키 순서: 박사 ≥ X2 > 조수 > 시아 > X1 > 모아 > 주판봇 > X3 > 초파리 (박사 1.00 · X2 0.95 · 조수 0.90 · 시아 0.88 · X1 0.85 · 모아 0.84 · 주판봇 0.72 · X3 0.60 · 초파리 0.41).
- **그림 안에 글자·숫자·로고를 넣지 마세요.** 칠판의 곡선과 화분만 그리고, “p = 0.03” 같은 글자는 넣지 않습니다. 제목은 HTML로 얹습니다.
- 박사·조수·시아·모아는 좌우를 뒤집지 마세요(브릿지·앞머리·리본 방향이 정해져 있습니다).
- 무기·담배·술·피, 실존 인물이나 기업 로고는 넣지 마세요.

### 영어 프롬프트

```
16-bit RPG pixel art, bold dark outlines, 2-3 tone shading, small specular highlights,
16:9 wide composition, 1920x1080, bright daytime palette, white walls.

Scene: a sunlit meeting room inside a bright white laboratory. Large window light from the upper right,
lavender and mint props. A long meeting table in the centre with two short rows of small potted
seedlings on it (the left row slightly taller). Behind the table a whiteboard with a single blank
bell-shaped curve, its right tail lightly shaded. No writing on the board.

Left of the table, three characters pointing across the table, arguing earnestly (not angry):
- a quiet girl intern with waist-length straight jet-black hair and side-swept bangs, no hair
  accessory, grey eyes, small silver drop earrings, long-sleeved charcoal black maid dress with a large
  grey ribbon and an ankle-length white frilled apron;
- a gentle girl intern with long ash-beige hair wavy at the ends, a white frilled maid headband and a
  small white ribbon above the left ear, amber eyes, white shirt with a red-and-navy check ribbon tie,
  camel knit cardigan, white frilled apron, black skirt;
- a girl researcher with long pink hair in two round buns and a navy streak, blue eyes, white lab coat
  over a lavender hoodie, jeans.
Right of the table, three mysterious silhouettes pointing back: dark navy-black bodies with white dot
eyes only, one with a small pink ribbon, one with a teal glint on glasses, one (shortest) with a small
yellow bell. No facial features beyond the dot eyes.

Front centre, calming both sides:
- a chibi scientist with thin teal rectangular glasses, black hair with one white streak, small
  ponytail, white lab coat over black vest and tie, both palms raised toward each side;
- an anthropomorphic fruit fly researcher (smallest), black body, big red compound eyes, blue helmet
  with a gold stripe and pink and blue cables, white lab coat over black vest, black gloves,
  transparent wings, inspecting one seedling pot with a magnifying glass;
- a boxy beige retro CRT-monitor robot with a dark green screen face and mint pixel eyes, short
  antenna topped with an abacus bead, grey segmented arms, two tank treads, raising a wooden abacus.

Keep the lower-left quarter visually simple and uncluttered.
No text, no letters, no numbers, no logos anywhere. No weapons, no alcohol, no blood.
No night scene, no neon lighting.
```

## 받은 뒤 반영

1. 원래 격자 크기를 찾아(가장자리 픽셀 묶음 크기로 판단) `NEAREST`로 정수배만 키워 1920×1080 무손실 WebP로 저장 → `assets/img/cover_pv.webp`.
2. 같은 원본에서 잘라 `cover_pv_thumb.webp`(600×400 근처 정수배), `cover_pv_og.webp`(1200×630 근처 정수배)를 만든다.
3. `src/parts/p1_head.html`의 주석 자리를 아래 한 줄로 바꾸고 `python3 src/build.py`로 다시 조립한다.

```html
<img class="shot" data-src="assets/img/cover_pv.webp" width="1920" height="1080" alt="낮의 연구실 회의 탁자 위에 화분 두 줄과 종 모양 곡선이 그려진 칠판. 인턴 두 사람과 조수 하루, 실루엣 세 사람이 서로 다른 쪽을 가리키며 다투고, 박사와 초파리 연구원, 주판봇이 가운데서 말리고 있다.">
```

## 점검 목록

- [ ] 아홉 명 모두 나왔고 키 순서가 맞다
- [ ] 실루엣 X1~X3에 얼굴·성별 단서가 없다
- [ ] 그림 안 글자·숫자 0
- [ ] 박사·조수·시아·모아가 좌우 반전되지 않았다
- [ ] 4배 확대해도 픽셀 경계가 또렷하다(흐릿하면 정수배가 아닌 것)
