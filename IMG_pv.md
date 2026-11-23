# 특별편 「맞다는 건가, 틀리다는 건가?」 이미지 제작 명세서

## 1. 그림체와 고정 외형

- 16비트 RPG풍 픽셀아트, 굵은 어두운 외곽선(`#1d1a22` 계열), 명암 2~3단계, 작은 반사광.
- 장면 조명은 **낮의 연구실**(큰 창 자연광, 흰 벽, 연보라·민트·분홍 소품). 밤·네온 금지.
- 캐릭터 외형은 캐릭터 팩(`ahnboat_lab_explainer/packs/character/CHAR_lab4.md` 18-4, 5-10, 5-11)을 그대로 따른다.
- 그림 안에 글자·숫자·로고를 넣지 않는다(“p = 0.03”도 그림에 넣지 않음).

## 2. 필요한 그림 전체

| 키 | 판 | 크기 | 자리 | 상태 | 만드는 법 |
|---|---|---|---|---|---|
| `cover_pv` | L | 1920×1080 | 글 표지 | **새로 그림** | `COVER_pv.md` |
| `cover_pv_thumb` | — | 600×400 근처 | 목차·현황판 썸네일 | 표지에서 자름 | 정수배 유지 |
| `cover_pv_og` | — | 1200×630 근처 | 공유 미리보기 (`og:image`) | 표지에서 자름 | 정수배 유지 |
| `sc_pv_outro` | E | 1200×800 | 아웃트로 | **새로 그림** | 아래 3-1 |
| 캐릭터 표정 51종 | — | 96px | 말풍선·카드·대결 | 캐릭터 팩 재사용 | `src/sprites/pack96.js`에 내장 (204.5 KB) |

2026-11-24 반영 완료 — 표지 480×270, 아웃트로 300×200 격자를 찾아 ×4 NEAREST 무손실 WebP로 넣었고, 썸네일 810×540·공유 미리보기 960×504는 표지에서 정수배로 잘랐습니다.

## 3. 새로 그릴 그림 상세

### 3-1. `sc_pv_outro` — 화해한 회의실

- 대결이 **조건부(판정 보류)**로 끝났으므로 누구도 승자 자리에 서지 않는다.
- 구도: 창가에 화분 두 줄, 뒤 칠판에 종 모양 곡선과 **길이가 같은 막대 두 개**(구간)만. 인턴팀과 X팀이 섞여 앉아 모아가 따라 준 차를 마신다. 박사는 칠판 옆에 서서 손바닥으로 곡선을 가리키고, 초파리 연구원은 커피잔, 주판봇은 주판을 내려놓고 쉰다.
- 표정: 박사 `doc_magic`, 조수 `asst_report`, 초파리 `fly_coffee`, 주판봇 `robo_calc`, 시아 `sia_smile`, 모아 `moa_tea`, X1~X3 `x?_e01`(반짝이는 웃음).

```
16-bit RPG pixel art, bold dark outlines, 3:2 composition, 1200x800, bright daytime laboratory
meeting room, window light from the upper right, two short rows of potted seedlings on the windowsill,
a whiteboard with one blank bell-shaped curve and two equal-length horizontal bars, no writing.
Nine characters relaxing together after an argument, mixed seating, sharing tea from a pink teapot:
[same nine characters as the cover prompt in COVER_pv.md]. The chibi scientist stands beside the
board gesturing at the curve with an open palm; the fruit fly researcher holds a coffee cup; the boxy
CRT robot has set its abacus down. Nobody stands in a winner's pose.
No text, no letters, no numbers, no logos. No night scene.
```

## 4. 일관성 지침

- 키 순서: 박사 1.00 · X2 0.95 · 조수 0.90 · 시아 0.88 · X1 0.85 · 모아 0.84 · 주판봇 0.72 · X3 0.60 · 초파리 0.41.
- 박사·조수·시아·모아는 좌우 반전 금지. 초파리·주판봇·X는 반전 허용.
- 실루엣 X1~X3에는 정체를 짐작할 단서를 넣지 않는다.

## 5. 넘겨받은 뒤 처리

1. 받은 PNG의 원래 픽셀 격자 크기를 찾는다(보통 생성 PNG의 1/4).
2. 그 격자로 줄인 뒤 `NEAREST`로 정수배만 키워 무손실 WebP로 저장한다. 1600×900처럼 정수배가 아닌 크기로 줄이지 않는다.
3. `assets/img/`에 두고, `src/parts/`의 주석 자리를 `<img class="shot" data-src=…>`로 바꾼 뒤 `python3 src/build.py`.
4. `cover_manifest.json`의 해당 항목 `status`를 `ok`로 바꾼다.

## 6. 체크리스트

- [ ] 그림 안 글자 0 · 실존 로고 0
- [ ] 아웃트로 표정이 대결 결과(C)와 맞다
- [ ] 4배 확대 시 픽셀 경계 또렷
- [ ] 장면 그림 합계 600 KB 이하
