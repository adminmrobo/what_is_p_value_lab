**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# 맞다는 건가, 틀리다는 건가? — 매번 헷갈리는 p-value, 한 번에 이해하기

연구실 해설 대시보드 **특별편**입니다. 외부 라이브러리 없는 단일 HTML 파일이라 더블클릭하면 바로 열리고, GitHub Pages에서는 저장소 주소 그대로 열립니다.

글 · 안상선 ([소개](https://adminmrobo.github.io/who_am_i/who_am_i.html)) · (주)M-Robo 대표

**바로 보기:** https://adminmrobo.github.io/what_is_p_value_lab/

## 언어

이 시리즈는 한국어 원본과 외국어판 6개로 볼 수 있다.

- 고르는 방법: 화면 최상단 메뉴의 🌐 언어 선택 상자나 오른쪽 아래 🌐 배너에서 고른다. 고른 언어는 브라우저에 기억된다.
- 자동 전환: 한국어 페이지에 처음 들어오면, 브라우저 언어가 지원 언어일 때 그 언어판으로 옮겨 간다. 번역판 주소로 들어오면 그대로 연다.
- 주소 끝에 `?lang=en`처럼 붙이면 그 언어로 바로 연다.
- 언어판 파일은 `이름.언어코드.html` 꼴이다.

<!-- i18n:langtable -->
| 언어 | 파일 이름 | 바로 보기 |
|---|---|---|
| 한국어 | `index.html` | [바로 보기](https://adminmrobo.github.io/what_is_p_value_lab/index.html) |
| English | `index.en.html` | [바로 보기](https://adminmrobo.github.io/what_is_p_value_lab/index.en.html) |
| 中文 | `index.zh.html` | [바로 보기](https://adminmrobo.github.io/what_is_p_value_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [바로 보기](https://adminmrobo.github.io/what_is_p_value_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [바로 보기](https://adminmrobo.github.io/what_is_p_value_lab/index.uz.html) |
| Русский | `index.ru.html` | [바로 보기](https://adminmrobo.github.io/what_is_p_value_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [바로 보기](https://adminmrobo.github.io/what_is_p_value_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 줄거리

인턴 모아의 화분 비료 실험에서 **p = 0.03**이 나왔습니다.

- **1막 · 인턴팀** — 인턴 시아, 인턴 모아, 조수 하루가 결과를 읽고 셋 다 잘못 읽습니다.
- **2막 · 미공개 X팀** — X1~X3가 “우리를 NPC라고 무시하냐”며 바로잡으러 나서지만, 더 그럴듯하게 틀립니다.
- **3막 · 진정** — 두 편이 다투자 주판봇(계산), 초파리 연구원(재현), 박사(정리)가 말리고, 일곱 단계의 실험으로 하나씩 확인합니다.

| 누구 | 오해 | 바로잡는 단계 |
|---|---|---|
| 인턴 시아 | p는 귀무가설이 참일 확률 | ① 귀무가설의 세계 |
| 조수 하루 | α 5%는 결론이 틀릴 확률 | ② 5% 경보 · ③ 연구 1,000개 |
| 인턴 모아 | 유의하지 않으면 효과가 없다 | ④ 못 잡은 효과 |
| 미공개 X1 | p가 작을수록 효과가 크다 | ⑤ 효과 크기와 표본 크기 |
| 미공개 X2 | 1 − p는 재현 확률 | ⑥ 재현 버튼 |
| 미공개 X3 | 0.049는 합격, 스무 개 재면 하나는 걸린다 | ⑤ 문턱 · ⑥ 다트 스무 개 |
| 모두 | AI의 훈련·테스트 검증과 통계의 모집단·표본 검증 | ⑦ 특별 대담 |

## 직접 만지는 모형

| 단계 | 모형 | 보이는 것 |
|---|---|---|
| ① | 귀무가설 세계 시뮬레이터 | 효과 0인 세계에서 실험 1,000번 → \|t\| ≥ 2.28 비율이 p(0.029)로 수렴 |
| ② | p값 분포 모형 | 효과 0이면 p가 고르게 흩어지고 5%가 잘못 울림(α) |
| ③ | 연구 1,000개 격자 | 기저율 10%·검정력 80%면 ‘유의’의 36%가 가짜 |
| ④ | 검정력 모형 | 효과가 진짜 있어도 화분 10개씩이면 약 81%를 놓침 |
| ⑤ | 효과·표본 분리 모형 | 화분 10,000개면 1.25mm 차이도 p = 0.0004 / 0.049와 0.051 비교 |
| ⑥ | 재현 버튼 · 다트 스무 개 | p = 0.03의 재현 확률 약 58% / 측정 20개 중 하나 이상 유의 64% |
| ⑦ | 시험지 재사용 모형 | 실력 70% 모델 20개 중 1등이 76%로 보였다가 새 시험지에서 70%로 |
| 대결 | ‘유의’ 결과 100개 중 진짜는? | 기저율 10%면 64%(초파리), 50%면 94%(주판봇) → **C 조건부** |

마지막에 **해석 연습장**(문장 10개 O/X), 확인 퀴즈 16문항, 지식 색인(점 71·관계 73)과 온톨로지·서지 꾸러미(ZIP)가 있습니다.

## 숫자를 읽는 규칙

- 화면의 모의실험 수치는 모두 **시드를 고정한 설명용 모형**이며 실제 측정값이 아닙니다. 캔버스마다 도장이 붙습니다.
- 화분 실험 A·B의 평균 차이·표준편차·화분 수는 예시값이고, t·p·구간은 그 값으로 계산했습니다(t = 2.277, p = 0.0285 / t = 1.252, p = 0.227).
- 문헌 수치(재현 사업 97% → 36%, ImageNet 새 시험지 11~14%p 하락 등)는 각주 번호와 바닥글 출처가 붙습니다.
- 이 저장소의 자료는 교육용입니다.

## 파일

| 파일 | 내용 |
|---|---|
| `index.html` | 본문 (빌드 결과물, 단일 HTML, 외부 요청은 글꼴 하나) |
| `src/parts/` | 본문 조각 (머리·1~3막·①~⑦단계·대결·정리·데이터·공용 모듈·패널) |
| `src/gen_data.py` | 지식 색인·JSON-LD·참고문헌(CSL)·페이지 메타 생성 |
| `src/build.py` | 조립 — `python3 src/build.py` 한 번이면 `index.html`이 다시 만들어집니다 |
| `src/sprites/pack96.js` | 캐릭터 팩에서 뽑은 표정 51종 (96px, 204.5 KB) |
| `COVER_pv.md` | 글 표지 지시문 (한국어 지시 + 영어 프롬프트 + 반영 절차) |
| `IMG_pv.md` | 이미지 제작 명세서 (표지·아웃트로·썸네일) |
| `assets/img/` | 표지·아웃트로·썸네일·공유 미리보기 그림 |
| `cover_manifest.json` | 표지·장면 그림, 온톨로지, 번역 언어 현황 |
| `docs/REVIEW_pv.md` | 점검 기록과 교수법 자가 채점 |

## 그림

| 파일 | 크기 | 원래 격자 → 확대 |
|---|---|---|
| `assets/img/cover_pv.webp` | 1920×1080 | 480×270 → ×4 (NEAREST, 무손실 WebP) |
| `assets/img/sc_pv_outro.webp` | 1200×800 | 300×200 → ×4 |
| `assets/img/cover_pv_thumb.webp` | 810×540 | 표지 가운데 405×270 → ×2 |
| `assets/img/cover_pv_og.webp` | 960×504 | 표지 480×252 → ×2 (공유 미리보기) |

16비트 RPG 픽셀아트, Genspark 제작. 프롬프트는 `COVER_pv.md`, `IMG_pv.md`에 있습니다.

## 라이선스

문서와 코드는 저자에게 문의해 주세요. **캐릭터(박사·조수 하루·초파리 연구원·주판봇·인턴 시아·인턴 모아·미공개 X1~X3)의 이름·설정·그림은 저작권자 안상선에게 있으며 허락 없이 사용할 수 없습니다.**

기준 시점 2026-11-24

---

<a id="en"></a>

# Is it right or wrong? — Understanding the p-value you always get confused about, in one go

This is a **special edition** of the lab explainer dashboard. It is a single HTML file with no external libraries, so it opens with a double-click and loads from the repository URL on GitHub Pages.

Written by Ahn Sangsun ([About](https://adminmrobo.github.io/who_am_i/who_am_i.html)) · CEO, M-Robo Inc.

**Open now:** https://adminmrobo.github.io/what_is_p_value_lab/index.en.html

## Language

This series is available in the original Korean and six translations.

- To choose: use the 🌐 language selector in the top menu or the 🌐 banner in the lower right. Your choice is remembered in the browser.
- Auto-switch: on first visit to the Korean page, if the browser language is supported, it moves you to that language version. Opening a translated address keeps that version.
- Append `?lang=en` (and so on) to the address to open it directly in that language.
- Translated files are named `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | Open now |
|---|---|---|
| 한국어 | `index.html` | [Open now](https://adminmrobo.github.io/what_is_p_value_lab/index.html) |
| English | `index.en.html` | [Open now](https://adminmrobo.github.io/what_is_p_value_lab/index.en.html) |
| 中文 | `index.zh.html` | [Open now](https://adminmrobo.github.io/what_is_p_value_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Open now](https://adminmrobo.github.io/what_is_p_value_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open now](https://adminmrobo.github.io/what_is_p_value_lab/index.uz.html) |
| Русский | `index.ru.html` | [Open now](https://adminmrobo.github.io/what_is_p_value_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open now](https://adminmrobo.github.io/what_is_p_value_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Storyline

In intern Moa's fertilizer-on-pots experiment, **p = 0.03** came out.

- **Act 1 · Intern team** — Intern Sia, Intern Moa, and assistant Haru read the result and all three misread it.
- **Act 2 · Secret team X** — X1 to X3 rush in, insisting "you're treating us as NPCs!" to set things straight, but they are wrong in a more convincing way.
- **Act 3 · Calming down** — As the two sides argue, AbaBot (calculation), the Fruit Fly Researcher (replication), and the Doctor (summary) step in and check each point one by one through seven stages of experiments.

| Who | Misconception | Correcting stage |
|---|---|---|
| Intern Sia | p is the probability the null hypothesis is true | ① The null-hypothesis world |
| Assistant Haru | α of 5% is the probability the conclusion is wrong | ② 5% alarm · ③ 1,000 studies |
| Intern Moa | If not significant, there is no effect | ④ The effect that was missed |
| Secret X1 | The smaller p, the bigger the effect | ⑤ Effect size and sample size |
| Secret X2 | 1 − p is the replication probability | ⑥ The replicate button |
| Secret X3 | 0.049 passes, and measuring twenty times, one always gets caught | ⑤ The threshold · ⑥ Twenty darts |
| Both | AI training/test validation and statistical population/sample validation | ⑦ Special roundtable |

## Models you can touch

| Step | Model | What you see |
|---|---|---|
| ① | Null-world simulator | 1,000 experiments in a world with effect 0 → \|t\| ≥ 2.28 비율이 p(0.029)로 수렴 |
| ② | p-value distribution model | With zero effect, p spreads evenly and 5% rings falsely (α) |
| ③ | Grid of 1,000 studies | With base rate 10% and power 80%, 36% of 'significant' results are false |
| ④ | Power model | Even with a real effect, at 10 pots per group about 81% are missed |
| ⑤ | Effect and sample separation model | With 10,000 pots, even a 1.25 mm difference gives p = 0.0004 / comparing 0.049 and 0.051 |
| ⑥ | Replicate button · twenty darts | Replication probability of p = 0.03 is about 58% / at least one significant in 20 measurements 64% |
| ⑦ | Test set reuse model | Of 20 models with 70% skill, the top one appeared at 76%, then fell to 70% on a new test set |
| Showdown | Of 100 "significant" results, how many are real? | With base rate 10%, 64% (Fruit Fly); at 50%, 94% (AbaBot) → **C conditional** |

At the end there is an **interpretation workbench** (10 statements, true/false), a 16-question quiz, a knowledge index (71 nodes, 73 relations), and an ontology & bibliography package (ZIP).

## Rules for reading the numbers

- All simulation figures on screen are **illustrative models with fixed seeds**, not real measurements. Each canvas carries a stamp to that effect.
- The average difference, standard deviation, and pot counts for fertilizer experiments A and B are example values; t, p, and intervals were calculated from them (t = 2.277, p = 0.0285 / t = 1.252, p = 0.227).
- Literature figures (for example, reproducibility project 97% → 36%, ImageNet drop of 11–14 points on a new test set) carry footnote numbers and sources in the footer.
- The materials in this repository are for educational use.

## Files

| Files | Content |
|---|---|
| `index.html` | Body (build output, single HTML, one external request for a font) |
| `src/parts/` | Body fragments (header, Acts 1–3, stages ①–⑦, showdown, summary, data, shared module, panels) |
| `src/gen_data.py` | Generation of knowledge index, JSON-LD, bibliography (CSL), and page metadata |
| `src/build.py` | Assembly — a single `python3 src/build.py` rebuilds `index.html` |
| `src/sprites/pack96.js` | 51 expressions extracted from the character pack (96px, 204.5 KB) |
| `COVER_pv.md` | Cover instruction for the post (Korean instructions + English prompt + update procedure) |
| `IMG_pv.md` | Image production spec (cover, outro, thumbnail) |
| `assets/img/` | Cover, outro, thumbnail, and share preview images |
| `cover_manifest.json` | Cover and scene art, ontology, translation language status |
| `docs/REVIEW_pv.md` | Review log and self-scoring of teaching method |

## Figure

| Files | Size | Original grid → enlarged |
|---|---|---|
| `assets/img/cover_pv.webp` | 1920×1080 | 480×270 → ×4 (NEAREST, lossless WebP) |
| `assets/img/sc_pv_outro.webp` | 1200×800 | 300×200 → ×4 |
| `assets/img/cover_pv_thumb.webp` | 810×540 | Center of cover 405×270 → ×2 |
| `assets/img/cover_pv_og.webp` | 960×504 | Cover 480×252 → ×2 (share preview) |

16-bit RPG pixel art, produced with Genspark. Prompts are in `COVER_pv.md` and `IMG_pv.md`.

## License

For documents and code, please contact the author. **The names, settings, and artwork of the characters (the Doctor, assistant Haru, Fruit Fly Researcher, AbaBot, Intern Sia, Intern Moa, Secret X1–X3) belong to the copyright holder, Ahn Sangsun, and may not be used without permission.**

As of 2026-11-24

---

<a id="zh"></a>

# 到底是对还是错？——每次都混淆的 p-value，一次弄懂

这是实验室解说仪表盘的**特别篇**。这是不依赖外部库的单一 HTML 文件，双击即可打开，在 GitHub Pages 上也可以直接用仓库地址打开。

文章 · 安相善（[简介](https://adminmrobo.github.io/who_am_i/who_am_i.html)） · M-Robo 公司 CEO

**直接查看：** https://adminmrobo.github.io/what_is_p_value_lab/index.zh.html

## 语言

本系列有韩语原版和 6 个外语版本。

- 选择方法：在页面顶部菜单的 🌐 语言选择框或右下角的 🌐 横幅中选择。所选语言会保存在浏览器中。
- 自动切换：首次进入韩语页面时，如果浏览器语言是受支持的语言，会切换到该语言版本。通过译文地址进入则直接打开。
- 在地址末尾加上 `?lang=en` 等即可直接以该语言打开。
- 语言版文件名的格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/what_is_p_value_lab/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/what_is_p_value_lab/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/what_is_p_value_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/what_is_p_value_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/what_is_p_value_lab/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/what_is_p_value_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/what_is_p_value_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 剧情

在实习生茉雅的花盆肥料实验中，得到了 **p = 0.03**。

- **第一幕 · 实习生组** — 实习生西娅、实习生茉雅、助手 Haru 读取结果，三人都读错了。
- **第二幕 · 未公开 X 组** — X1~X3 说“你们把我们当 NPC 无视吗”，冲去纠正，却以更有说服力的方式出错。
- **第三幕 · 平息** — 两组争执时，算盘宝（计算）、果蝇研究员（重现）、博士（整理）出面劝阻，并通过七步实验逐一核实。

| 人物 | 误解 | 纠正的步骤 |
|---|---|---|
| 实习生西娅 | p 是零假设为真的概率 | ① 零假设的世界 |
| 助手哈鲁 | α 5% 是结论出错的概率 | ② 5%警报 · ③ 1,000项研究 |
| 实习生茉雅 | 不显著就说明没有效果 | ④ 漏掉的效果 |
| 未公开 X1 | p 越小，效果越大 | ⑤ 效果大小与样本大小 |
| 未公开 X2 | 1 − p 就是重现概率 | ⑥ 重现按钮 |
| 未公开 X3 | 0.049 合格，测二十次总会有一个中 | ⑤ 门槛 · ⑥ 二十支飞镖 |
| 全部 | AI 的训练·测试验证与统计的总体·样本验证 | ⑦ 特别对谈 |

## 可直接操作的模型

| 步骤 | 模型 | 可见内容 |
|---|---|---|
| ① | 零假设世界模拟器 | 效应为0的世界里做1,000次实验 → \|t\| ≥ 2.28 비율이 p(0.029)로 수렴 |
| ② | p 值分布模型 | 效果为 0 时 p 均匀分散，5% 会错误拉响（α） |
| ③ | 1,000项研究方格 | 基础率 10%、检定力 80% 时，“显著”中有 36% 是假的 |
| ④ | 检定力模型 | 即使效果真实存在，每组 10 个花盆时约有 81% 被漏掉 |
| ⑤ | 效果·样本分离模型 | 每组10,000盆的话，1.25mm的差距也是p = 0.0004 / 对比0.049与0.051 |
| ⑥ | 重现按钮 · 二十支飞镖 | p = 0.03 的重现概率约 58% / 测量 20 次中至少一个显著 64% |
| ⑦ | 试卷复用模型 | 实力 70% 的 20 个模型中第 1 名在试卷上显示为 76%，在新试卷上变为 70% |
| 对决 | 100 个“显著”结果中，真实的有多少？ | 基础率 10% 时为 64%（果蝇），50% 时为 94%（算盘宝）→ **C 有条件** |

最后有**解读练习台**（10 句判断对错）、16 道测验题、知识索引（节点 71·关系 73）以及本体·文献包（ZIP）。

## 读数字的规则

- 画面中的模拟数值都是**固定随机种子的说明用模型**，并非实际测量值。每个画布都标有印章。
- 花盆实验 A·B 的平均差、标准差和花盆数为示例值，t、p、区间由这些值计算（t = 2.277，p = 0.0285 / t = 1.252，p = 0.227）。
- 文献数值（重现项目 97% → 36%，ImageNet 新试卷下降 11~14 个百分点等）附有脚注编号和页脚出处。
- 本仓库的资料仅供教学使用。

## 文件

| 文件 | 内容 |
|---|---|
| `index.html` | 正文（构建产物，单一 HTML，外部请求仅一个字体） |
| `src/parts/` | 正文片段（头部·第 1~3 幕·①~⑦步骤·对决·总结·数据·公共模块·面板） |
| `src/gen_data.py` | 生成知识索引·JSON-LD·参考文献（CSL）·页面元数据 |
| `src/build.py` | 组装 — 运行一次 `python3 src/build.py` 即可重新生成 `index.html` |
| `src/sprites/pack96.js` | 从角色包提取的 51 种表情（96px，204.5 KB） |
| `COVER_pv.md` | 文章封面指令（韩语指令 + 英文提示词 + 修改流程） |
| `IMG_pv.md` | 图像制作说明（封面·结尾·缩略图） |
| `assets/img/` | 封面·结尾·缩略图·分享预览图 |
| `cover_manifest.json` | 封面·场景图，本体，翻译语言现状 |
| `docs/REVIEW_pv.md` | 检查记录与教学方法自评 |

## 图

| 文件 | 尺寸 | 原始网格 → 放大 |
|---|---|---|
| `assets/img/cover_pv.webp` | 1920×1080 | 480×270 → ×4（NEAREST，无损 WebP） |
| `assets/img/sc_pv_outro.webp` | 1200×800 | 300×200 → ×4 |
| `assets/img/cover_pv_thumb.webp` | 810×540 | 封面中央 405×270 → ×2 |
| `assets/img/cover_pv_og.webp` | 960×504 | 封面 480×252 → ×2（分享预览） |

16 位 RPG 像素风，由 Genspark 制作。提示词见 `COVER_pv.md`、`IMG_pv.md`。

## 许可

文档与代码请咨询作者。**角色（博士、助手 Haru、果蝇研究员、算盘宝、实习生西娅、实习生茉雅、未公开 X1~X3）的名称、设定与画作的著作权归作者安相善所有，未经许可不得使用。**

截至 2026-11-24

---

<a id="ja"></a>

# 合っているのか、間違っているのか？ — いつも混乱する p-value を一度で理解する

研究室解説ダッシュボードの**特別編**です。外部ライブラリのない単一の HTML ファイルなので、ダブルクリックでそのまま開き、GitHub Pages ではリポジトリのアドレスからそのまま開けます。

文・Ahn Sangsun ([紹介](https://adminmrobo.github.io/who_am_i/who_am_i.html)) · (株)M-Robo 代表

**今すぐ見る:** https://adminmrobo.github.io/what_is_p_value_lab/index.ja.html

## 言語

このシリーズは韓国語の原本と外国語版 6 つで見られます。

- 選び方: 画面最上部のメニューの 🌐 言語選択ボックスか、右下の 🌐 バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え: 韓国語ページに初めて来たとき、ブラウザの言語が対応言語なら、その言語版へ移ります。翻訳版のアドレスから入った場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐ開きます。
- 言語版ファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | 今すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [今すぐ見る](https://adminmrobo.github.io/what_is_p_value_lab/index.html) |
| English | `index.en.html` | [今すぐ見る](https://adminmrobo.github.io/what_is_p_value_lab/index.en.html) |
| 中文 | `index.zh.html` | [今すぐ見る](https://adminmrobo.github.io/what_is_p_value_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [今すぐ見る](https://adminmrobo.github.io/what_is_p_value_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [今すぐ見る](https://adminmrobo.github.io/what_is_p_value_lab/index.uz.html) |
| Русский | `index.ru.html` | [今すぐ見る](https://adminmrobo.github.io/what_is_p_value_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [今すぐ見る](https://adminmrobo.github.io/what_is_p_value_lab/index.vi.html) |
<!-- /i18n:langtable -->

## あらすじ

インターンのモアが行った肥料と鉢の実験で **p = 0.03** が出ました。

- **第 1 幕 · インターン班** — インターンのシア、インターンのモア、助手のハルが結果を読み、三人とも誤って読みます。
- **第 2 幕 · 未公開 X 班** — X1〜X3 が「俺たちを NPC扱いするのか」と正しに出てきますが、もっともらしく間違えます。
- **第 3 幕 · 鎮静** — 二つの班が争うと、アバボット (計算)、フルーツ蠅の研究員 (再現)、博士 (整理) が止め、七段階の実験で一つずつ確かめます。

| 誰 | 誤解 | 正す段階 |
|---|---|---|
| インターンのシア | p は帰無仮説が正しい確率 | ① 帰無仮説の世界 |
| 助手のハル | α 5% は結論が誤る確率 | ② 5%の警報 · ③ 研究1,000本 |
| インターンのモア | 有意でなければ効果はない | ④ 捉えられなかった効果 |
| 未公開 X1 | pが小さいほど効果が大きい | ⑤ 効果の大きさと標本の大きさ |
| 未公開 X2 | 1 − p は再現確率 | ⑥ 再現ボタン |
| 未公開 X3 | 0.049は合格、二十個測れば一つは引っかかる | ⑤ 境界線 · ⑥ ダーツ二十本 |
| すべて | AI の学習・テストの検証と統計の母集団・標本の検証 | ⑦ 特別対談 |

## 直接触れるモデル

| 段階 | モデル | 見えるもの |
|---|---|---|
| ① | 帰無仮説の世界シミュレーター | 効果0の世界で実験1,000回 → \|t\| ≥ 2.28 비율이 p(0.029)로 수렴 |
| ② | p 値の分布モデル | 効果 0 なら p は一様に散らばり、5% が誤って鳴る (α) |
| ③ | 研究1,000本のグリッド | 基礎率 10%・検出力 80% なら「有意」の 36% が偽 |
| ④ | 検出力モデル | 効果が本当にあっても鉢 10 個ずつなら約 81% を見逃す |
| ⑤ | 効果・標本分離モデル | 鉢植え10,000個なら、1.25mmの差でもp = 0.0004 / 0.049と0.051の比較 |
| ⑥ | 再現ボタン · ダーツ二十本 | p = 0.03 の再現確率 約 58% / 測定 20 個のうち一つ以上有意 64% |
| ⑦ | 試験紙の再利用モデル | 実力 70% のモデル 20 個中の 1 位が 76% に見え、新しい試験紙で 70% に |
| 対決 | 「有意」な結果 100 個のうち本物は？ | 基礎率 10% なら 64% (フルーツ蠅)、50% なら 94% (アバボット) → **C 条件付き** |

最後に**解釈の練習帳** (文 10 個の ○×)、確認クイズ 16 問、知識索引 (点 71・関係 73)、オントロジー・書誌パッケージ (ZIP) があります。

## 数字の読み方のルール

- 画面のシミュレーション数値はすべて**シードを固定した説明用のモデル**で、実際の測定値ではありません。キャンバスごとにスタンプが付いています。
- 鉢実験 A・B の平均の差・標準偏差・鉢の数は例示値で、t・p・区間はその値から計算しました (t = 2.277, p = 0.0285 / t = 1.252, p = 0.227)。
- 文献の数値 (再現プロジェクト 97% → 36%、ImageNet の新しいテストで 11〜14%p 低下 など) には脚注番号と末尾の出典が付いています。
- このリポジトリの資料は教育用です。

## ファイル

| ファイル | 内容 |
|---|---|
| `index.html` | 本文 (ビルド結果、単一 HTML、外部リクエストはフォント一つ) |
| `src/parts/` | 本文の断片 (頭・1〜3 幕・①〜⑦段階・対決・整理・データ・共通モジュール・パネル) |
| `src/gen_data.py` | 知識索引・JSON-LD・参考文献 (CSL)・ページメタの生成 |
| `src/build.py` | 組み立て — `python3 src/build.py` を一度実行すると `index.html` が作り直されます |
| `src/sprites/pack96.js` | キャラクターパックから切り出した表情 51 種 (96px, 204.5 KB) |
| `COVER_pv.md` | 記事の表紙の指示文 (韓国語の指示 + 英語のプロンプト + 反映手順) |
| `IMG_pv.md` | 画像制作の仕様書 (表紙・アウトロ・サムネイル) |
| `assets/img/` | 表紙・アウトロ・サムネイル・共有プレビューの絵 |
| `cover_manifest.json` | 表紙・場面の絵、オントロジー、翻訳言語の状況 |
| `docs/REVIEW_pv.md` | 点検の記録と教授法の自己採点 |

## 図

| ファイル | 大きさ | 元の格子 → 拡大 |
|---|---|---|
| `assets/img/cover_pv.webp` | 1920×1080 | 480×270 → ×4 (NEAREST, 無損失 WebP) |
| `assets/img/sc_pv_outro.webp` | 1200×800 | 300×200 → ×4 |
| `assets/img/cover_pv_thumb.webp` | 810×540 | 表紙の中央 405×270 → ×2 |
| `assets/img/cover_pv_og.webp` | 960×504 | 表紙 480×252 → ×2 (共有プレビュー) |

16 ビット RPG ドット絵、Genspark で制作。プロンプトは `COVER_pv.md`、`IMG_pv.md` にあります。

## ライセンス

文書とコードは著者にお問い合わせください。**キャラクター (博士・助手のハル・フルーツ蠅の研究員・アバボット・インターンのシア・インターンのモア・未公開 X1〜X3) の名前・設定・絵は著作権者の Ahn Sangsun に帰属し、許可なく使用することはできません。**

基準時点 2026-11-24

---

<a id="uz"></a>

# Bu haqiqatmi yoki yo‘qmi? — har safar chalkashadigan p-value ni bir marta tushunish

Tadqiqot laboratoriyasi tushuntirish dashbordining **maxsus sonidir**. Tashqi kutubxonasiz yagona HTML fayl, shuning uchun ikki marta bosish bilan ochiladi, GitHub Pages da esa repozitoriy manzili orqali ochiladi.

Matn · Ahn Sangsun ([tanishtiruv](https://adminmrobo.github.io/who_am_i/who_am_i.html)) · (MChJ) M-Robo rahbari

**To‘g‘ridan-to‘g‘ri ochish:** https://adminmrobo.github.io/what_is_p_value_lab/index.uz.html

## Til

Bu seriya koreys asl nusxasi va 6 ta chet el tilidagi nashri bilan o‘qiladi.

- Tanlash: yuqori menyudagi 🌐 til tanlash kutisi yoki pastki o‘ng burchakdagi 🌐 banner orqali. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik o‘tish: koreyscha sahifaga birinchi marta kirilganda, brauzer tili qo‘llab-quvvatlansa, o‘sha tildagi nashrga o‘tiladi. Tarjima manzili bilan kirilsa, o‘sha holatda ochiladi.
- Manzil oxiriga `?lang=en` kabi qo‘shsangiz, o‘sha tilda to‘g‘ridan-to‘g‘ri ochiladi.
- Tildagi fayl nomi `nom.tilkodi.html` ko‘rinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | To‘g‘ridan-to‘g‘ri ochish |
|---|---|---|
| 한국어 | `index.html` | [To‘g‘ridan-to‘g‘ri ochish](https://adminmrobo.github.io/what_is_p_value_lab/index.html) |
| English | `index.en.html` | [To‘g‘ridan-to‘g‘ri ochish](https://adminmrobo.github.io/what_is_p_value_lab/index.en.html) |
| 中文 | `index.zh.html` | [To‘g‘ridan-to‘g‘ri ochish](https://adminmrobo.github.io/what_is_p_value_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [To‘g‘ridan-to‘g‘ri ochish](https://adminmrobo.github.io/what_is_p_value_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [To‘g‘ridan-to‘g‘ri ochish](https://adminmrobo.github.io/what_is_p_value_lab/index.uz.html) |
| Русский | `index.ru.html` | [To‘g‘ridan-to‘g‘ri ochish](https://adminmrobo.github.io/what_is_p_value_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [To‘g‘ridan-to‘g‘ri ochish](https://adminmrobo.github.io/what_is_p_value_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Syujet

Stajyor Moaning o‘g‘it tajribasida **p = 0.03** chiqdi.

- **1-pardа · Stajyorlar jamoasi** — stajyor Sia, stajyor Moa va yordamchi Haru natijani o‘qiydi va uchalasi ham noto‘g‘ri o‘qiydi.
- **2-pardа · Oshkor etilmagan X jamoasi** — X1–X3 “bizni NPC deb mensimaysizmi?” deb tuzatishga chiqadi, lekin yanada ishonarli xato qiladi.
- **3-pardа · Tinchlanish** — ikki tomon tortishganda, hisobchi bot (hisob), meva pashshasi tadqiqotchisi (takror) va doktor (xulosa) ajratadi va yetti bosqichli tajriba bilan birma-bir tekshiriladi.

| Kim | Xato | Tuzatish bosqichi |
|---|---|---|
| Stajyor Sia | p — nol gipoteza to‘g‘ri bo‘lish ehtimoli | ① nol gipotezaning dunyosi |
| Yordamchi Haru | α 5% — xulosa xato bo‘lish ehtimoli | ② 5% signal · ③ 1,000 ta tadqiqot |
| Stajyor Moa | Ahamiyatsiz bo‘lsa, effekt yo‘q | ④ o‘tkazib yuborilgan effekt |
| Maxfiy X1 | p qancha kichik boʻlsa, effekt shuncha katta | ⑤ effekt kattaligi va namuna hajmi |
| Maxfiy X2 | 1 − p — takror topilish ehtimoli | ⑥ takrorlash tugmasi |
| Maxfiy X3 | 0.049 o‘tdi, yigirmata o‘lchovda bittasi ilinadi | ⑤ chegara · ⑥ yigirma o‘q |
| Ikkalasi uchun umumiy | AI da o‘qitish–test tekshiruvi va statistikada populyatsiya–namuna tekshiruvi | ⑦ maxsus suhbat |

## Qo‘lda sinaladigan modellar

| Bosqich | Model | Ko‘rinadigan narsa |
|---|---|---|
| ① | Nol gipoteza dunyosi simulyatori | Ta’siri 0 bo‘lgan dunyoda 1,000 tajriba → \|t\| ≥ 2.28 비율이 p(0.029)로 수렴 |
| ② | p-qiymat taqsimoti modeli | effekt 0 bo‘lsa p teng taqsimlanadi va 5% noto‘g‘ri chalinadi (α) |
| ③ | 1,000 tadqiqot to‘ri | asos stavka 10%, quvvat 80% bo‘lsa, “ahamiyatli”larning 36% i soxta |
| ④ | quvvat modeli | effekt haqiqatan bor bo‘lsa ham, gullar 10 tadan bo‘lsa, taxminan 81% o‘tkazib yuboriladi |
| ⑤ | effekt va namuna ajratilgan model | 10,000 ta gulli idishda 1.25 mm farq ham p = 0.0004 / 0.049 va 0.051 solishtirish |
| ⑥ | takrorlash tugmasi · yigirma o‘q | p = 0.03 ning takror topilishi taxminan 58% / 20 o‘lchovda kamida bittasi ahamiyatli 64% |
| ⑦ | test varag‘ini qayta ishlatish modeli | mahorati 70% bo‘lgan 20 modeldan 1-o‘rin 76% ko‘rindi, yangi varaqda esa 70% chiqdi |
| Bellashuv | “Ahamiyatli” natijalarning 100 tasidan haqiqiysi qaysi? | asos stavka 10% bo‘lsa 64% (fizika), 50% bo‘lsa 94% (hisobchi) → **C shartli** |

Oxirida **talqin mashqlari** (10 ta gap, to‘g‘ri/noto‘g‘ri), 16 savollik test, bilimlar indeksi (nuqta 71, bog‘liqlik 73) va ontologiya va bibliografiya to‘plami (ZIP) bor.

## Raqamlarni o‘qish qoidasi

- Ekrandagi simulyatsiya raqamlarining hammasi **tohmi o‘zgarmas, tushuntirish uchun model**, haqiqiy o‘lchov qiymatlari emas. Har bir rasmda belgi bor.
- Gul tajribasi A va B ning o‘rtacha farqi, standart og‘ish va gullar soni misol qiymatlari, t, p va intervallar shu qiymatlardan hisoblangan (t = 2.277, p = 0.0285 / t = 1.252, p = 0.227).
- Adabiy raqamlar (takrorlash loyihasi 97% → 36%, ImageNet yangi test varag‘ida 11–14 foizpunkt pasayish va h.k.) izoh raqami va pastki manba bilan keltirilgan.
- Bu repozitoriydagi materiallar o‘quv maqsadida.

## Fayllar

| Fayllar | Mazmun |
|---|---|
| `index.html` | Asosiy matn (build natijasi, yagona HTML, tashqi so‘rov — bitta shrift) |
| `src/parts/` | Asosiy matn bo‘laklari (sarlavha, 1–3 pardalar, ①–⑦ bosqichlar, bellashuv, xulosa, ma’lumot, umumiy modul, panellar) |
| `src/gen_data.py` | Bilimlar indeksi · JSON-LD · adabiyotlar ro‘yxati (CSL) · sahifa meta yaratish |
| `src/build.py` | Yig‘ish — `python3 src/build.py` bir marta ishlatilsa, `index.html` qayta yaratiladi |
| `src/sprites/pack96.js` | Personaj paketidan olingan 51 ta ifoda (96px, 204.5 KB) |
| `COVER_pv.md` | Maqola muqovasi uchun ko‘rsatma (koreyscha ko‘rsatma + ingliz tilidagi prompt + qo‘llash tartibi) |
| `IMG_pv.md` | Tasvir ishlab chiqarish spetsifikatsiyasi (muqova, xotima, eskiz) |
| `assets/img/` | Muqova, xotima, eskiz va ulashish oldindan ko‘rinish rasmlari |
| `cover_manifest.json` | Muqova va sahna rasmlari, ontologiya, tarjima tillari holati |
| `docs/REVIEW_pv.md` | Tekshiruv yozuvlari va pedagogik o‘z-o‘zini baholash |

## Rasm

| Fayllar | Kattalik | Asl panjara → kattalashtirish |
|---|---|---|
| `assets/img/cover_pv.webp` | 1920×1080 | 480×270 → ×4 (NEAREST, yo‘qotishsiz WebP) |
| `assets/img/sc_pv_outro.webp` | 1200×800 | 300×200 → ×4 |
| `assets/img/cover_pv_thumb.webp` | 810×540 | Muqova markazi 405×270 → ×2 |
| `assets/img/cover_pv_og.webp` | 960×504 | Muqova 480×252 → ×2 (ulashish oldindan ko‘rinishi) |

16-bit RPG piksel san’ati, Genspark yordamida yaratilgan. Promptlar `COVER_pv.md` va `IMG_pv.md` da.

## Litsenziya

Hujjat va kod uchun muallifga murojaat qiling. **Personajlarning (doktor, yordamchi Haru, meva pashshasi tadqiqotchisi, hisobchi bot, stajyor Sia, stajyor Moa, oshkor etilmagan X1–X3) ismi, sozlamasi va rasmlari muallif Ahn Sangsun huquqiga ega va ruxsatsiz foydalanib bo‘lmaydi.**

Asos sana 2026-11-24

---

<a id="ru"></a>

# Верно или неверно? — p-value, которое всегда путает, разобранное за один раз

Специальный выпуск лабораторного обзора. Это один HTML-файл без внешних библиотек: открывается двойным щелчком и работает на GitHub Pages по адресу репозитория.

Автор: Ан Сансун ([о себе](https://adminmrobo.github.io/who_am_i/who_am_i.html)) · генеральный директор M-Robo

**Открыть сразу:** https://adminmrobo.github.io/what_is_p_value_lab/index.ru.html

## Язык

Этот цикл доступен на корейском оригинале и на шести переводах.

- Выбор: в верхнем меню выберите поле 🌐 или баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автопереход: при первом открытии корейской страницы, если язык браузера поддерживается, открывается перевод на этот язык. Если вы зашли по адресу перевода, он откроется как есть.
- Добавьте в конец адреса `?lang=en` (или другой код), чтобы открыть сразу на нужном языке.
- Файлы переводов называются `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/what_is_p_value_lab/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/what_is_p_value_lab/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/what_is_p_value_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/what_is_p_value_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/what_is_p_value_lab/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/what_is_p_value_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/what_is_p_value_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Сюжет

В эксперименте стажёра Моа с удобрением для горшков получилось **p = 0,03**.

- **Акт 1 · команда стажёров** — стажёрка Сия, стажёрка Моа и ассистент Хару читают результат и все трое читают его неправильно.
- **Акт 2 · команда X (Секрет)** — X1–X3 считают, что над ними насмехаются, и выходят поправить, но ошибаются ещё убедительнее.
- **Акт 3 · успокоение** — когда две команды спорят, АбаБот (расчёты), Исследователь-дрозофила (воспроизведение) и Доктор (итог) их останавливают, и семь шагов экспериментов проверяют всё по очереди.

| Кто | Заблуждение | Шаг исправления |
|---|---|---|
| Стажёрка Сия | p — вероятность, что нулевая гипотеза верна | ① Мир нулевой гипотезы |
| Ассистент Хару | α 5% — вероятность ошибиться в выводе | ② Тревога при 5% · ③ 1000 исследований |
| Стажёрка Моа | Не значимо — значит, эффекта нет | ④ Пропущенный эффект |
| Секрет X1 | Чем меньше p, тем больше эффект | ⑤ Величина эффекта и размер выборки |
| Секрет X2 | 1 − p — вероятность повторения | ⑥ Кнопка повтора |
| Секрет X3 | 0.049 — зачёт, двадцать признаков — один обязательно «сработает» | ⑤ Порог · ⑥ Двадцать дротиков |
| Общее | Проверка ИИ на обучении и тесте и проверка статистики на генеральной совокупности и выборке | ⑦ Особая беседа |

## Модели, которыми можно управлять

| Шаг | Модель | Что видно |
|---|---|---|
| ① | Симулятор мира нулевой гипотезы | 1000 экспериментов в мире с нулевым эффектом → \|t\| ≥ 2.28 비율이 p(0.029)로 수렴 |
| ② | Модель распределения p-значений | При эффекте 0 p равномерно разбросано, и 5% срабатывают ложно (α) |
| ③ | Решётка из 1000 исследований | При базовой доле 10% и мощности 80% 36% «значимых» — ложные |
| ④ | Модель мощности | Даже при настоящем эффекте с 10 горшками на группу пропускается около 81% |
| ⑤ | Модель с разделением эффекта и выборки | При 10 000 горшков даже разница в 1,25 мм даёт p = 0.0004 / Сравнение 0.049 и 0.051 |
| ⑥ | Кнопка повтора · двадцать дротиков | p = 0,03 — вероятность повтора около 58% / хотя бы один значимый из 20 замеров 64% |
| ⑦ | Модель повторного использования теста | Лучший из 20 моделей с истинными способностями 70% показал 76%, а на новой контрольной — 70% |
| Поединок | Из 100 «значимых» результатов сколько настоящих? | При базовой доле 10% — 64% (дрозофила), при 50% — 94% (АбаБот) → **C условно** |

В конце — **рабочая тетрадь по интерпретации** (10 утверждений верно/неверно), 16 вопросов для проверки, указатель знаний (точки 71, связи 73) и пакет онтологии и библиографии (ZIP).

## Правила чтения цифр

- Цифры симуляций на экране — **пояснительная модель с фиксированным seed**, а не реальные измерения. На каждом холсте есть отметка.
- Средняя разница, стандартное отклонение и число горшков в экспериментах A и B с горшками — примерные значения, а t, p и интервалы рассчитаны по ним (t = 2.277, p = 0.0285 / t = 1.252, p = 0.227).
- Литературные цифры (проект воспроизводимости 97% → 36%, падение на новой контрольной ImageNet на 11–14 п.п. и др.) сопровождаются номерами сносок и источниками внизу страницы.
- Материалы этого репозитория предназначены для обучения.

## Файлы

| Файлы | Содержание |
|---|---|
| `index.html` | Текст (результат сборки, один HTML, внешний запрос только для шрифта) |
| `src/parts/` | Фрагменты текста (шапка · акты 1–3 · шаги ①–⑦ · поединок · итог · данные · общие модули · панели) |
| `src/gen_data.py` | Генерация указателя знаний · JSON-LD · списка литературы (CSL) · метаданных страницы |
| `src/build.py` | Сборка — одна команда `python3 src/build.py` пересоздаёт `index.html` |
| `src/sprites/pack96.js` | 51 выражение персонажей, вырезанное из пакета (96px, 204,5 КБ) |
| `COVER_pv.md` | Инструкция для обложки статьи (русская инструкция + английский промпт + порядок внесения изменений) |
| `IMG_pv.md` | Спецификация для изображений (обложка, финал, миниатюра) |
| `assets/img/` | Картинки обложки, финала, миниатюры и превью для шаринга |
| `cover_manifest.json` | Обложка, сценовые картинки, онтология, статус языков перевода |
| `docs/REVIEW_pv.md` | Журнал проверок и самооценка методики преподавания |

## Рисунок

| Файлы | Размер | Исходная сетка → увеличение |
|---|---|---|
| `assets/img/cover_pv.webp` | 1920×1080 | 480×270 → ×4 (NEAREST, WebP без потерь) |
| `assets/img/sc_pv_outro.webp` | 1200×800 | 300×200 → ×4 |
| `assets/img/cover_pv_thumb.webp` | 810×540 | Центр обложки 405×270 → ×2 |
| `assets/img/cover_pv_og.webp` | 960×504 | Обложка 480×252 → ×2 (превью для шаринга) |

Пиксель-арт в стиле 16-битной RPG, создан в Genspark. Промпты — в `COVER_pv.md` и `IMG_pv.md`.

## Лицензия

По документам и коду обращайтесь к автору. **Имена, описания и изображения персонажей (Доктор, ассистент Хару, Исследователь-дрозофила, АбаБот, стажёрка Сия, стажёрка Моа, Секрет X1–X3) принадлежат правообладателю Ан Сансуну и не могут использоваться без разрешения.**

Дата среза 2026-11-24

---

<a id="vi"></a>

# Đúng hay sai? — Giải thích p-value một lần cho rõ, dù bạn đã nhầm nó nhiều lần

Đây là **bản đặc biệt** của dashboard giải thích Phòng thí nghiệm. Là một tệp HTML đơn không cần thư viện ngoài, nên mở bằng cách nhấp đúp và trên GitHub Pages có thể mở bằng đường dẫn kho lưu trữ.

Bài viết · Ahn Sangsun ([Giới thiệu](https://adminmrobo.github.io/who_am_i/who_am_i.html)) · Giám đốc điều hành M-Robo

**Xem ngay:** https://adminmrobo.github.io/what_is_p_value_lab/index.vi.html

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và 6 bản dịch.

- Cách chọn: chọn ở hộp 🌐 Ngôn ngữ trên menu cùng đầu trang hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn được trình duyệt ghi nhớ.
- Tự động chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt được hỗ trợ thì chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay bằng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mã-ngôn-ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/what_is_p_value_lab/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/what_is_p_value_lab/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/what_is_p_value_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/what_is_p_value_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/what_is_p_value_lab/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/what_is_p_value_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/what_is_p_value_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Tóm tắt nội dung

Trong thí nghiệm phân bón chậu của thực tập sinh Moa, đã có **p = 0,03**.

- **Hồi 1 · Nhóm thực tập** — Thực tập sinh Sia, thực tập sinh Moa và trợ lý Haru đọc kết quả và cả ba đều đọc sai.
- **Hồi 2 · Nhóm X bí mật** — X1~X3 kéo đến đính chính vì "coi chúng tôi là NPC à?", nhưng lại sai một cách thuyết phục hơn.
- **Hồi 3 · Hạ nhiệt** — Khi hai bên cãi nhau, AbaBot (tính toán), Nhà nghiên cứu Ruồi giấm (tái lập) và Tiến sĩ (tổng kết) can ngăn, rồi bảy bước thí nghiệm kiểm chứng từng điểm.

| Ai | Hiểu lầm | Bước đính chính |
|---|---|---|
| Thực tập sinh Sia | p là xác suất giả thuyết vô hiệu đúng | ① Thế giới của giả thuyết vô hiệu |
| Trợ lý Haru | α 5% là xác suất kết luận sai | ② Báo động 5% · ③ 1.000 nghiên cứu |
| Thực tập sinh Moa | Không có ý nghĩa thì không có hiệu ứng | ④ Hiệu ứng bị bỏsót |
| X1 chưa công bố | p càng nhỏ thì hiệu ứng càng lớn | ⑤ Kích thước hiệu ứng và cỡ mẫu |
| X2 chưa công bố | 1 − p là xác suất tái lập | ⑥ Nút tái lập |
| X3 chưa công bố | 0.049 là đậu, đo hai mươi cái thì sẽ vướng một cái | ⑤ Ngưỡng · ⑥ Hai mươi lần ném phi tiêu |
| Tất cả | Kiểm chứng huấn luyện–kiểm tra của AI và kiểm định tổng thể–mẫu của thống kê | ⑦ Đối thoại đặc biệt |

## Mô hình để tự thao tác

| Bước | Mô hình | Thứ hiển thị |
|---|---|---|
| ① | Bộ mô phỏng thế giới giả thuyết vô hiệu | Thí nghiệm 1.000 lần trong thế giới hiệu ứng 0 → \|t\| ≥ 2.28 비율이 p(0.029)로 수렴 |
| ② | Mô hình phân bố p-value | Khi hiệu ứng là 0, p phân tán đều và 5% báo động sai (α) |
| ③ | Lưới 1.000 nghiên cứu | Tỉ lệ nền 10%, power 80% thì 36% kết quả "có ý nghĩa" là giả |
| ④ | Mô hình power | Dù hiệu ứng thật tồn tại, với 10 chậu mỗi nhóm thì bỏ sót khoảng 81% |
| ⑤ | Mô hình tách hiệu ứng và cỡ mẫu | Với 10.000 chậu, chênh lệch 1.25 mm cũng cho p = 0.0004 / so sánh 0.049 và 0.051 |
| ⑥ | Nút tái lập · hai mươi lần ném phi tiêu | Xác suất tái lập của p = 0,03 khoảng 58% / có ít nhất một kết quả có ý nghĩa trong 20 phép đo là 64% |
| ⑦ | Mô hình tái dùng đề thi | Hạng nhất trong 20 mô hình có năng lực 70% hiện 76%, rồi trên đề mới còn 70% |
| Đối đầu | Trong 100 kết quả "có ý nghĩa", bao nhiêu là thật? | Tỉ lệ nền 10% thì 64% (Ruồi giấm), 50% thì 94% (AbaBot) → **C có điều kiện** |

Cuối cùng có **Sổ tay diễn giải** (10 câu Đúng/Sai), 16 câu quiz kiểm tra, chỉ mục tri thức (71 điểm, 73 quan hệ) và gói bản thể học–thư mục (ZIP).

## Quy tắc đọc số liệu

- Mọi số liệu mô phỏng trên màn hình đều là **mô hình minh họa với hạt giống cố định**, không phải số đo thực. Mỗi khung hình có dấu xác nhận.
- Chênh lệch trung bình, độ lệch chuẩn và số chậu của thí nghiệm chậu cây A·B là giá trị ví dụ, còn t·p·khoảng được tính từ các giá trị đó (t = 2.277, p = 0.0285 / t = 1.252, p = 0.227).
- Số liệu văn liệu (tái lập 97% → 36%, ImageNet giảm 11~14%p trên đề mới, v.v.) có số chú thích và nguồn ở chân trang.
- Tài liệu trong kho này chỉ dành cho mục đích giáo dục.

## Tệp

| Tệp | Nội dung |
|---|---|
| `index.html` | Nội dung (kết quả build, một HTML đơn, chỉ một yêu cầu ngoài là phông chữ) |
| `src/parts/` | Các đoạn nội dung (đầu trang, Hồi 1–3, bước ①~⑦, đối đầu, tổng kết, dữ liệu, mô-đun dùng chung, bảng điều khiển) |
| `src/gen_data.py` | Tạo chỉ mục tri thức·JSON-LD·tài liệu tham khảo (CSL)·siêu dữ liệu trang |
| `src/build.py` | Lắp ráp — chỉ cần `python3 src/build.py` một lần là `index.html` được tạo lại |
| `src/sprites/pack96.js` | 51 biểu cảm lấy từ bộ nhân vật (96px, 204,5 KB) |
| `COVER_pv.md` | Chỉ dẫn ảnh bìa bài viết (chỉ dẫn tiếng Hàn + prompt tiếng Anh + quy trình phản hồi) |
| `IMG_pv.md` | Bản đặc tả sản xuất hình ảnh (bìa, phần kết, thumbnail) |
| `assets/img/` | Hình bìa, kết, thumbnail, ảnh xem trước chia sẻ |
| `cover_manifest.json` | Hình bìa và hình cảnh, bản thể học, tình trạng ngôn ngữ dịch |
| `docs/REVIEW_pv.md` | Ghi chép kiểm tra và tự chấm phương pháp giảng dạy |

## Hình

| Tệp | Kích thước | Lưới gốc → phóng to |
|---|---|---|
| `assets/img/cover_pv.webp` | 1920×1080 | 480×270 → ×4 (NEAREST, WebP không mất dữ liệu) |
| `assets/img/sc_pv_outro.webp` | 1200×800 | 300×200 → ×4 |
| `assets/img/cover_pv_thumb.webp` | 810×540 | Giữa ảnh bìa 405×270 → ×2 |
| `assets/img/cover_pv_og.webp` | 960×504 | Ảnh bìa 480×252 → ×2 (xem trước chia sẻ) |

Pixel art RPG 16-bit, sản xuất bằng Genspark. Prompt nằm trong `COVER_pv.md`, `IMG_pv.md`.

## Giấy phép

Vui lòng liên hệ tác giả về tài liệu và mã nguồn. **Tên, thiết lập và hình vẽ của nhân vật (Tiến sĩ, trợ lý Haru, Nhà nghiên cứu Ruồi giấm, AbaBot, thực tập sinh Sia, thực tập sinh Moa, X1~X3 bí mật) thuộc về tác giả Ahn Sangsun và không được sử dụng khi chưa được phép.**

Thời điểm tham chiếu 2026-11-24

---

<a id="en"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# Is it right or wrong? — Understanding the p-value you always get confused about, in one go

This is a **special edition** of the lab explainer dashboard. It is a single HTML file with no external libraries, so it opens with a double-click and loads from the repository URL on GitHub Pages.

Written by Ahn Sangsun ([About](https://adminmrobo.github.io/who_am_i/who_am_i.html)) · CEO, M-Robo Inc.

**Open now:** https://adminmrobo.github.io/what_is_p_value_lab/index.en.html

## Language

This series is available in the original Korean and six translations.

- To choose: use the 🌐 language selector in the top menu or the 🌐 banner in the lower right. Your choice is remembered in the browser.
- Auto-switch: on first visit to the Korean page, if the browser language is supported, it moves you to that language version. Opening a translated address keeps that version.
- Append `?lang=en` (and so on) to the address to open it directly in that language.
- Translated files are named `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | Open now |
|---|---|---|
| 한국어 | `index.html` | [Open now](https://adminmrobo.github.io/what_is_p_value_lab/index.html) |
| English | `index.en.html` | [Open now](https://adminmrobo.github.io/what_is_p_value_lab/index.en.html) |
| 中文 | `index.zh.html` | [Open now](https://adminmrobo.github.io/what_is_p_value_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Open now](https://adminmrobo.github.io/what_is_p_value_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open now](https://adminmrobo.github.io/what_is_p_value_lab/index.uz.html) |
| Русский | `index.ru.html` | [Open now](https://adminmrobo.github.io/what_is_p_value_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open now](https://adminmrobo.github.io/what_is_p_value_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Storyline

In intern Moa's fertilizer-on-pots experiment, **p = 0.03** came out.

- **Act 1 · Intern team** — Intern Sia, Intern Moa, and assistant Haru read the result and all three misread it.
- **Act 2 · Secret team X** — X1 to X3 rush in, insisting "you're treating us as NPCs!" to set things straight, but they are wrong in a more convincing way.
- **Act 3 · Calming down** — As the two sides argue, AbaBot (calculation), the Fruit Fly Researcher (replication), and the Doctor (summary) step in and check each point one by one through seven stages of experiments.

| Who | Misconception | Correcting stage |
|---|---|---|
| Intern Sia | p is the probability the null hypothesis is true | ① The null-hypothesis world |
| Assistant Haru | α of 5% is the probability the conclusion is wrong | ② 5% alarm · ③ 1,000 studies |
| Intern Moa | If not significant, there is no effect | ④ The effect that was missed |
| Secret X1 | The smaller p, the bigger the effect | ⑤ Effect size and sample size |
| Secret X2 | 1 − p is the replication probability | ⑥ The replicate button |
| Secret X3 | 0.049 passes, and measuring twenty times, one always gets caught | ⑤ The threshold · ⑥ Twenty darts |
| Both | AI training/test validation and statistical population/sample validation | ⑦ Special roundtable |

## Models you can touch

| Step | Model | What you see |
|---|---|---|
| ① | Null-world simulator | 1,000 experiments in a world with effect 0 → \|t\| ≥ 2.28 비율이 p(0.029)로 수렴 |
| ② | p-value distribution model | With zero effect, p spreads evenly and 5% rings falsely (α) |
| ③ | Grid of 1,000 studies | With base rate 10% and power 80%, 36% of 'significant' results are false |
| ④ | Power model | Even with a real effect, at 10 pots per group about 81% are missed |
| ⑤ | Effect and sample separation model | With 10,000 pots, even a 1.25 mm difference gives p = 0.0004 / comparing 0.049 and 0.051 |
| ⑥ | Replicate button · twenty darts | Replication probability of p = 0.03 is about 58% / at least one significant in 20 measurements 64% |
| ⑦ | Test set reuse model | Of 20 models with 70% skill, the top one appeared at 76%, then fell to 70% on a new test set |
| Showdown | Of 100 "significant" results, how many are real? | With base rate 10%, 64% (Fruit Fly); at 50%, 94% (AbaBot) → **C conditional** |

At the end there is an **interpretation workbench** (10 statements, true/false), a 16-question quiz, a knowledge index (71 nodes, 73 relations), and an ontology & bibliography package (ZIP).

## Rules for reading the numbers

- All simulation figures on screen are **illustrative models with fixed seeds**, not real measurements. Each canvas carries a stamp to that effect.
- The average difference, standard deviation, and pot counts for fertilizer experiments A and B are example values; t, p, and intervals were calculated from them (t = 2.277, p = 0.0285 / t = 1.252, p = 0.227).
- Literature figures (for example, reproducibility project 97% → 36%, ImageNet drop of 11–14 points on a new test set) carry footnote numbers and sources in the footer.
- The materials in this repository are for educational use.

## Files

| Files | Content |
|---|---|
| `index.html` | Body (build output, single HTML, one external request for a font) |
| `src/parts/` | Body fragments (header, Acts 1–3, stages ①–⑦, showdown, summary, data, shared module, panels) |
| `src/gen_data.py` | Generation of knowledge index, JSON-LD, bibliography (CSL), and page metadata |
| `src/build.py` | Assembly — a single `python3 src/build.py` rebuilds `index.html` |
| `src/sprites/pack96.js` | 51 expressions extracted from the character pack (96px, 204.5 KB) |
| `COVER_pv.md` | Cover instruction for the post (Korean instructions + English prompt + update procedure) |
| `IMG_pv.md` | Image production spec (cover, outro, thumbnail) |
| `assets/img/` | Cover, outro, thumbnail, and share preview images |
| `cover_manifest.json` | Cover and scene art, ontology, translation language status |
| `docs/REVIEW_pv.md` | Review log and self-scoring of teaching method |

## Figure

| Files | Size | Original grid → enlarged |
|---|---|---|
| `assets/img/cover_pv.webp` | 1920×1080 | 480×270 → ×4 (NEAREST, lossless WebP) |
| `assets/img/sc_pv_outro.webp` | 1200×800 | 300×200 → ×4 |
| `assets/img/cover_pv_thumb.webp` | 810×540 | Center of cover 405×270 → ×2 |
| `assets/img/cover_pv_og.webp` | 960×504 | Cover 480×252 → ×2 (share preview) |

16-bit RPG pixel art, produced with Genspark. Prompts are in `COVER_pv.md` and `IMG_pv.md`.

## License

For documents and code, please contact the author. **The names, settings, and artwork of the characters (the Doctor, assistant Haru, Fruit Fly Researcher, AbaBot, Intern Sia, Intern Moa, Secret X1–X3) belong to the copyright holder, Ahn Sangsun, and may not be used without permission.**

As of 2026-11-24

---

<a id="en"></a>

# Is it right or wrong? — Understanding the p-value you always get confused about, in one go

This is a **special edition** of the lab explainer dashboard. It is a single HTML file with no external libraries, so it opens with a double-click and loads from the repository URL on GitHub Pages.

Written by Ahn Sangsun ([About](https://adminmrobo.github.io/who_am_i/who_am_i.html)) · CEO, M-Robo Inc.

**Open now:** https://adminmrobo.github.io/what_is_p_value_lab/index.en.html

## Language

This series is available in the original Korean and six translations.

- To choose: use the 🌐 language selector in the top menu or the 🌐 banner in the lower right. Your choice is remembered in the browser.
- Auto-switch: on first visit to the Korean page, if the browser language is supported, it moves you to that language version. Opening a translated address keeps that version.
- Append `?lang=en` (and so on) to the address to open it directly in that language.
- Translated files are named `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | Open now |
|---|---|---|
| 한국어 | `index.html` | [Open now](https://adminmrobo.github.io/what_is_p_value_lab/index.html) |
| English | `index.en.html` | [Open now](https://adminmrobo.github.io/what_is_p_value_lab/index.en.html) |
| 中文 | `index.zh.html` | [Open now](https://adminmrobo.github.io/what_is_p_value_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Open now](https://adminmrobo.github.io/what_is_p_value_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open now](https://adminmrobo.github.io/what_is_p_value_lab/index.uz.html) |
| Русский | `index.ru.html` | [Open now](https://adminmrobo.github.io/what_is_p_value_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open now](https://adminmrobo.github.io/what_is_p_value_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Storyline

In intern Moa's fertilizer-on-pots experiment, **p = 0.03** came out.

- **Act 1 · Intern team** — Intern Sia, Intern Moa, and assistant Haru read the result and all three misread it.
- **Act 2 · Secret team X** — X1 to X3 rush in, insisting "you're treating us as NPCs!" to set things straight, but they are wrong in a more convincing way.
- **Act 3 · Calming down** — As the two sides argue, AbaBot (calculation), the Fruit Fly Researcher (replication), and the Doctor (summary) step in and check each point one by one through seven stages of experiments.

| Who | Misconception | Correcting stage |
|---|---|---|
| Intern Sia | p is the probability the null hypothesis is true | ① The null-hypothesis world |
| Assistant Haru | α of 5% is the probability the conclusion is wrong | ② 5% alarm · ③ 1,000 studies |
| Intern Moa | If not significant, there is no effect | ④ The effect that was missed |
| Secret X1 | The smaller p, the bigger the effect | ⑤ Effect size and sample size |
| Secret X2 | 1 − p is the replication probability | ⑥ The replicate button |
| Secret X3 | 0.049 passes, and measuring twenty times, one always gets caught | ⑤ The threshold · ⑥ Twenty darts |
| Both | AI training/test validation and statistical population/sample validation | ⑦ Special roundtable |

## Models you can touch

| Step | Model | What you see |
|---|---|---|
| ① | Null-world simulator | 1,000 experiments in a world with effect 0 → \|t\| ≥ 2.28 비율이 p(0.029)로 수렴 |
| ② | p-value distribution model | With zero effect, p spreads evenly and 5% rings falsely (α) |
| ③ | Grid of 1,000 studies | With base rate 10% and power 80%, 36% of 'significant' results are false |
| ④ | Power model | Even with a real effect, at 10 pots per group about 81% are missed |
| ⑤ | Effect and sample separation model | With 10,000 pots, even a 1.25 mm difference gives p = 0.0004 / comparing 0.049 and 0.051 |
| ⑥ | Replicate button · twenty darts | Replication probability of p = 0.03 is about 58% / at least one significant in 20 measurements 64% |
| ⑦ | Test set reuse model | Of 20 models with 70% skill, the top one appeared at 76%, then fell to 70% on a new test set |
| Showdown | Of 100 "significant" results, how many are real? | With base rate 10%, 64% (Fruit Fly); at 50%, 94% (AbaBot) → **C conditional** |

At the end there is an **interpretation workbench** (10 statements, true/false), a 16-question quiz, a knowledge index (71 nodes, 73 relations), and an ontology & bibliography package (ZIP).

## Rules for reading the numbers

- All simulation figures on screen are **illustrative models with fixed seeds**, not real measurements. Each canvas carries a stamp to that effect.
- The average difference, standard deviation, and pot counts for fertilizer experiments A and B are example values; t, p, and intervals were calculated from them (t = 2.277, p = 0.0285 / t = 1.252, p = 0.227).
- Literature figures (for example, reproducibility project 97% → 36%, ImageNet drop of 11–14 points on a new test set) carry footnote numbers and sources in the footer.
- The materials in this repository are for educational use.

## Files

| Files | Content |
|---|---|
| `index.html` | Body (build output, single HTML, one external request for a font) |
| `src/parts/` | Body fragments (header, Acts 1–3, stages ①–⑦, showdown, summary, data, shared module, panels) |
| `src/gen_data.py` | Generation of knowledge index, JSON-LD, bibliography (CSL), and page metadata |
| `src/build.py` | Assembly — a single `python3 src/build.py` rebuilds `index.html` |
| `src/sprites/pack96.js` | 51 expressions extracted from the character pack (96px, 204.5 KB) |
| `COVER_pv.md` | Cover instruction for the post (Korean instructions + English prompt + update procedure) |
| `IMG_pv.md` | Image production spec (cover, outro, thumbnail) |
| `assets/img/` | Cover, outro, thumbnail, and share preview images |
| `cover_manifest.json` | Cover and scene art, ontology, translation language status |
| `docs/REVIEW_pv.md` | Review log and self-scoring of teaching method |

## Figure

| Files | Size | Original grid → enlarged |
|---|---|---|
| `assets/img/cover_pv.webp` | 1920×1080 | 480×270 → ×4 (NEAREST, lossless WebP) |
| `assets/img/sc_pv_outro.webp` | 1200×800 | 300×200 → ×4 |
| `assets/img/cover_pv_thumb.webp` | 810×540 | Center of cover 405×270 → ×2 |
| `assets/img/cover_pv_og.webp` | 960×504 | Cover 480×252 → ×2 (share preview) |

16-bit RPG pixel art, produced with Genspark. Prompts are in `COVER_pv.md` and `IMG_pv.md`.

## License

For documents and code, please contact the author. **The names, settings, and artwork of the characters (the Doctor, assistant Haru, Fruit Fly Researcher, AbaBot, Intern Sia, Intern Moa, Secret X1–X3) belong to the copyright holder, Ahn Sangsun, and may not be used without permission.**

As of 2026-11-24

---

<a id="zh"></a>

# 到底是对还是错？——每次都混淆的 p-value，一次弄懂

这是实验室解说仪表盘的**特别篇**。这是不依赖外部库的单一 HTML 文件，双击即可打开，在 GitHub Pages 上也可以直接用仓库地址打开。

文章 · 安相善（[简介](https://adminmrobo.github.io/who_am_i/who_am_i.html)） · M-Robo 公司 CEO

**直接查看：** https://adminmrobo.github.io/what_is_p_value_lab/index.zh.html

## 语言

本系列有韩语原版和 6 个外语版本。

- 选择方法：在页面顶部菜单的 🌐 语言选择框或右下角的 🌐 横幅中选择。所选语言会保存在浏览器中。
- 自动切换：首次进入韩语页面时，如果浏览器语言是受支持的语言，会切换到该语言版本。通过译文地址进入则直接打开。
- 在地址末尾加上 `?lang=en` 等即可直接以该语言打开。
- 语言版文件名的格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/what_is_p_value_lab/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/what_is_p_value_lab/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/what_is_p_value_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/what_is_p_value_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/what_is_p_value_lab/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/what_is_p_value_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/what_is_p_value_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 剧情

在实习生茉雅的花盆肥料实验中，得到了 **p = 0.03**。

- **第一幕 · 实习生组** — 实习生西娅、实习生茉雅、助手 Haru 读取结果，三人都读错了。
- **第二幕 · 未公开 X 组** — X1~X3 说“你们把我们当 NPC 无视吗”，冲去纠正，却以更有说服力的方式出错。
- **第三幕 · 平息** — 两组争执时，算盘宝（计算）、果蝇研究员（重现）、博士（整理）出面劝阻，并通过七步实验逐一核实。

| 人物 | 误解 | 纠正的步骤 |
|---|---|---|
| 实习生西娅 | p 是零假设为真的概率 | ① 零假设的世界 |
| 助手哈鲁 | α 5% 是结论出错的概率 | ② 5%警报 · ③ 1,000项研究 |
| 实习生茉雅 | 不显著就说明没有效果 | ④ 漏掉的效果 |
| 未公开 X1 | p 越小，效果越大 | ⑤ 效果大小与样本大小 |
| 未公开 X2 | 1 − p 就是重现概率 | ⑥ 重现按钮 |
| 未公开 X3 | 0.049 合格，测二十次总会有一个中 | ⑤ 门槛 · ⑥ 二十支飞镖 |
| 全部 | AI 的训练·测试验证与统计的总体·样本验证 | ⑦ 特别对谈 |

## 可直接操作的模型

| 步骤 | 模型 | 可见内容 |
|---|---|---|
| ① | 零假设世界模拟器 | 效应为0的世界里做1,000次实验 → \|t\| ≥ 2.28 비율이 p(0.029)로 수렴 |
| ② | p 值分布模型 | 效果为 0 时 p 均匀分散，5% 会错误拉响（α） |
| ③ | 1,000项研究方格 | 基础率 10%、检定力 80% 时，“显著”中有 36% 是假的 |
| ④ | 检定力模型 | 即使效果真实存在，每组 10 个花盆时约有 81% 被漏掉 |
| ⑤ | 效果·样本分离模型 | 每组10,000盆的话，1.25mm的差距也是p = 0.0004 / 对比0.049与0.051 |
| ⑥ | 重现按钮 · 二十支飞镖 | p = 0.03 的重现概率约 58% / 测量 20 次中至少一个显著 64% |
| ⑦ | 试卷复用模型 | 实力 70% 的 20 个模型中第 1 名在试卷上显示为 76%，在新试卷上变为 70% |
| 对决 | 100 个“显著”结果中，真实的有多少？ | 基础率 10% 时为 64%（果蝇），50% 时为 94%（算盘宝）→ **C 有条件** |

最后有**解读练习台**（10 句判断对错）、16 道测验题、知识索引（节点 71·关系 73）以及本体·文献包（ZIP）。

## 读数字的规则

- 画面中的模拟数值都是**固定随机种子的说明用模型**，并非实际测量值。每个画布都标有印章。
- 花盆实验 A·B 的平均差、标准差和花盆数为示例值，t、p、区间由这些值计算（t = 2.277，p = 0.0285 / t = 1.252，p = 0.227）。
- 文献数值（重现项目 97% → 36%，ImageNet 新试卷下降 11~14 个百分点等）附有脚注编号和页脚出处。
- 本仓库的资料仅供教学使用。

## 文件

| 文件 | 内容 |
|---|---|
| `index.html` | 正文（构建产物，单一 HTML，外部请求仅一个字体） |
| `src/parts/` | 正文片段（头部·第 1~3 幕·①~⑦步骤·对决·总结·数据·公共模块·面板） |
| `src/gen_data.py` | 生成知识索引·JSON-LD·参考文献（CSL）·页面元数据 |
| `src/build.py` | 组装 — 运行一次 `python3 src/build.py` 即可重新生成 `index.html` |
| `src/sprites/pack96.js` | 从角色包提取的 51 种表情（96px，204.5 KB） |
| `COVER_pv.md` | 文章封面指令（韩语指令 + 英文提示词 + 修改流程） |
| `IMG_pv.md` | 图像制作说明（封面·结尾·缩略图） |
| `assets/img/` | 封面·结尾·缩略图·分享预览图 |
| `cover_manifest.json` | 封面·场景图，本体，翻译语言现状 |
| `docs/REVIEW_pv.md` | 检查记录与教学方法自评 |

## 图

| 文件 | 尺寸 | 原始网格 → 放大 |
|---|---|---|
| `assets/img/cover_pv.webp` | 1920×1080 | 480×270 → ×4（NEAREST，无损 WebP） |
| `assets/img/sc_pv_outro.webp` | 1200×800 | 300×200 → ×4 |
| `assets/img/cover_pv_thumb.webp` | 810×540 | 封面中央 405×270 → ×2 |
| `assets/img/cover_pv_og.webp` | 960×504 | 封面 480×252 → ×2（分享预览） |

16 位 RPG 像素风，由 Genspark 制作。提示词见 `COVER_pv.md`、`IMG_pv.md`。

## 许可

文档与代码请咨询作者。**角色（博士、助手 Haru、果蝇研究员、算盘宝、实习生西娅、实习生茉雅、未公开 X1~X3）的名称、设定与画作的著作权归作者安相善所有，未经许可不得使用。**

截至 2026-11-24

---

<a id="ja"></a>

# 合っているのか、間違っているのか？ — いつも混乱する p-value を一度で理解する

研究室解説ダッシュボードの**特別編**です。外部ライブラリのない単一の HTML ファイルなので、ダブルクリックでそのまま開き、GitHub Pages ではリポジトリのアドレスからそのまま開けます。

文・Ahn Sangsun ([紹介](https://adminmrobo.github.io/who_am_i/who_am_i.html)) · (株)M-Robo 代表

**今すぐ見る:** https://adminmrobo.github.io/what_is_p_value_lab/index.ja.html

## 言語

このシリーズは韓国語の原本と外国語版 6 つで見られます。

- 選び方: 画面最上部のメニューの 🌐 言語選択ボックスか、右下の 🌐 バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え: 韓国語ページに初めて来たとき、ブラウザの言語が対応言語なら、その言語版へ移ります。翻訳版のアドレスから入った場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐ開きます。
- 言語版ファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | 今すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [今すぐ見る](https://adminmrobo.github.io/what_is_p_value_lab/index.html) |
| English | `index.en.html` | [今すぐ見る](https://adminmrobo.github.io/what_is_p_value_lab/index.en.html) |
| 中文 | `index.zh.html` | [今すぐ見る](https://adminmrobo.github.io/what_is_p_value_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [今すぐ見る](https://adminmrobo.github.io/what_is_p_value_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [今すぐ見る](https://adminmrobo.github.io/what_is_p_value_lab/index.uz.html) |
| Русский | `index.ru.html` | [今すぐ見る](https://adminmrobo.github.io/what_is_p_value_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [今すぐ見る](https://adminmrobo.github.io/what_is_p_value_lab/index.vi.html) |
<!-- /i18n:langtable -->

## あらすじ

インターンのモアが行った肥料と鉢の実験で **p = 0.03** が出ました。

- **第 1 幕 · インターン班** — インターンのシア、インターンのモア、助手のハルが結果を読み、三人とも誤って読みます。
- **第 2 幕 · 未公開 X 班** — X1〜X3 が「俺たちを NPC扱いするのか」と正しに出てきますが、もっともらしく間違えます。
- **第 3 幕 · 鎮静** — 二つの班が争うと、アバボット (計算)、フルーツ蠅の研究員 (再現)、博士 (整理) が止め、七段階の実験で一つずつ確かめます。

| 誰 | 誤解 | 正す段階 |
|---|---|---|
| インターンのシア | p は帰無仮説が正しい確率 | ① 帰無仮説の世界 |
| 助手のハル | α 5% は結論が誤る確率 | ② 5%の警報 · ③ 研究1,000本 |
| インターンのモア | 有意でなければ効果はない | ④ 捉えられなかった効果 |
| 未公開 X1 | pが小さいほど効果が大きい | ⑤ 効果の大きさと標本の大きさ |
| 未公開 X2 | 1 − p は再現確率 | ⑥ 再現ボタン |
| 未公開 X3 | 0.049は合格、二十個測れば一つは引っかかる | ⑤ 境界線 · ⑥ ダーツ二十本 |
| すべて | AI の学習・テストの検証と統計の母集団・標本の検証 | ⑦ 特別対談 |

## 直接触れるモデル

| 段階 | モデル | 見えるもの |
|---|---|---|
| ① | 帰無仮説の世界シミュレーター | 効果0の世界で実験1,000回 → \|t\| ≥ 2.28 비율이 p(0.029)로 수렴 |
| ② | p 値の分布モデル | 効果 0 なら p は一様に散らばり、5% が誤って鳴る (α) |
| ③ | 研究1,000本のグリッド | 基礎率 10%・検出力 80% なら「有意」の 36% が偽 |
| ④ | 検出力モデル | 効果が本当にあっても鉢 10 個ずつなら約 81% を見逃す |
| ⑤ | 効果・標本分離モデル | 鉢植え10,000個なら、1.25mmの差でもp = 0.0004 / 0.049と0.051の比較 |
| ⑥ | 再現ボタン · ダーツ二十本 | p = 0.03 の再現確率 約 58% / 測定 20 個のうち一つ以上有意 64% |
| ⑦ | 試験紙の再利用モデル | 実力 70% のモデル 20 個中の 1 位が 76% に見え、新しい試験紙で 70% に |
| 対決 | 「有意」な結果 100 個のうち本物は？ | 基礎率 10% なら 64% (フルーツ蠅)、50% なら 94% (アバボット) → **C 条件付き** |

最後に**解釈の練習帳** (文 10 個の ○×)、確認クイズ 16 問、知識索引 (点 71・関係 73)、オントロジー・書誌パッケージ (ZIP) があります。

## 数字の読み方のルール

- 画面のシミュレーション数値はすべて**シードを固定した説明用のモデル**で、実際の測定値ではありません。キャンバスごとにスタンプが付いています。
- 鉢実験 A・B の平均の差・標準偏差・鉢の数は例示値で、t・p・区間はその値から計算しました (t = 2.277, p = 0.0285 / t = 1.252, p = 0.227)。
- 文献の数値 (再現プロジェクト 97% → 36%、ImageNet の新しいテストで 11〜14%p 低下 など) には脚注番号と末尾の出典が付いています。
- このリポジトリの資料は教育用です。

## ファイル

| ファイル | 内容 |
|---|---|
| `index.html` | 本文 (ビルド結果、単一 HTML、外部リクエストはフォント一つ) |
| `src/parts/` | 本文の断片 (頭・1〜3 幕・①〜⑦段階・対決・整理・データ・共通モジュール・パネル) |
| `src/gen_data.py` | 知識索引・JSON-LD・参考文献 (CSL)・ページメタの生成 |
| `src/build.py` | 組み立て — `python3 src/build.py` を一度実行すると `index.html` が作り直されます |
| `src/sprites/pack96.js` | キャラクターパックから切り出した表情 51 種 (96px, 204.5 KB) |
| `COVER_pv.md` | 記事の表紙の指示文 (韓国語の指示 + 英語のプロンプト + 反映手順) |
| `IMG_pv.md` | 画像制作の仕様書 (表紙・アウトロ・サムネイル) |
| `assets/img/` | 表紙・アウトロ・サムネイル・共有プレビューの絵 |
| `cover_manifest.json` | 表紙・場面の絵、オントロジー、翻訳言語の状況 |
| `docs/REVIEW_pv.md` | 点検の記録と教授法の自己採点 |

## 図

| ファイル | 大きさ | 元の格子 → 拡大 |
|---|---|---|
| `assets/img/cover_pv.webp` | 1920×1080 | 480×270 → ×4 (NEAREST, 無損失 WebP) |
| `assets/img/sc_pv_outro.webp` | 1200×800 | 300×200 → ×4 |
| `assets/img/cover_pv_thumb.webp` | 810×540 | 表紙の中央 405×270 → ×2 |
| `assets/img/cover_pv_og.webp` | 960×504 | 表紙 480×252 → ×2 (共有プレビュー) |

16 ビット RPG ドット絵、Genspark で制作。プロンプトは `COVER_pv.md`、`IMG_pv.md` にあります。

## ライセンス

文書とコードは著者にお問い合わせください。**キャラクター (博士・助手のハル・フルーツ蠅の研究員・アバボット・インターンのシア・インターンのモア・未公開 X1〜X3) の名前・設定・絵は著作権者の Ahn Sangsun に帰属し、許可なく使用することはできません。**

基準時点 2026-11-24

---

<a id="uz"></a>

# Bu haqiqatmi yoki yo‘qmi? — har safar chalkashadigan p-value ni bir marta tushunish

Tadqiqot laboratoriyasi tushuntirish dashbordining **maxsus sonidir**. Tashqi kutubxonasiz yagona HTML fayl, shuning uchun ikki marta bosish bilan ochiladi, GitHub Pages da esa repozitoriy manzili orqali ochiladi.

Matn · Ahn Sangsun ([tanishtiruv](https://adminmrobo.github.io/who_am_i/who_am_i.html)) · (MChJ) M-Robo rahbari

**To‘g‘ridan-to‘g‘ri ochish:** https://adminmrobo.github.io/what_is_p_value_lab/index.uz.html

## Til

Bu seriya koreys asl nusxasi va 6 ta chet el tilidagi nashri bilan o‘qiladi.

- Tanlash: yuqori menyudagi 🌐 til tanlash kutisi yoki pastki o‘ng burchakdagi 🌐 banner orqali. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik o‘tish: koreyscha sahifaga birinchi marta kirilganda, brauzer tili qo‘llab-quvvatlansa, o‘sha tildagi nashrga o‘tiladi. Tarjima manzili bilan kirilsa, o‘sha holatda ochiladi.
- Manzil oxiriga `?lang=en` kabi qo‘shsangiz, o‘sha tilda to‘g‘ridan-to‘g‘ri ochiladi.
- Tildagi fayl nomi `nom.tilkodi.html` ko‘rinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | To‘g‘ridan-to‘g‘ri ochish |
|---|---|---|
| 한국어 | `index.html` | [To‘g‘ridan-to‘g‘ri ochish](https://adminmrobo.github.io/what_is_p_value_lab/index.html) |
| English | `index.en.html` | [To‘g‘ridan-to‘g‘ri ochish](https://adminmrobo.github.io/what_is_p_value_lab/index.en.html) |
| 中文 | `index.zh.html` | [To‘g‘ridan-to‘g‘ri ochish](https://adminmrobo.github.io/what_is_p_value_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [To‘g‘ridan-to‘g‘ri ochish](https://adminmrobo.github.io/what_is_p_value_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [To‘g‘ridan-to‘g‘ri ochish](https://adminmrobo.github.io/what_is_p_value_lab/index.uz.html) |
| Русский | `index.ru.html` | [To‘g‘ridan-to‘g‘ri ochish](https://adminmrobo.github.io/what_is_p_value_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [To‘g‘ridan-to‘g‘ri ochish](https://adminmrobo.github.io/what_is_p_value_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Syujet

Stajyor Moaning o‘g‘it tajribasida **p = 0.03** chiqdi.

- **1-pardа · Stajyorlar jamoasi** — stajyor Sia, stajyor Moa va yordamchi Haru natijani o‘qiydi va uchalasi ham noto‘g‘ri o‘qiydi.
- **2-pardа · Oshkor etilmagan X jamoasi** — X1–X3 “bizni NPC deb mensimaysizmi?” deb tuzatishga chiqadi, lekin yanada ishonarli xato qiladi.
- **3-pardа · Tinchlanish** — ikki tomon tortishganda, hisobchi bot (hisob), meva pashshasi tadqiqotchisi (takror) va doktor (xulosa) ajratadi va yetti bosqichli tajriba bilan birma-bir tekshiriladi.

| Kim | Xato | Tuzatish bosqichi |
|---|---|---|
| Stajyor Sia | p — nol gipoteza to‘g‘ri bo‘lish ehtimoli | ① nol gipotezaning dunyosi |
| Yordamchi Haru | α 5% — xulosa xato bo‘lish ehtimoli | ② 5% signal · ③ 1,000 ta tadqiqot |
| Stajyor Moa | Ahamiyatsiz bo‘lsa, effekt yo‘q | ④ o‘tkazib yuborilgan effekt |
| Maxfiy X1 | p qancha kichik boʻlsa, effekt shuncha katta | ⑤ effekt kattaligi va namuna hajmi |
| Maxfiy X2 | 1 − p — takror topilish ehtimoli | ⑥ takrorlash tugmasi |
| Maxfiy X3 | 0.049 o‘tdi, yigirmata o‘lchovda bittasi ilinadi | ⑤ chegara · ⑥ yigirma o‘q |
| Ikkalasi uchun umumiy | AI da o‘qitish–test tekshiruvi va statistikada populyatsiya–namuna tekshiruvi | ⑦ maxsus suhbat |

## Qo‘lda sinaladigan modellar

| Bosqich | Model | Ko‘rinadigan narsa |
|---|---|---|
| ① | Nol gipoteza dunyosi simulyatori | Ta’siri 0 bo‘lgan dunyoda 1,000 tajriba → \|t\| ≥ 2.28 비율이 p(0.029)로 수렴 |
| ② | p-qiymat taqsimoti modeli | effekt 0 bo‘lsa p teng taqsimlanadi va 5% noto‘g‘ri chalinadi (α) |
| ③ | 1,000 tadqiqot to‘ri | asos stavka 10%, quvvat 80% bo‘lsa, “ahamiyatli”larning 36% i soxta |
| ④ | quvvat modeli | effekt haqiqatan bor bo‘lsa ham, gullar 10 tadan bo‘lsa, taxminan 81% o‘tkazib yuboriladi |
| ⑤ | effekt va namuna ajratilgan model | 10,000 ta gulli idishda 1.25 mm farq ham p = 0.0004 / 0.049 va 0.051 solishtirish |
| ⑥ | takrorlash tugmasi · yigirma o‘q | p = 0.03 ning takror topilishi taxminan 58% / 20 o‘lchovda kamida bittasi ahamiyatli 64% |
| ⑦ | test varag‘ini qayta ishlatish modeli | mahorati 70% bo‘lgan 20 modeldan 1-o‘rin 76% ko‘rindi, yangi varaqda esa 70% chiqdi |
| Bellashuv | “Ahamiyatli” natijalarning 100 tasidan haqiqiysi qaysi? | asos stavka 10% bo‘lsa 64% (fizika), 50% bo‘lsa 94% (hisobchi) → **C shartli** |

Oxirida **talqin mashqlari** (10 ta gap, to‘g‘ri/noto‘g‘ri), 16 savollik test, bilimlar indeksi (nuqta 71, bog‘liqlik 73) va ontologiya va bibliografiya to‘plami (ZIP) bor.

## Raqamlarni o‘qish qoidasi

- Ekrandagi simulyatsiya raqamlarining hammasi **tohmi o‘zgarmas, tushuntirish uchun model**, haqiqiy o‘lchov qiymatlari emas. Har bir rasmda belgi bor.
- Gul tajribasi A va B ning o‘rtacha farqi, standart og‘ish va gullar soni misol qiymatlari, t, p va intervallar shu qiymatlardan hisoblangan (t = 2.277, p = 0.0285 / t = 1.252, p = 0.227).
- Adabiy raqamlar (takrorlash loyihasi 97% → 36%, ImageNet yangi test varag‘ida 11–14 foizpunkt pasayish va h.k.) izoh raqami va pastki manba bilan keltirilgan.
- Bu repozitoriydagi materiallar o‘quv maqsadida.

## Fayllar

| Fayllar | Mazmun |
|---|---|
| `index.html` | Asosiy matn (build natijasi, yagona HTML, tashqi so‘rov — bitta shrift) |
| `src/parts/` | Asosiy matn bo‘laklari (sarlavha, 1–3 pardalar, ①–⑦ bosqichlar, bellashuv, xulosa, ma’lumot, umumiy modul, panellar) |
| `src/gen_data.py` | Bilimlar indeksi · JSON-LD · adabiyotlar ro‘yxati (CSL) · sahifa meta yaratish |
| `src/build.py` | Yig‘ish — `python3 src/build.py` bir marta ishlatilsa, `index.html` qayta yaratiladi |
| `src/sprites/pack96.js` | Personaj paketidan olingan 51 ta ifoda (96px, 204.5 KB) |
| `COVER_pv.md` | Maqola muqovasi uchun ko‘rsatma (koreyscha ko‘rsatma + ingliz tilidagi prompt + qo‘llash tartibi) |
| `IMG_pv.md` | Tasvir ishlab chiqarish spetsifikatsiyasi (muqova, xotima, eskiz) |
| `assets/img/` | Muqova, xotima, eskiz va ulashish oldindan ko‘rinish rasmlari |
| `cover_manifest.json` | Muqova va sahna rasmlari, ontologiya, tarjima tillari holati |
| `docs/REVIEW_pv.md` | Tekshiruv yozuvlari va pedagogik o‘z-o‘zini baholash |

## Rasm

| Fayllar | Kattalik | Asl panjara → kattalashtirish |
|---|---|---|
| `assets/img/cover_pv.webp` | 1920×1080 | 480×270 → ×4 (NEAREST, yo‘qotishsiz WebP) |
| `assets/img/sc_pv_outro.webp` | 1200×800 | 300×200 → ×4 |
| `assets/img/cover_pv_thumb.webp` | 810×540 | Muqova markazi 405×270 → ×2 |
| `assets/img/cover_pv_og.webp` | 960×504 | Muqova 480×252 → ×2 (ulashish oldindan ko‘rinishi) |

16-bit RPG piksel san’ati, Genspark yordamida yaratilgan. Promptlar `COVER_pv.md` va `IMG_pv.md` da.

## Litsenziya

Hujjat va kod uchun muallifga murojaat qiling. **Personajlarning (doktor, yordamchi Haru, meva pashshasi tadqiqotchisi, hisobchi bot, stajyor Sia, stajyor Moa, oshkor etilmagan X1–X3) ismi, sozlamasi va rasmlari muallif Ahn Sangsun huquqiga ega va ruxsatsiz foydalanib bo‘lmaydi.**

Asos sana 2026-11-24

---

<a id="ru"></a>

# Верно или неверно? — p-value, которое всегда путает, разобранное за один раз

Специальный выпуск лабораторного обзора. Это один HTML-файл без внешних библиотек: открывается двойным щелчком и работает на GitHub Pages по адресу репозитория.

Автор: Ан Сансун ([о себе](https://adminmrobo.github.io/who_am_i/who_am_i.html)) · генеральный директор M-Robo

**Открыть сразу:** https://adminmrobo.github.io/what_is_p_value_lab/index.ru.html

## Язык

Этот цикл доступен на корейском оригинале и на шести переводах.

- Выбор: в верхнем меню выберите поле 🌐 или баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автопереход: при первом открытии корейской страницы, если язык браузера поддерживается, открывается перевод на этот язык. Если вы зашли по адресу перевода, он откроется как есть.
- Добавьте в конец адреса `?lang=en` (или другой код), чтобы открыть сразу на нужном языке.
- Файлы переводов называются `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/what_is_p_value_lab/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/what_is_p_value_lab/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/what_is_p_value_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/what_is_p_value_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/what_is_p_value_lab/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/what_is_p_value_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/what_is_p_value_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Сюжет

В эксперименте стажёра Моа с удобрением для горшков получилось **p = 0,03**.

- **Акт 1 · команда стажёров** — стажёрка Сия, стажёрка Моа и ассистент Хару читают результат и все трое читают его неправильно.
- **Акт 2 · команда X (Секрет)** — X1–X3 считают, что над ними насмехаются, и выходят поправить, но ошибаются ещё убедительнее.
- **Акт 3 · успокоение** — когда две команды спорят, АбаБот (расчёты), Исследователь-дрозофила (воспроизведение) и Доктор (итог) их останавливают, и семь шагов экспериментов проверяют всё по очереди.

| Кто | Заблуждение | Шаг исправления |
|---|---|---|
| Стажёрка Сия | p — вероятность, что нулевая гипотеза верна | ① Мир нулевой гипотезы |
| Ассистент Хару | α 5% — вероятность ошибиться в выводе | ② Тревога при 5% · ③ 1000 исследований |
| Стажёрка Моа | Не значимо — значит, эффекта нет | ④ Пропущенный эффект |
| Секрет X1 | Чем меньше p, тем больше эффект | ⑤ Величина эффекта и размер выборки |
| Секрет X2 | 1 − p — вероятность повторения | ⑥ Кнопка повтора |
| Секрет X3 | 0.049 — зачёт, двадцать признаков — один обязательно «сработает» | ⑤ Порог · ⑥ Двадцать дротиков |
| Общее | Проверка ИИ на обучении и тесте и проверка статистики на генеральной совокупности и выборке | ⑦ Особая беседа |

## Модели, которыми можно управлять

| Шаг | Модель | Что видно |
|---|---|---|
| ① | Симулятор мира нулевой гипотезы | 1000 экспериментов в мире с нулевым эффектом → \|t\| ≥ 2.28 비율이 p(0.029)로 수렴 |
| ② | Модель распределения p-значений | При эффекте 0 p равномерно разбросано, и 5% срабатывают ложно (α) |
| ③ | Решётка из 1000 исследований | При базовой доле 10% и мощности 80% 36% «значимых» — ложные |
| ④ | Модель мощности | Даже при настоящем эффекте с 10 горшками на группу пропускается около 81% |
| ⑤ | Модель с разделением эффекта и выборки | При 10 000 горшков даже разница в 1,25 мм даёт p = 0.0004 / Сравнение 0.049 и 0.051 |
| ⑥ | Кнопка повтора · двадцать дротиков | p = 0,03 — вероятность повтора около 58% / хотя бы один значимый из 20 замеров 64% |
| ⑦ | Модель повторного использования теста | Лучший из 20 моделей с истинными способностями 70% показал 76%, а на новой контрольной — 70% |
| Поединок | Из 100 «значимых» результатов сколько настоящих? | При базовой доле 10% — 64% (дрозофила), при 50% — 94% (АбаБот) → **C условно** |

В конце — **рабочая тетрадь по интерпретации** (10 утверждений верно/неверно), 16 вопросов для проверки, указатель знаний (точки 71, связи 73) и пакет онтологии и библиографии (ZIP).

## Правила чтения цифр

- Цифры симуляций на экране — **пояснительная модель с фиксированным seed**, а не реальные измерения. На каждом холсте есть отметка.
- Средняя разница, стандартное отклонение и число горшков в экспериментах A и B с горшками — примерные значения, а t, p и интервалы рассчитаны по ним (t = 2.277, p = 0.0285 / t = 1.252, p = 0.227).
- Литературные цифры (проект воспроизводимости 97% → 36%, падение на новой контрольной ImageNet на 11–14 п.п. и др.) сопровождаются номерами сносок и источниками внизу страницы.
- Материалы этого репозитория предназначены для обучения.

## Файлы

| Файлы | Содержание |
|---|---|
| `index.html` | Текст (результат сборки, один HTML, внешний запрос только для шрифта) |
| `src/parts/` | Фрагменты текста (шапка · акты 1–3 · шаги ①–⑦ · поединок · итог · данные · общие модули · панели) |
| `src/gen_data.py` | Генерация указателя знаний · JSON-LD · списка литературы (CSL) · метаданных страницы |
| `src/build.py` | Сборка — одна команда `python3 src/build.py` пересоздаёт `index.html` |
| `src/sprites/pack96.js` | 51 выражение персонажей, вырезанное из пакета (96px, 204,5 КБ) |
| `COVER_pv.md` | Инструкция для обложки статьи (русская инструкция + английский промпт + порядок внесения изменений) |
| `IMG_pv.md` | Спецификация для изображений (обложка, финал, миниатюра) |
| `assets/img/` | Картинки обложки, финала, миниатюры и превью для шаринга |
| `cover_manifest.json` | Обложка, сценовые картинки, онтология, статус языков перевода |
| `docs/REVIEW_pv.md` | Журнал проверок и самооценка методики преподавания |

## Рисунок

| Файлы | Размер | Исходная сетка → увеличение |
|---|---|---|
| `assets/img/cover_pv.webp` | 1920×1080 | 480×270 → ×4 (NEAREST, WebP без потерь) |
| `assets/img/sc_pv_outro.webp` | 1200×800 | 300×200 → ×4 |
| `assets/img/cover_pv_thumb.webp` | 810×540 | Центр обложки 405×270 → ×2 |
| `assets/img/cover_pv_og.webp` | 960×504 | Обложка 480×252 → ×2 (превью для шаринга) |

Пиксель-арт в стиле 16-битной RPG, создан в Genspark. Промпты — в `COVER_pv.md` и `IMG_pv.md`.

## Лицензия

По документам и коду обращайтесь к автору. **Имена, описания и изображения персонажей (Доктор, ассистент Хару, Исследователь-дрозофила, АбаБот, стажёрка Сия, стажёрка Моа, Секрет X1–X3) принадлежат правообладателю Ан Сансуну и не могут использоваться без разрешения.**

Дата среза 2026-11-24

---

<a id="vi"></a>

# Đúng hay sai? — Giải thích p-value một lần cho rõ, dù bạn đã nhầm nó nhiều lần

Đây là **bản đặc biệt** của dashboard giải thích Phòng thí nghiệm. Là một tệp HTML đơn không cần thư viện ngoài, nên mở bằng cách nhấp đúp và trên GitHub Pages có thể mở bằng đường dẫn kho lưu trữ.

Bài viết · Ahn Sangsun ([Giới thiệu](https://adminmrobo.github.io/who_am_i/who_am_i.html)) · Giám đốc điều hành M-Robo

**Xem ngay:** https://adminmrobo.github.io/what_is_p_value_lab/index.vi.html

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và 6 bản dịch.

- Cách chọn: chọn ở hộp 🌐 Ngôn ngữ trên menu cùng đầu trang hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn được trình duyệt ghi nhớ.
- Tự động chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt được hỗ trợ thì chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay bằng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mã-ngôn-ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/what_is_p_value_lab/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/what_is_p_value_lab/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/what_is_p_value_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/what_is_p_value_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/what_is_p_value_lab/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/what_is_p_value_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/what_is_p_value_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Tóm tắt nội dung

Trong thí nghiệm phân bón chậu của thực tập sinh Moa, đã có **p = 0,03**.

- **Hồi 1 · Nhóm thực tập** — Thực tập sinh Sia, thực tập sinh Moa và trợ lý Haru đọc kết quả và cả ba đều đọc sai.
- **Hồi 2 · Nhóm X bí mật** — X1~X3 kéo đến đính chính vì "coi chúng tôi là NPC à?", nhưng lại sai một cách thuyết phục hơn.
- **Hồi 3 · Hạ nhiệt** — Khi hai bên cãi nhau, AbaBot (tính toán), Nhà nghiên cứu Ruồi giấm (tái lập) và Tiến sĩ (tổng kết) can ngăn, rồi bảy bước thí nghiệm kiểm chứng từng điểm.

| Ai | Hiểu lầm | Bước đính chính |
|---|---|---|
| Thực tập sinh Sia | p là xác suất giả thuyết vô hiệu đúng | ① Thế giới của giả thuyết vô hiệu |
| Trợ lý Haru | α 5% là xác suất kết luận sai | ② Báo động 5% · ③ 1.000 nghiên cứu |
| Thực tập sinh Moa | Không có ý nghĩa thì không có hiệu ứng | ④ Hiệu ứng bị bỏsót |
| X1 chưa công bố | p càng nhỏ thì hiệu ứng càng lớn | ⑤ Kích thước hiệu ứng và cỡ mẫu |
| X2 chưa công bố | 1 − p là xác suất tái lập | ⑥ Nút tái lập |
| X3 chưa công bố | 0.049 là đậu, đo hai mươi cái thì sẽ vướng một cái | ⑤ Ngưỡng · ⑥ Hai mươi lần ném phi tiêu |
| Tất cả | Kiểm chứng huấn luyện–kiểm tra của AI và kiểm định tổng thể–mẫu của thống kê | ⑦ Đối thoại đặc biệt |

## Mô hình để tự thao tác

| Bước | Mô hình | Thứ hiển thị |
|---|---|---|
| ① | Bộ mô phỏng thế giới giả thuyết vô hiệu | Thí nghiệm 1.000 lần trong thế giới hiệu ứng 0 → \|t\| ≥ 2.28 비율이 p(0.029)로 수렴 |
| ② | Mô hình phân bố p-value | Khi hiệu ứng là 0, p phân tán đều và 5% báo động sai (α) |
| ③ | Lưới 1.000 nghiên cứu | Tỉ lệ nền 10%, power 80% thì 36% kết quả "có ý nghĩa" là giả |
| ④ | Mô hình power | Dù hiệu ứng thật tồn tại, với 10 chậu mỗi nhóm thì bỏ sót khoảng 81% |
| ⑤ | Mô hình tách hiệu ứng và cỡ mẫu | Với 10.000 chậu, chênh lệch 1.25 mm cũng cho p = 0.0004 / so sánh 0.049 và 0.051 |
| ⑥ | Nút tái lập · hai mươi lần ném phi tiêu | Xác suất tái lập của p = 0,03 khoảng 58% / có ít nhất một kết quả có ý nghĩa trong 20 phép đo là 64% |
| ⑦ | Mô hình tái dùng đề thi | Hạng nhất trong 20 mô hình có năng lực 70% hiện 76%, rồi trên đề mới còn 70% |
| Đối đầu | Trong 100 kết quả "có ý nghĩa", bao nhiêu là thật? | Tỉ lệ nền 10% thì 64% (Ruồi giấm), 50% thì 94% (AbaBot) → **C có điều kiện** |

Cuối cùng có **Sổ tay diễn giải** (10 câu Đúng/Sai), 16 câu quiz kiểm tra, chỉ mục tri thức (71 điểm, 73 quan hệ) và gói bản thể học–thư mục (ZIP).

## Quy tắc đọc số liệu

- Mọi số liệu mô phỏng trên màn hình đều là **mô hình minh họa với hạt giống cố định**, không phải số đo thực. Mỗi khung hình có dấu xác nhận.
- Chênh lệch trung bình, độ lệch chuẩn và số chậu của thí nghiệm chậu cây A·B là giá trị ví dụ, còn t·p·khoảng được tính từ các giá trị đó (t = 2.277, p = 0.0285 / t = 1.252, p = 0.227).
- Số liệu văn liệu (tái lập 97% → 36%, ImageNet giảm 11~14%p trên đề mới, v.v.) có số chú thích và nguồn ở chân trang.
- Tài liệu trong kho này chỉ dành cho mục đích giáo dục.

## Tệp

| Tệp | Nội dung |
|---|---|
| `index.html` | Nội dung (kết quả build, một HTML đơn, chỉ một yêu cầu ngoài là phông chữ) |
| `src/parts/` | Các đoạn nội dung (đầu trang, Hồi 1–3, bước ①~⑦, đối đầu, tổng kết, dữ liệu, mô-đun dùng chung, bảng điều khiển) |
| `src/gen_data.py` | Tạo chỉ mục tri thức·JSON-LD·tài liệu tham khảo (CSL)·siêu dữ liệu trang |
| `src/build.py` | Lắp ráp — chỉ cần `python3 src/build.py` một lần là `index.html` được tạo lại |
| `src/sprites/pack96.js` | 51 biểu cảm lấy từ bộ nhân vật (96px, 204,5 KB) |
| `COVER_pv.md` | Chỉ dẫn ảnh bìa bài viết (chỉ dẫn tiếng Hàn + prompt tiếng Anh + quy trình phản hồi) |
| `IMG_pv.md` | Bản đặc tả sản xuất hình ảnh (bìa, phần kết, thumbnail) |
| `assets/img/` | Hình bìa, kết, thumbnail, ảnh xem trước chia sẻ |
| `cover_manifest.json` | Hình bìa và hình cảnh, bản thể học, tình trạng ngôn ngữ dịch |
| `docs/REVIEW_pv.md` | Ghi chép kiểm tra và tự chấm phương pháp giảng dạy |

## Hình

| Tệp | Kích thước | Lưới gốc → phóng to |
|---|---|---|
| `assets/img/cover_pv.webp` | 1920×1080 | 480×270 → ×4 (NEAREST, WebP không mất dữ liệu) |
| `assets/img/sc_pv_outro.webp` | 1200×800 | 300×200 → ×4 |
| `assets/img/cover_pv_thumb.webp` | 810×540 | Giữa ảnh bìa 405×270 → ×2 |
| `assets/img/cover_pv_og.webp` | 960×504 | Ảnh bìa 480×252 → ×2 (xem trước chia sẻ) |

Pixel art RPG 16-bit, sản xuất bằng Genspark. Prompt nằm trong `COVER_pv.md`, `IMG_pv.md`.

## Giấy phép

Vui lòng liên hệ tác giả về tài liệu và mã nguồn. **Tên, thiết lập và hình vẽ của nhân vật (Tiến sĩ, trợ lý Haru, Nhà nghiên cứu Ruồi giấm, AbaBot, thực tập sinh Sia, thực tập sinh Moa, X1~X3 bí mật) thuộc về tác giả Ahn Sangsun và không được sử dụng khi chưa được phép.**

Thời điểm tham chiếu 2026-11-24

---

<a id="zh"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# 到底是对还是错？——每次都混淆的 p-value，一次弄懂

这是实验室解说仪表盘的**特别篇**。这是不依赖外部库的单一 HTML 文件，双击即可打开，在 GitHub Pages 上也可以直接用仓库地址打开。

文章 · 安相善（[简介](https://adminmrobo.github.io/who_am_i/who_am_i.html)） · M-Robo 公司 CEO

**直接查看：** https://adminmrobo.github.io/what_is_p_value_lab/index.zh.html

## 语言

本系列有韩语原版和 6 个外语版本。

- 选择方法：在页面顶部菜单的 🌐 语言选择框或右下角的 🌐 横幅中选择。所选语言会保存在浏览器中。
- 自动切换：首次进入韩语页面时，如果浏览器语言是受支持的语言，会切换到该语言版本。通过译文地址进入则直接打开。
- 在地址末尾加上 `?lang=en` 等即可直接以该语言打开。
- 语言版文件名的格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/what_is_p_value_lab/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/what_is_p_value_lab/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/what_is_p_value_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/what_is_p_value_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/what_is_p_value_lab/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/what_is_p_value_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/what_is_p_value_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 剧情

在实习生茉雅的花盆肥料实验中，得到了 **p = 0.03**。

- **第一幕 · 实习生组** — 实习生西娅、实习生茉雅、助手 Haru 读取结果，三人都读错了。
- **第二幕 · 未公开 X 组** — X1~X3 说“你们把我们当 NPC 无视吗”，冲去纠正，却以更有说服力的方式出错。
- **第三幕 · 平息** — 两组争执时，算盘宝（计算）、果蝇研究员（重现）、博士（整理）出面劝阻，并通过七步实验逐一核实。

| 人物 | 误解 | 纠正的步骤 |
|---|---|---|
| 实习生西娅 | p 是零假设为真的概率 | ① 零假设的世界 |
| 助手哈鲁 | α 5% 是结论出错的概率 | ② 5%警报 · ③ 1,000项研究 |
| 实习生茉雅 | 不显著就说明没有效果 | ④ 漏掉的效果 |
| 未公开 X1 | p 越小，效果越大 | ⑤ 效果大小与样本大小 |
| 未公开 X2 | 1 − p 就是重现概率 | ⑥ 重现按钮 |
| 未公开 X3 | 0.049 合格，测二十次总会有一个中 | ⑤ 门槛 · ⑥ 二十支飞镖 |
| 全部 | AI 的训练·测试验证与统计的总体·样本验证 | ⑦ 特别对谈 |

## 可直接操作的模型

| 步骤 | 模型 | 可见内容 |
|---|---|---|
| ① | 零假设世界模拟器 | 效应为0的世界里做1,000次实验 → \|t\| ≥ 2.28 비율이 p(0.029)로 수렴 |
| ② | p 值分布模型 | 效果为 0 时 p 均匀分散，5% 会错误拉响（α） |
| ③ | 1,000项研究方格 | 基础率 10%、检定力 80% 时，“显著”中有 36% 是假的 |
| ④ | 检定力模型 | 即使效果真实存在，每组 10 个花盆时约有 81% 被漏掉 |
| ⑤ | 效果·样本分离模型 | 每组10,000盆的话，1.25mm的差距也是p = 0.0004 / 对比0.049与0.051 |
| ⑥ | 重现按钮 · 二十支飞镖 | p = 0.03 的重现概率约 58% / 测量 20 次中至少一个显著 64% |
| ⑦ | 试卷复用模型 | 实力 70% 的 20 个模型中第 1 名在试卷上显示为 76%，在新试卷上变为 70% |
| 对决 | 100 个“显著”结果中，真实的有多少？ | 基础率 10% 时为 64%（果蝇），50% 时为 94%（算盘宝）→ **C 有条件** |

最后有**解读练习台**（10 句判断对错）、16 道测验题、知识索引（节点 71·关系 73）以及本体·文献包（ZIP）。

## 读数字的规则

- 画面中的模拟数值都是**固定随机种子的说明用模型**，并非实际测量值。每个画布都标有印章。
- 花盆实验 A·B 的平均差、标准差和花盆数为示例值，t、p、区间由这些值计算（t = 2.277，p = 0.0285 / t = 1.252，p = 0.227）。
- 文献数值（重现项目 97% → 36%，ImageNet 新试卷下降 11~14 个百分点等）附有脚注编号和页脚出处。
- 本仓库的资料仅供教学使用。

## 文件

| 文件 | 内容 |
|---|---|
| `index.html` | 正文（构建产物，单一 HTML，外部请求仅一个字体） |
| `src/parts/` | 正文片段（头部·第 1~3 幕·①~⑦步骤·对决·总结·数据·公共模块·面板） |
| `src/gen_data.py` | 生成知识索引·JSON-LD·参考文献（CSL）·页面元数据 |
| `src/build.py` | 组装 — 运行一次 `python3 src/build.py` 即可重新生成 `index.html` |
| `src/sprites/pack96.js` | 从角色包提取的 51 种表情（96px，204.5 KB） |
| `COVER_pv.md` | 文章封面指令（韩语指令 + 英文提示词 + 修改流程） |
| `IMG_pv.md` | 图像制作说明（封面·结尾·缩略图） |
| `assets/img/` | 封面·结尾·缩略图·分享预览图 |
| `cover_manifest.json` | 封面·场景图，本体，翻译语言现状 |
| `docs/REVIEW_pv.md` | 检查记录与教学方法自评 |

## 图

| 文件 | 尺寸 | 原始网格 → 放大 |
|---|---|---|
| `assets/img/cover_pv.webp` | 1920×1080 | 480×270 → ×4（NEAREST，无损 WebP） |
| `assets/img/sc_pv_outro.webp` | 1200×800 | 300×200 → ×4 |
| `assets/img/cover_pv_thumb.webp` | 810×540 | 封面中央 405×270 → ×2 |
| `assets/img/cover_pv_og.webp` | 960×504 | 封面 480×252 → ×2（分享预览） |

16 位 RPG 像素风，由 Genspark 制作。提示词见 `COVER_pv.md`、`IMG_pv.md`。

## 许可

文档与代码请咨询作者。**角色（博士、助手 Haru、果蝇研究员、算盘宝、实习生西娅、实习生茉雅、未公开 X1~X3）的名称、设定与画作的著作权归作者安相善所有，未经许可不得使用。**

截至 2026-11-24

---

<a id="en"></a>

# Is it right or wrong? — Understanding the p-value you always get confused about, in one go

This is a **special edition** of the lab explainer dashboard. It is a single HTML file with no external libraries, so it opens with a double-click and loads from the repository URL on GitHub Pages.

Written by Ahn Sangsun ([About](https://adminmrobo.github.io/who_am_i/who_am_i.html)) · CEO, M-Robo Inc.

**Open now:** https://adminmrobo.github.io/what_is_p_value_lab/index.en.html

## Language

This series is available in the original Korean and six translations.

- To choose: use the 🌐 language selector in the top menu or the 🌐 banner in the lower right. Your choice is remembered in the browser.
- Auto-switch: on first visit to the Korean page, if the browser language is supported, it moves you to that language version. Opening a translated address keeps that version.
- Append `?lang=en` (and so on) to the address to open it directly in that language.
- Translated files are named `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | Open now |
|---|---|---|
| 한국어 | `index.html` | [Open now](https://adminmrobo.github.io/what_is_p_value_lab/index.html) |
| English | `index.en.html` | [Open now](https://adminmrobo.github.io/what_is_p_value_lab/index.en.html) |
| 中文 | `index.zh.html` | [Open now](https://adminmrobo.github.io/what_is_p_value_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Open now](https://adminmrobo.github.io/what_is_p_value_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open now](https://adminmrobo.github.io/what_is_p_value_lab/index.uz.html) |
| Русский | `index.ru.html` | [Open now](https://adminmrobo.github.io/what_is_p_value_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open now](https://adminmrobo.github.io/what_is_p_value_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Storyline

In intern Moa's fertilizer-on-pots experiment, **p = 0.03** came out.

- **Act 1 · Intern team** — Intern Sia, Intern Moa, and assistant Haru read the result and all three misread it.
- **Act 2 · Secret team X** — X1 to X3 rush in, insisting "you're treating us as NPCs!" to set things straight, but they are wrong in a more convincing way.
- **Act 3 · Calming down** — As the two sides argue, AbaBot (calculation), the Fruit Fly Researcher (replication), and the Doctor (summary) step in and check each point one by one through seven stages of experiments.

| Who | Misconception | Correcting stage |
|---|---|---|
| Intern Sia | p is the probability the null hypothesis is true | ① The null-hypothesis world |
| Assistant Haru | α of 5% is the probability the conclusion is wrong | ② 5% alarm · ③ 1,000 studies |
| Intern Moa | If not significant, there is no effect | ④ The effect that was missed |
| Secret X1 | The smaller p, the bigger the effect | ⑤ Effect size and sample size |
| Secret X2 | 1 − p is the replication probability | ⑥ The replicate button |
| Secret X3 | 0.049 passes, and measuring twenty times, one always gets caught | ⑤ The threshold · ⑥ Twenty darts |
| Both | AI training/test validation and statistical population/sample validation | ⑦ Special roundtable |

## Models you can touch

| Step | Model | What you see |
|---|---|---|
| ① | Null-world simulator | 1,000 experiments in a world with effect 0 → \|t\| ≥ 2.28 비율이 p(0.029)로 수렴 |
| ② | p-value distribution model | With zero effect, p spreads evenly and 5% rings falsely (α) |
| ③ | Grid of 1,000 studies | With base rate 10% and power 80%, 36% of 'significant' results are false |
| ④ | Power model | Even with a real effect, at 10 pots per group about 81% are missed |
| ⑤ | Effect and sample separation model | With 10,000 pots, even a 1.25 mm difference gives p = 0.0004 / comparing 0.049 and 0.051 |
| ⑥ | Replicate button · twenty darts | Replication probability of p = 0.03 is about 58% / at least one significant in 20 measurements 64% |
| ⑦ | Test set reuse model | Of 20 models with 70% skill, the top one appeared at 76%, then fell to 70% on a new test set |
| Showdown | Of 100 "significant" results, how many are real? | With base rate 10%, 64% (Fruit Fly); at 50%, 94% (AbaBot) → **C conditional** |

At the end there is an **interpretation workbench** (10 statements, true/false), a 16-question quiz, a knowledge index (71 nodes, 73 relations), and an ontology & bibliography package (ZIP).

## Rules for reading the numbers

- All simulation figures on screen are **illustrative models with fixed seeds**, not real measurements. Each canvas carries a stamp to that effect.
- The average difference, standard deviation, and pot counts for fertilizer experiments A and B are example values; t, p, and intervals were calculated from them (t = 2.277, p = 0.0285 / t = 1.252, p = 0.227).
- Literature figures (for example, reproducibility project 97% → 36%, ImageNet drop of 11–14 points on a new test set) carry footnote numbers and sources in the footer.
- The materials in this repository are for educational use.

## Files

| Files | Content |
|---|---|
| `index.html` | Body (build output, single HTML, one external request for a font) |
| `src/parts/` | Body fragments (header, Acts 1–3, stages ①–⑦, showdown, summary, data, shared module, panels) |
| `src/gen_data.py` | Generation of knowledge index, JSON-LD, bibliography (CSL), and page metadata |
| `src/build.py` | Assembly — a single `python3 src/build.py` rebuilds `index.html` |
| `src/sprites/pack96.js` | 51 expressions extracted from the character pack (96px, 204.5 KB) |
| `COVER_pv.md` | Cover instruction for the post (Korean instructions + English prompt + update procedure) |
| `IMG_pv.md` | Image production spec (cover, outro, thumbnail) |
| `assets/img/` | Cover, outro, thumbnail, and share preview images |
| `cover_manifest.json` | Cover and scene art, ontology, translation language status |
| `docs/REVIEW_pv.md` | Review log and self-scoring of teaching method |

## Figure

| Files | Size | Original grid → enlarged |
|---|---|---|
| `assets/img/cover_pv.webp` | 1920×1080 | 480×270 → ×4 (NEAREST, lossless WebP) |
| `assets/img/sc_pv_outro.webp` | 1200×800 | 300×200 → ×4 |
| `assets/img/cover_pv_thumb.webp` | 810×540 | Center of cover 405×270 → ×2 |
| `assets/img/cover_pv_og.webp` | 960×504 | Cover 480×252 → ×2 (share preview) |

16-bit RPG pixel art, produced with Genspark. Prompts are in `COVER_pv.md` and `IMG_pv.md`.

## License

For documents and code, please contact the author. **The names, settings, and artwork of the characters (the Doctor, assistant Haru, Fruit Fly Researcher, AbaBot, Intern Sia, Intern Moa, Secret X1–X3) belong to the copyright holder, Ahn Sangsun, and may not be used without permission.**

As of 2026-11-24

---

<a id="zh"></a>

# 到底是对还是错？——每次都混淆的 p-value，一次弄懂

这是实验室解说仪表盘的**特别篇**。这是不依赖外部库的单一 HTML 文件，双击即可打开，在 GitHub Pages 上也可以直接用仓库地址打开。

文章 · 安相善（[简介](https://adminmrobo.github.io/who_am_i/who_am_i.html)） · M-Robo 公司 CEO

**直接查看：** https://adminmrobo.github.io/what_is_p_value_lab/index.zh.html

## 语言

本系列有韩语原版和 6 个外语版本。

- 选择方法：在页面顶部菜单的 🌐 语言选择框或右下角的 🌐 横幅中选择。所选语言会保存在浏览器中。
- 自动切换：首次进入韩语页面时，如果浏览器语言是受支持的语言，会切换到该语言版本。通过译文地址进入则直接打开。
- 在地址末尾加上 `?lang=en` 等即可直接以该语言打开。
- 语言版文件名的格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/what_is_p_value_lab/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/what_is_p_value_lab/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/what_is_p_value_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/what_is_p_value_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/what_is_p_value_lab/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/what_is_p_value_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/what_is_p_value_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 剧情

在实习生茉雅的花盆肥料实验中，得到了 **p = 0.03**。

- **第一幕 · 实习生组** — 实习生西娅、实习生茉雅、助手 Haru 读取结果，三人都读错了。
- **第二幕 · 未公开 X 组** — X1~X3 说“你们把我们当 NPC 无视吗”，冲去纠正，却以更有说服力的方式出错。
- **第三幕 · 平息** — 两组争执时，算盘宝（计算）、果蝇研究员（重现）、博士（整理）出面劝阻，并通过七步实验逐一核实。

| 人物 | 误解 | 纠正的步骤 |
|---|---|---|
| 实习生西娅 | p 是零假设为真的概率 | ① 零假设的世界 |
| 助手哈鲁 | α 5% 是结论出错的概率 | ② 5%警报 · ③ 1,000项研究 |
| 实习生茉雅 | 不显著就说明没有效果 | ④ 漏掉的效果 |
| 未公开 X1 | p 越小，效果越大 | ⑤ 效果大小与样本大小 |
| 未公开 X2 | 1 − p 就是重现概率 | ⑥ 重现按钮 |
| 未公开 X3 | 0.049 合格，测二十次总会有一个中 | ⑤ 门槛 · ⑥ 二十支飞镖 |
| 全部 | AI 的训练·测试验证与统计的总体·样本验证 | ⑦ 特别对谈 |

## 可直接操作的模型

| 步骤 | 模型 | 可见内容 |
|---|---|---|
| ① | 零假设世界模拟器 | 效应为0的世界里做1,000次实验 → \|t\| ≥ 2.28 비율이 p(0.029)로 수렴 |
| ② | p 值分布模型 | 效果为 0 时 p 均匀分散，5% 会错误拉响（α） |
| ③ | 1,000项研究方格 | 基础率 10%、检定力 80% 时，“显著”中有 36% 是假的 |
| ④ | 检定力模型 | 即使效果真实存在，每组 10 个花盆时约有 81% 被漏掉 |
| ⑤ | 效果·样本分离模型 | 每组10,000盆的话，1.25mm的差距也是p = 0.0004 / 对比0.049与0.051 |
| ⑥ | 重现按钮 · 二十支飞镖 | p = 0.03 的重现概率约 58% / 测量 20 次中至少一个显著 64% |
| ⑦ | 试卷复用模型 | 实力 70% 的 20 个模型中第 1 名在试卷上显示为 76%，在新试卷上变为 70% |
| 对决 | 100 个“显著”结果中，真实的有多少？ | 基础率 10% 时为 64%（果蝇），50% 时为 94%（算盘宝）→ **C 有条件** |

最后有**解读练习台**（10 句判断对错）、16 道测验题、知识索引（节点 71·关系 73）以及本体·文献包（ZIP）。

## 读数字的规则

- 画面中的模拟数值都是**固定随机种子的说明用模型**，并非实际测量值。每个画布都标有印章。
- 花盆实验 A·B 的平均差、标准差和花盆数为示例值，t、p、区间由这些值计算（t = 2.277，p = 0.0285 / t = 1.252，p = 0.227）。
- 文献数值（重现项目 97% → 36%，ImageNet 新试卷下降 11~14 个百分点等）附有脚注编号和页脚出处。
- 本仓库的资料仅供教学使用。

## 文件

| 文件 | 内容 |
|---|---|
| `index.html` | 正文（构建产物，单一 HTML，外部请求仅一个字体） |
| `src/parts/` | 正文片段（头部·第 1~3 幕·①~⑦步骤·对决·总结·数据·公共模块·面板） |
| `src/gen_data.py` | 生成知识索引·JSON-LD·参考文献（CSL）·页面元数据 |
| `src/build.py` | 组装 — 运行一次 `python3 src/build.py` 即可重新生成 `index.html` |
| `src/sprites/pack96.js` | 从角色包提取的 51 种表情（96px，204.5 KB） |
| `COVER_pv.md` | 文章封面指令（韩语指令 + 英文提示词 + 修改流程） |
| `IMG_pv.md` | 图像制作说明（封面·结尾·缩略图） |
| `assets/img/` | 封面·结尾·缩略图·分享预览图 |
| `cover_manifest.json` | 封面·场景图，本体，翻译语言现状 |
| `docs/REVIEW_pv.md` | 检查记录与教学方法自评 |

## 图

| 文件 | 尺寸 | 原始网格 → 放大 |
|---|---|---|
| `assets/img/cover_pv.webp` | 1920×1080 | 480×270 → ×4（NEAREST，无损 WebP） |
| `assets/img/sc_pv_outro.webp` | 1200×800 | 300×200 → ×4 |
| `assets/img/cover_pv_thumb.webp` | 810×540 | 封面中央 405×270 → ×2 |
| `assets/img/cover_pv_og.webp` | 960×504 | 封面 480×252 → ×2（分享预览） |

16 位 RPG 像素风，由 Genspark 制作。提示词见 `COVER_pv.md`、`IMG_pv.md`。

## 许可

文档与代码请咨询作者。**角色（博士、助手 Haru、果蝇研究员、算盘宝、实习生西娅、实习生茉雅、未公开 X1~X3）的名称、设定与画作的著作权归作者安相善所有，未经许可不得使用。**

截至 2026-11-24

---

<a id="ja"></a>

# 合っているのか、間違っているのか？ — いつも混乱する p-value を一度で理解する

研究室解説ダッシュボードの**特別編**です。外部ライブラリのない単一の HTML ファイルなので、ダブルクリックでそのまま開き、GitHub Pages ではリポジトリのアドレスからそのまま開けます。

文・Ahn Sangsun ([紹介](https://adminmrobo.github.io/who_am_i/who_am_i.html)) · (株)M-Robo 代表

**今すぐ見る:** https://adminmrobo.github.io/what_is_p_value_lab/index.ja.html

## 言語

このシリーズは韓国語の原本と外国語版 6 つで見られます。

- 選び方: 画面最上部のメニューの 🌐 言語選択ボックスか、右下の 🌐 バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え: 韓国語ページに初めて来たとき、ブラウザの言語が対応言語なら、その言語版へ移ります。翻訳版のアドレスから入った場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐ開きます。
- 言語版ファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | 今すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [今すぐ見る](https://adminmrobo.github.io/what_is_p_value_lab/index.html) |
| English | `index.en.html` | [今すぐ見る](https://adminmrobo.github.io/what_is_p_value_lab/index.en.html) |
| 中文 | `index.zh.html` | [今すぐ見る](https://adminmrobo.github.io/what_is_p_value_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [今すぐ見る](https://adminmrobo.github.io/what_is_p_value_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [今すぐ見る](https://adminmrobo.github.io/what_is_p_value_lab/index.uz.html) |
| Русский | `index.ru.html` | [今すぐ見る](https://adminmrobo.github.io/what_is_p_value_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [今すぐ見る](https://adminmrobo.github.io/what_is_p_value_lab/index.vi.html) |
<!-- /i18n:langtable -->

## あらすじ

インターンのモアが行った肥料と鉢の実験で **p = 0.03** が出ました。

- **第 1 幕 · インターン班** — インターンのシア、インターンのモア、助手のハルが結果を読み、三人とも誤って読みます。
- **第 2 幕 · 未公開 X 班** — X1〜X3 が「俺たちを NPC扱いするのか」と正しに出てきますが、もっともらしく間違えます。
- **第 3 幕 · 鎮静** — 二つの班が争うと、アバボット (計算)、フルーツ蠅の研究員 (再現)、博士 (整理) が止め、七段階の実験で一つずつ確かめます。

| 誰 | 誤解 | 正す段階 |
|---|---|---|
| インターンのシア | p は帰無仮説が正しい確率 | ① 帰無仮説の世界 |
| 助手のハル | α 5% は結論が誤る確率 | ② 5%の警報 · ③ 研究1,000本 |
| インターンのモア | 有意でなければ効果はない | ④ 捉えられなかった効果 |
| 未公開 X1 | pが小さいほど効果が大きい | ⑤ 効果の大きさと標本の大きさ |
| 未公開 X2 | 1 − p は再現確率 | ⑥ 再現ボタン |
| 未公開 X3 | 0.049は合格、二十個測れば一つは引っかかる | ⑤ 境界線 · ⑥ ダーツ二十本 |
| すべて | AI の学習・テストの検証と統計の母集団・標本の検証 | ⑦ 特別対談 |

## 直接触れるモデル

| 段階 | モデル | 見えるもの |
|---|---|---|
| ① | 帰無仮説の世界シミュレーター | 効果0の世界で実験1,000回 → \|t\| ≥ 2.28 비율이 p(0.029)로 수렴 |
| ② | p 値の分布モデル | 効果 0 なら p は一様に散らばり、5% が誤って鳴る (α) |
| ③ | 研究1,000本のグリッド | 基礎率 10%・検出力 80% なら「有意」の 36% が偽 |
| ④ | 検出力モデル | 効果が本当にあっても鉢 10 個ずつなら約 81% を見逃す |
| ⑤ | 効果・標本分離モデル | 鉢植え10,000個なら、1.25mmの差でもp = 0.0004 / 0.049と0.051の比較 |
| ⑥ | 再現ボタン · ダーツ二十本 | p = 0.03 の再現確率 約 58% / 測定 20 個のうち一つ以上有意 64% |
| ⑦ | 試験紙の再利用モデル | 実力 70% のモデル 20 個中の 1 位が 76% に見え、新しい試験紙で 70% に |
| 対決 | 「有意」な結果 100 個のうち本物は？ | 基礎率 10% なら 64% (フルーツ蠅)、50% なら 94% (アバボット) → **C 条件付き** |

最後に**解釈の練習帳** (文 10 個の ○×)、確認クイズ 16 問、知識索引 (点 71・関係 73)、オントロジー・書誌パッケージ (ZIP) があります。

## 数字の読み方のルール

- 画面のシミュレーション数値はすべて**シードを固定した説明用のモデル**で、実際の測定値ではありません。キャンバスごとにスタンプが付いています。
- 鉢実験 A・B の平均の差・標準偏差・鉢の数は例示値で、t・p・区間はその値から計算しました (t = 2.277, p = 0.0285 / t = 1.252, p = 0.227)。
- 文献の数値 (再現プロジェクト 97% → 36%、ImageNet の新しいテストで 11〜14%p 低下 など) には脚注番号と末尾の出典が付いています。
- このリポジトリの資料は教育用です。

## ファイル

| ファイル | 内容 |
|---|---|
| `index.html` | 本文 (ビルド結果、単一 HTML、外部リクエストはフォント一つ) |
| `src/parts/` | 本文の断片 (頭・1〜3 幕・①〜⑦段階・対決・整理・データ・共通モジュール・パネル) |
| `src/gen_data.py` | 知識索引・JSON-LD・参考文献 (CSL)・ページメタの生成 |
| `src/build.py` | 組み立て — `python3 src/build.py` を一度実行すると `index.html` が作り直されます |
| `src/sprites/pack96.js` | キャラクターパックから切り出した表情 51 種 (96px, 204.5 KB) |
| `COVER_pv.md` | 記事の表紙の指示文 (韓国語の指示 + 英語のプロンプト + 反映手順) |
| `IMG_pv.md` | 画像制作の仕様書 (表紙・アウトロ・サムネイル) |
| `assets/img/` | 表紙・アウトロ・サムネイル・共有プレビューの絵 |
| `cover_manifest.json` | 表紙・場面の絵、オントロジー、翻訳言語の状況 |
| `docs/REVIEW_pv.md` | 点検の記録と教授法の自己採点 |

## 図

| ファイル | 大きさ | 元の格子 → 拡大 |
|---|---|---|
| `assets/img/cover_pv.webp` | 1920×1080 | 480×270 → ×4 (NEAREST, 無損失 WebP) |
| `assets/img/sc_pv_outro.webp` | 1200×800 | 300×200 → ×4 |
| `assets/img/cover_pv_thumb.webp` | 810×540 | 表紙の中央 405×270 → ×2 |
| `assets/img/cover_pv_og.webp` | 960×504 | 表紙 480×252 → ×2 (共有プレビュー) |

16 ビット RPG ドット絵、Genspark で制作。プロンプトは `COVER_pv.md`、`IMG_pv.md` にあります。

## ライセンス

文書とコードは著者にお問い合わせください。**キャラクター (博士・助手のハル・フルーツ蠅の研究員・アバボット・インターンのシア・インターンのモア・未公開 X1〜X3) の名前・設定・絵は著作権者の Ahn Sangsun に帰属し、許可なく使用することはできません。**

基準時点 2026-11-24

---

<a id="uz"></a>

# Bu haqiqatmi yoki yo‘qmi? — har safar chalkashadigan p-value ni bir marta tushunish

Tadqiqot laboratoriyasi tushuntirish dashbordining **maxsus sonidir**. Tashqi kutubxonasiz yagona HTML fayl, shuning uchun ikki marta bosish bilan ochiladi, GitHub Pages da esa repozitoriy manzili orqali ochiladi.

Matn · Ahn Sangsun ([tanishtiruv](https://adminmrobo.github.io/who_am_i/who_am_i.html)) · (MChJ) M-Robo rahbari

**To‘g‘ridan-to‘g‘ri ochish:** https://adminmrobo.github.io/what_is_p_value_lab/index.uz.html

## Til

Bu seriya koreys asl nusxasi va 6 ta chet el tilidagi nashri bilan o‘qiladi.

- Tanlash: yuqori menyudagi 🌐 til tanlash kutisi yoki pastki o‘ng burchakdagi 🌐 banner orqali. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik o‘tish: koreyscha sahifaga birinchi marta kirilganda, brauzer tili qo‘llab-quvvatlansa, o‘sha tildagi nashrga o‘tiladi. Tarjima manzili bilan kirilsa, o‘sha holatda ochiladi.
- Manzil oxiriga `?lang=en` kabi qo‘shsangiz, o‘sha tilda to‘g‘ridan-to‘g‘ri ochiladi.
- Tildagi fayl nomi `nom.tilkodi.html` ko‘rinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | To‘g‘ridan-to‘g‘ri ochish |
|---|---|---|
| 한국어 | `index.html` | [To‘g‘ridan-to‘g‘ri ochish](https://adminmrobo.github.io/what_is_p_value_lab/index.html) |
| English | `index.en.html` | [To‘g‘ridan-to‘g‘ri ochish](https://adminmrobo.github.io/what_is_p_value_lab/index.en.html) |
| 中文 | `index.zh.html` | [To‘g‘ridan-to‘g‘ri ochish](https://adminmrobo.github.io/what_is_p_value_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [To‘g‘ridan-to‘g‘ri ochish](https://adminmrobo.github.io/what_is_p_value_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [To‘g‘ridan-to‘g‘ri ochish](https://adminmrobo.github.io/what_is_p_value_lab/index.uz.html) |
| Русский | `index.ru.html` | [To‘g‘ridan-to‘g‘ri ochish](https://adminmrobo.github.io/what_is_p_value_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [To‘g‘ridan-to‘g‘ri ochish](https://adminmrobo.github.io/what_is_p_value_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Syujet

Stajyor Moaning o‘g‘it tajribasida **p = 0.03** chiqdi.

- **1-pardа · Stajyorlar jamoasi** — stajyor Sia, stajyor Moa va yordamchi Haru natijani o‘qiydi va uchalasi ham noto‘g‘ri o‘qiydi.
- **2-pardа · Oshkor etilmagan X jamoasi** — X1–X3 “bizni NPC deb mensimaysizmi?” deb tuzatishga chiqadi, lekin yanada ishonarli xato qiladi.
- **3-pardа · Tinchlanish** — ikki tomon tortishganda, hisobchi bot (hisob), meva pashshasi tadqiqotchisi (takror) va doktor (xulosa) ajratadi va yetti bosqichli tajriba bilan birma-bir tekshiriladi.

| Kim | Xato | Tuzatish bosqichi |
|---|---|---|
| Stajyor Sia | p — nol gipoteza to‘g‘ri bo‘lish ehtimoli | ① nol gipotezaning dunyosi |
| Yordamchi Haru | α 5% — xulosa xato bo‘lish ehtimoli | ② 5% signal · ③ 1,000 ta tadqiqot |
| Stajyor Moa | Ahamiyatsiz bo‘lsa, effekt yo‘q | ④ o‘tkazib yuborilgan effekt |
| Maxfiy X1 | p qancha kichik boʻlsa, effekt shuncha katta | ⑤ effekt kattaligi va namuna hajmi |
| Maxfiy X2 | 1 − p — takror topilish ehtimoli | ⑥ takrorlash tugmasi |
| Maxfiy X3 | 0.049 o‘tdi, yigirmata o‘lchovda bittasi ilinadi | ⑤ chegara · ⑥ yigirma o‘q |
| Ikkalasi uchun umumiy | AI da o‘qitish–test tekshiruvi va statistikada populyatsiya–namuna tekshiruvi | ⑦ maxsus suhbat |

## Qo‘lda sinaladigan modellar

| Bosqich | Model | Ko‘rinadigan narsa |
|---|---|---|
| ① | Nol gipoteza dunyosi simulyatori | Ta’siri 0 bo‘lgan dunyoda 1,000 tajriba → \|t\| ≥ 2.28 비율이 p(0.029)로 수렴 |
| ② | p-qiymat taqsimoti modeli | effekt 0 bo‘lsa p teng taqsimlanadi va 5% noto‘g‘ri chalinadi (α) |
| ③ | 1,000 tadqiqot to‘ri | asos stavka 10%, quvvat 80% bo‘lsa, “ahamiyatli”larning 36% i soxta |
| ④ | quvvat modeli | effekt haqiqatan bor bo‘lsa ham, gullar 10 tadan bo‘lsa, taxminan 81% o‘tkazib yuboriladi |
| ⑤ | effekt va namuna ajratilgan model | 10,000 ta gulli idishda 1.25 mm farq ham p = 0.0004 / 0.049 va 0.051 solishtirish |
| ⑥ | takrorlash tugmasi · yigirma o‘q | p = 0.03 ning takror topilishi taxminan 58% / 20 o‘lchovda kamida bittasi ahamiyatli 64% |
| ⑦ | test varag‘ini qayta ishlatish modeli | mahorati 70% bo‘lgan 20 modeldan 1-o‘rin 76% ko‘rindi, yangi varaqda esa 70% chiqdi |
| Bellashuv | “Ahamiyatli” natijalarning 100 tasidan haqiqiysi qaysi? | asos stavka 10% bo‘lsa 64% (fizika), 50% bo‘lsa 94% (hisobchi) → **C shartli** |

Oxirida **talqin mashqlari** (10 ta gap, to‘g‘ri/noto‘g‘ri), 16 savollik test, bilimlar indeksi (nuqta 71, bog‘liqlik 73) va ontologiya va bibliografiya to‘plami (ZIP) bor.

## Raqamlarni o‘qish qoidasi

- Ekrandagi simulyatsiya raqamlarining hammasi **tohmi o‘zgarmas, tushuntirish uchun model**, haqiqiy o‘lchov qiymatlari emas. Har bir rasmda belgi bor.
- Gul tajribasi A va B ning o‘rtacha farqi, standart og‘ish va gullar soni misol qiymatlari, t, p va intervallar shu qiymatlardan hisoblangan (t = 2.277, p = 0.0285 / t = 1.252, p = 0.227).
- Adabiy raqamlar (takrorlash loyihasi 97% → 36%, ImageNet yangi test varag‘ida 11–14 foizpunkt pasayish va h.k.) izoh raqami va pastki manba bilan keltirilgan.
- Bu repozitoriydagi materiallar o‘quv maqsadida.

## Fayllar

| Fayllar | Mazmun |
|---|---|
| `index.html` | Asosiy matn (build natijasi, yagona HTML, tashqi so‘rov — bitta shrift) |
| `src/parts/` | Asosiy matn bo‘laklari (sarlavha, 1–3 pardalar, ①–⑦ bosqichlar, bellashuv, xulosa, ma’lumot, umumiy modul, panellar) |
| `src/gen_data.py` | Bilimlar indeksi · JSON-LD · adabiyotlar ro‘yxati (CSL) · sahifa meta yaratish |
| `src/build.py` | Yig‘ish — `python3 src/build.py` bir marta ishlatilsa, `index.html` qayta yaratiladi |
| `src/sprites/pack96.js` | Personaj paketidan olingan 51 ta ifoda (96px, 204.5 KB) |
| `COVER_pv.md` | Maqola muqovasi uchun ko‘rsatma (koreyscha ko‘rsatma + ingliz tilidagi prompt + qo‘llash tartibi) |
| `IMG_pv.md` | Tasvir ishlab chiqarish spetsifikatsiyasi (muqova, xotima, eskiz) |
| `assets/img/` | Muqova, xotima, eskiz va ulashish oldindan ko‘rinish rasmlari |
| `cover_manifest.json` | Muqova va sahna rasmlari, ontologiya, tarjima tillari holati |
| `docs/REVIEW_pv.md` | Tekshiruv yozuvlari va pedagogik o‘z-o‘zini baholash |

## Rasm

| Fayllar | Kattalik | Asl panjara → kattalashtirish |
|---|---|---|
| `assets/img/cover_pv.webp` | 1920×1080 | 480×270 → ×4 (NEAREST, yo‘qotishsiz WebP) |
| `assets/img/sc_pv_outro.webp` | 1200×800 | 300×200 → ×4 |
| `assets/img/cover_pv_thumb.webp` | 810×540 | Muqova markazi 405×270 → ×2 |
| `assets/img/cover_pv_og.webp` | 960×504 | Muqova 480×252 → ×2 (ulashish oldindan ko‘rinishi) |

16-bit RPG piksel san’ati, Genspark yordamida yaratilgan. Promptlar `COVER_pv.md` va `IMG_pv.md` da.

## Litsenziya

Hujjat va kod uchun muallifga murojaat qiling. **Personajlarning (doktor, yordamchi Haru, meva pashshasi tadqiqotchisi, hisobchi bot, stajyor Sia, stajyor Moa, oshkor etilmagan X1–X3) ismi, sozlamasi va rasmlari muallif Ahn Sangsun huquqiga ega va ruxsatsiz foydalanib bo‘lmaydi.**

Asos sana 2026-11-24

---

<a id="ru"></a>

# Верно или неверно? — p-value, которое всегда путает, разобранное за один раз

Специальный выпуск лабораторного обзора. Это один HTML-файл без внешних библиотек: открывается двойным щелчком и работает на GitHub Pages по адресу репозитория.

Автор: Ан Сансун ([о себе](https://adminmrobo.github.io/who_am_i/who_am_i.html)) · генеральный директор M-Robo

**Открыть сразу:** https://adminmrobo.github.io/what_is_p_value_lab/index.ru.html

## Язык

Этот цикл доступен на корейском оригинале и на шести переводах.

- Выбор: в верхнем меню выберите поле 🌐 или баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автопереход: при первом открытии корейской страницы, если язык браузера поддерживается, открывается перевод на этот язык. Если вы зашли по адресу перевода, он откроется как есть.
- Добавьте в конец адреса `?lang=en` (или другой код), чтобы открыть сразу на нужном языке.
- Файлы переводов называются `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/what_is_p_value_lab/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/what_is_p_value_lab/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/what_is_p_value_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/what_is_p_value_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/what_is_p_value_lab/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/what_is_p_value_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/what_is_p_value_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Сюжет

В эксперименте стажёра Моа с удобрением для горшков получилось **p = 0,03**.

- **Акт 1 · команда стажёров** — стажёрка Сия, стажёрка Моа и ассистент Хару читают результат и все трое читают его неправильно.
- **Акт 2 · команда X (Секрет)** — X1–X3 считают, что над ними насмехаются, и выходят поправить, но ошибаются ещё убедительнее.
- **Акт 3 · успокоение** — когда две команды спорят, АбаБот (расчёты), Исследователь-дрозофила (воспроизведение) и Доктор (итог) их останавливают, и семь шагов экспериментов проверяют всё по очереди.

| Кто | Заблуждение | Шаг исправления |
|---|---|---|
| Стажёрка Сия | p — вероятность, что нулевая гипотеза верна | ① Мир нулевой гипотезы |
| Ассистент Хару | α 5% — вероятность ошибиться в выводе | ② Тревога при 5% · ③ 1000 исследований |
| Стажёрка Моа | Не значимо — значит, эффекта нет | ④ Пропущенный эффект |
| Секрет X1 | Чем меньше p, тем больше эффект | ⑤ Величина эффекта и размер выборки |
| Секрет X2 | 1 − p — вероятность повторения | ⑥ Кнопка повтора |
| Секрет X3 | 0.049 — зачёт, двадцать признаков — один обязательно «сработает» | ⑤ Порог · ⑥ Двадцать дротиков |
| Общее | Проверка ИИ на обучении и тесте и проверка статистики на генеральной совокупности и выборке | ⑦ Особая беседа |

## Модели, которыми можно управлять

| Шаг | Модель | Что видно |
|---|---|---|
| ① | Симулятор мира нулевой гипотезы | 1000 экспериментов в мире с нулевым эффектом → \|t\| ≥ 2.28 비율이 p(0.029)로 수렴 |
| ② | Модель распределения p-значений | При эффекте 0 p равномерно разбросано, и 5% срабатывают ложно (α) |
| ③ | Решётка из 1000 исследований | При базовой доле 10% и мощности 80% 36% «значимых» — ложные |
| ④ | Модель мощности | Даже при настоящем эффекте с 10 горшками на группу пропускается около 81% |
| ⑤ | Модель с разделением эффекта и выборки | При 10 000 горшков даже разница в 1,25 мм даёт p = 0.0004 / Сравнение 0.049 и 0.051 |
| ⑥ | Кнопка повтора · двадцать дротиков | p = 0,03 — вероятность повтора около 58% / хотя бы один значимый из 20 замеров 64% |
| ⑦ | Модель повторного использования теста | Лучший из 20 моделей с истинными способностями 70% показал 76%, а на новой контрольной — 70% |
| Поединок | Из 100 «значимых» результатов сколько настоящих? | При базовой доле 10% — 64% (дрозофила), при 50% — 94% (АбаБот) → **C условно** |

В конце — **рабочая тетрадь по интерпретации** (10 утверждений верно/неверно), 16 вопросов для проверки, указатель знаний (точки 71, связи 73) и пакет онтологии и библиографии (ZIP).

## Правила чтения цифр

- Цифры симуляций на экране — **пояснительная модель с фиксированным seed**, а не реальные измерения. На каждом холсте есть отметка.
- Средняя разница, стандартное отклонение и число горшков в экспериментах A и B с горшками — примерные значения, а t, p и интервалы рассчитаны по ним (t = 2.277, p = 0.0285 / t = 1.252, p = 0.227).
- Литературные цифры (проект воспроизводимости 97% → 36%, падение на новой контрольной ImageNet на 11–14 п.п. и др.) сопровождаются номерами сносок и источниками внизу страницы.
- Материалы этого репозитория предназначены для обучения.

## Файлы

| Файлы | Содержание |
|---|---|
| `index.html` | Текст (результат сборки, один HTML, внешний запрос только для шрифта) |
| `src/parts/` | Фрагменты текста (шапка · акты 1–3 · шаги ①–⑦ · поединок · итог · данные · общие модули · панели) |
| `src/gen_data.py` | Генерация указателя знаний · JSON-LD · списка литературы (CSL) · метаданных страницы |
| `src/build.py` | Сборка — одна команда `python3 src/build.py` пересоздаёт `index.html` |
| `src/sprites/pack96.js` | 51 выражение персонажей, вырезанное из пакета (96px, 204,5 КБ) |
| `COVER_pv.md` | Инструкция для обложки статьи (русская инструкция + английский промпт + порядок внесения изменений) |
| `IMG_pv.md` | Спецификация для изображений (обложка, финал, миниатюра) |
| `assets/img/` | Картинки обложки, финала, миниатюры и превью для шаринга |
| `cover_manifest.json` | Обложка, сценовые картинки, онтология, статус языков перевода |
| `docs/REVIEW_pv.md` | Журнал проверок и самооценка методики преподавания |

## Рисунок

| Файлы | Размер | Исходная сетка → увеличение |
|---|---|---|
| `assets/img/cover_pv.webp` | 1920×1080 | 480×270 → ×4 (NEAREST, WebP без потерь) |
| `assets/img/sc_pv_outro.webp` | 1200×800 | 300×200 → ×4 |
| `assets/img/cover_pv_thumb.webp` | 810×540 | Центр обложки 405×270 → ×2 |
| `assets/img/cover_pv_og.webp` | 960×504 | Обложка 480×252 → ×2 (превью для шаринга) |

Пиксель-арт в стиле 16-битной RPG, создан в Genspark. Промпты — в `COVER_pv.md` и `IMG_pv.md`.

## Лицензия

По документам и коду обращайтесь к автору. **Имена, описания и изображения персонажей (Доктор, ассистент Хару, Исследователь-дрозофила, АбаБот, стажёрка Сия, стажёрка Моа, Секрет X1–X3) принадлежат правообладателю Ан Сансуну и не могут использоваться без разрешения.**

Дата среза 2026-11-24

---

<a id="vi"></a>

# Đúng hay sai? — Giải thích p-value một lần cho rõ, dù bạn đã nhầm nó nhiều lần

Đây là **bản đặc biệt** của dashboard giải thích Phòng thí nghiệm. Là một tệp HTML đơn không cần thư viện ngoài, nên mở bằng cách nhấp đúp và trên GitHub Pages có thể mở bằng đường dẫn kho lưu trữ.

Bài viết · Ahn Sangsun ([Giới thiệu](https://adminmrobo.github.io/who_am_i/who_am_i.html)) · Giám đốc điều hành M-Robo

**Xem ngay:** https://adminmrobo.github.io/what_is_p_value_lab/index.vi.html

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và 6 bản dịch.

- Cách chọn: chọn ở hộp 🌐 Ngôn ngữ trên menu cùng đầu trang hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn được trình duyệt ghi nhớ.
- Tự động chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt được hỗ trợ thì chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay bằng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mã-ngôn-ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/what_is_p_value_lab/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/what_is_p_value_lab/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/what_is_p_value_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/what_is_p_value_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/what_is_p_value_lab/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/what_is_p_value_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/what_is_p_value_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Tóm tắt nội dung

Trong thí nghiệm phân bón chậu của thực tập sinh Moa, đã có **p = 0,03**.

- **Hồi 1 · Nhóm thực tập** — Thực tập sinh Sia, thực tập sinh Moa và trợ lý Haru đọc kết quả và cả ba đều đọc sai.
- **Hồi 2 · Nhóm X bí mật** — X1~X3 kéo đến đính chính vì "coi chúng tôi là NPC à?", nhưng lại sai một cách thuyết phục hơn.
- **Hồi 3 · Hạ nhiệt** — Khi hai bên cãi nhau, AbaBot (tính toán), Nhà nghiên cứu Ruồi giấm (tái lập) và Tiến sĩ (tổng kết) can ngăn, rồi bảy bước thí nghiệm kiểm chứng từng điểm.

| Ai | Hiểu lầm | Bước đính chính |
|---|---|---|
| Thực tập sinh Sia | p là xác suất giả thuyết vô hiệu đúng | ① Thế giới của giả thuyết vô hiệu |
| Trợ lý Haru | α 5% là xác suất kết luận sai | ② Báo động 5% · ③ 1.000 nghiên cứu |
| Thực tập sinh Moa | Không có ý nghĩa thì không có hiệu ứng | ④ Hiệu ứng bị bỏsót |
| X1 chưa công bố | p càng nhỏ thì hiệu ứng càng lớn | ⑤ Kích thước hiệu ứng và cỡ mẫu |
| X2 chưa công bố | 1 − p là xác suất tái lập | ⑥ Nút tái lập |
| X3 chưa công bố | 0.049 là đậu, đo hai mươi cái thì sẽ vướng một cái | ⑤ Ngưỡng · ⑥ Hai mươi lần ném phi tiêu |
| Tất cả | Kiểm chứng huấn luyện–kiểm tra của AI và kiểm định tổng thể–mẫu của thống kê | ⑦ Đối thoại đặc biệt |

## Mô hình để tự thao tác

| Bước | Mô hình | Thứ hiển thị |
|---|---|---|
| ① | Bộ mô phỏng thế giới giả thuyết vô hiệu | Thí nghiệm 1.000 lần trong thế giới hiệu ứng 0 → \|t\| ≥ 2.28 비율이 p(0.029)로 수렴 |
| ② | Mô hình phân bố p-value | Khi hiệu ứng là 0, p phân tán đều và 5% báo động sai (α) |
| ③ | Lưới 1.000 nghiên cứu | Tỉ lệ nền 10%, power 80% thì 36% kết quả "có ý nghĩa" là giả |
| ④ | Mô hình power | Dù hiệu ứng thật tồn tại, với 10 chậu mỗi nhóm thì bỏ sót khoảng 81% |
| ⑤ | Mô hình tách hiệu ứng và cỡ mẫu | Với 10.000 chậu, chênh lệch 1.25 mm cũng cho p = 0.0004 / so sánh 0.049 và 0.051 |
| ⑥ | Nút tái lập · hai mươi lần ném phi tiêu | Xác suất tái lập của p = 0,03 khoảng 58% / có ít nhất một kết quả có ý nghĩa trong 20 phép đo là 64% |
| ⑦ | Mô hình tái dùng đề thi | Hạng nhất trong 20 mô hình có năng lực 70% hiện 76%, rồi trên đề mới còn 70% |
| Đối đầu | Trong 100 kết quả "có ý nghĩa", bao nhiêu là thật? | Tỉ lệ nền 10% thì 64% (Ruồi giấm), 50% thì 94% (AbaBot) → **C có điều kiện** |

Cuối cùng có **Sổ tay diễn giải** (10 câu Đúng/Sai), 16 câu quiz kiểm tra, chỉ mục tri thức (71 điểm, 73 quan hệ) và gói bản thể học–thư mục (ZIP).

## Quy tắc đọc số liệu

- Mọi số liệu mô phỏng trên màn hình đều là **mô hình minh họa với hạt giống cố định**, không phải số đo thực. Mỗi khung hình có dấu xác nhận.
- Chênh lệch trung bình, độ lệch chuẩn và số chậu của thí nghiệm chậu cây A·B là giá trị ví dụ, còn t·p·khoảng được tính từ các giá trị đó (t = 2.277, p = 0.0285 / t = 1.252, p = 0.227).
- Số liệu văn liệu (tái lập 97% → 36%, ImageNet giảm 11~14%p trên đề mới, v.v.) có số chú thích và nguồn ở chân trang.
- Tài liệu trong kho này chỉ dành cho mục đích giáo dục.

## Tệp

| Tệp | Nội dung |
|---|---|
| `index.html` | Nội dung (kết quả build, một HTML đơn, chỉ một yêu cầu ngoài là phông chữ) |
| `src/parts/` | Các đoạn nội dung (đầu trang, Hồi 1–3, bước ①~⑦, đối đầu, tổng kết, dữ liệu, mô-đun dùng chung, bảng điều khiển) |
| `src/gen_data.py` | Tạo chỉ mục tri thức·JSON-LD·tài liệu tham khảo (CSL)·siêu dữ liệu trang |
| `src/build.py` | Lắp ráp — chỉ cần `python3 src/build.py` một lần là `index.html` được tạo lại |
| `src/sprites/pack96.js` | 51 biểu cảm lấy từ bộ nhân vật (96px, 204,5 KB) |
| `COVER_pv.md` | Chỉ dẫn ảnh bìa bài viết (chỉ dẫn tiếng Hàn + prompt tiếng Anh + quy trình phản hồi) |
| `IMG_pv.md` | Bản đặc tả sản xuất hình ảnh (bìa, phần kết, thumbnail) |
| `assets/img/` | Hình bìa, kết, thumbnail, ảnh xem trước chia sẻ |
| `cover_manifest.json` | Hình bìa và hình cảnh, bản thể học, tình trạng ngôn ngữ dịch |
| `docs/REVIEW_pv.md` | Ghi chép kiểm tra và tự chấm phương pháp giảng dạy |

## Hình

| Tệp | Kích thước | Lưới gốc → phóng to |
|---|---|---|
| `assets/img/cover_pv.webp` | 1920×1080 | 480×270 → ×4 (NEAREST, WebP không mất dữ liệu) |
| `assets/img/sc_pv_outro.webp` | 1200×800 | 300×200 → ×4 |
| `assets/img/cover_pv_thumb.webp` | 810×540 | Giữa ảnh bìa 405×270 → ×2 |
| `assets/img/cover_pv_og.webp` | 960×504 | Ảnh bìa 480×252 → ×2 (xem trước chia sẻ) |

Pixel art RPG 16-bit, sản xuất bằng Genspark. Prompt nằm trong `COVER_pv.md`, `IMG_pv.md`.

## Giấy phép

Vui lòng liên hệ tác giả về tài liệu và mã nguồn. **Tên, thiết lập và hình vẽ của nhân vật (Tiến sĩ, trợ lý Haru, Nhà nghiên cứu Ruồi giấm, AbaBot, thực tập sinh Sia, thực tập sinh Moa, X1~X3 bí mật) thuộc về tác giả Ahn Sangsun và không được sử dụng khi chưa được phép.**

Thời điểm tham chiếu 2026-11-24

---

<a id="ja"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# 合っているのか、間違っているのか？ — いつも混乱する p-value を一度で理解する

研究室解説ダッシュボードの**特別編**です。外部ライブラリのない単一の HTML ファイルなので、ダブルクリックでそのまま開き、GitHub Pages ではリポジトリのアドレスからそのまま開けます。

文・Ahn Sangsun ([紹介](https://adminmrobo.github.io/who_am_i/who_am_i.html)) · (株)M-Robo 代表

**今すぐ見る:** https://adminmrobo.github.io/what_is_p_value_lab/index.ja.html

## 言語

このシリーズは韓国語の原本と外国語版 6 つで見られます。

- 選び方: 画面最上部のメニューの 🌐 言語選択ボックスか、右下の 🌐 バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え: 韓国語ページに初めて来たとき、ブラウザの言語が対応言語なら、その言語版へ移ります。翻訳版のアドレスから入った場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐ開きます。
- 言語版ファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | 今すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [今すぐ見る](https://adminmrobo.github.io/what_is_p_value_lab/index.html) |
| English | `index.en.html` | [今すぐ見る](https://adminmrobo.github.io/what_is_p_value_lab/index.en.html) |
| 中文 | `index.zh.html` | [今すぐ見る](https://adminmrobo.github.io/what_is_p_value_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [今すぐ見る](https://adminmrobo.github.io/what_is_p_value_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [今すぐ見る](https://adminmrobo.github.io/what_is_p_value_lab/index.uz.html) |
| Русский | `index.ru.html` | [今すぐ見る](https://adminmrobo.github.io/what_is_p_value_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [今すぐ見る](https://adminmrobo.github.io/what_is_p_value_lab/index.vi.html) |
<!-- /i18n:langtable -->

## あらすじ

インターンのモアが行った肥料と鉢の実験で **p = 0.03** が出ました。

- **第 1 幕 · インターン班** — インターンのシア、インターンのモア、助手のハルが結果を読み、三人とも誤って読みます。
- **第 2 幕 · 未公開 X 班** — X1〜X3 が「俺たちを NPC扱いするのか」と正しに出てきますが、もっともらしく間違えます。
- **第 3 幕 · 鎮静** — 二つの班が争うと、アバボット (計算)、フルーツ蠅の研究員 (再現)、博士 (整理) が止め、七段階の実験で一つずつ確かめます。

| 誰 | 誤解 | 正す段階 |
|---|---|---|
| インターンのシア | p は帰無仮説が正しい確率 | ① 帰無仮説の世界 |
| 助手のハル | α 5% は結論が誤る確率 | ② 5%の警報 · ③ 研究1,000本 |
| インターンのモア | 有意でなければ効果はない | ④ 捉えられなかった効果 |
| 未公開 X1 | pが小さいほど効果が大きい | ⑤ 効果の大きさと標本の大きさ |
| 未公開 X2 | 1 − p は再現確率 | ⑥ 再現ボタン |
| 未公開 X3 | 0.049は合格、二十個測れば一つは引っかかる | ⑤ 境界線 · ⑥ ダーツ二十本 |
| すべて | AI の学習・テストの検証と統計の母集団・標本の検証 | ⑦ 特別対談 |

## 直接触れるモデル

| 段階 | モデル | 見えるもの |
|---|---|---|
| ① | 帰無仮説の世界シミュレーター | 効果0の世界で実験1,000回 → \|t\| ≥ 2.28 비율이 p(0.029)로 수렴 |
| ② | p 値の分布モデル | 効果 0 なら p は一様に散らばり、5% が誤って鳴る (α) |
| ③ | 研究1,000本のグリッド | 基礎率 10%・検出力 80% なら「有意」の 36% が偽 |
| ④ | 検出力モデル | 効果が本当にあっても鉢 10 個ずつなら約 81% を見逃す |
| ⑤ | 効果・標本分離モデル | 鉢植え10,000個なら、1.25mmの差でもp = 0.0004 / 0.049と0.051の比較 |
| ⑥ | 再現ボタン · ダーツ二十本 | p = 0.03 の再現確率 約 58% / 測定 20 個のうち一つ以上有意 64% |
| ⑦ | 試験紙の再利用モデル | 実力 70% のモデル 20 個中の 1 位が 76% に見え、新しい試験紙で 70% に |
| 対決 | 「有意」な結果 100 個のうち本物は？ | 基礎率 10% なら 64% (フルーツ蠅)、50% なら 94% (アバボット) → **C 条件付き** |

最後に**解釈の練習帳** (文 10 個の ○×)、確認クイズ 16 問、知識索引 (点 71・関係 73)、オントロジー・書誌パッケージ (ZIP) があります。

## 数字の読み方のルール

- 画面のシミュレーション数値はすべて**シードを固定した説明用のモデル**で、実際の測定値ではありません。キャンバスごとにスタンプが付いています。
- 鉢実験 A・B の平均の差・標準偏差・鉢の数は例示値で、t・p・区間はその値から計算しました (t = 2.277, p = 0.0285 / t = 1.252, p = 0.227)。
- 文献の数値 (再現プロジェクト 97% → 36%、ImageNet の新しいテストで 11〜14%p 低下 など) には脚注番号と末尾の出典が付いています。
- このリポジトリの資料は教育用です。

## ファイル

| ファイル | 内容 |
|---|---|
| `index.html` | 本文 (ビルド結果、単一 HTML、外部リクエストはフォント一つ) |
| `src/parts/` | 本文の断片 (頭・1〜3 幕・①〜⑦段階・対決・整理・データ・共通モジュール・パネル) |
| `src/gen_data.py` | 知識索引・JSON-LD・参考文献 (CSL)・ページメタの生成 |
| `src/build.py` | 組み立て — `python3 src/build.py` を一度実行すると `index.html` が作り直されます |
| `src/sprites/pack96.js` | キャラクターパックから切り出した表情 51 種 (96px, 204.5 KB) |
| `COVER_pv.md` | 記事の表紙の指示文 (韓国語の指示 + 英語のプロンプト + 反映手順) |
| `IMG_pv.md` | 画像制作の仕様書 (表紙・アウトロ・サムネイル) |
| `assets/img/` | 表紙・アウトロ・サムネイル・共有プレビューの絵 |
| `cover_manifest.json` | 表紙・場面の絵、オントロジー、翻訳言語の状況 |
| `docs/REVIEW_pv.md` | 点検の記録と教授法の自己採点 |

## 図

| ファイル | 大きさ | 元の格子 → 拡大 |
|---|---|---|
| `assets/img/cover_pv.webp` | 1920×1080 | 480×270 → ×4 (NEAREST, 無損失 WebP) |
| `assets/img/sc_pv_outro.webp` | 1200×800 | 300×200 → ×4 |
| `assets/img/cover_pv_thumb.webp` | 810×540 | 表紙の中央 405×270 → ×2 |
| `assets/img/cover_pv_og.webp` | 960×504 | 表紙 480×252 → ×2 (共有プレビュー) |

16 ビット RPG ドット絵、Genspark で制作。プロンプトは `COVER_pv.md`、`IMG_pv.md` にあります。

## ライセンス

文書とコードは著者にお問い合わせください。**キャラクター (博士・助手のハル・フルーツ蠅の研究員・アバボット・インターンのシア・インターンのモア・未公開 X1〜X3) の名前・設定・絵は著作権者の Ahn Sangsun に帰属し、許可なく使用することはできません。**

基準時点 2026-11-24

---

<a id="en"></a>

# Is it right or wrong? — Understanding the p-value you always get confused about, in one go

This is a **special edition** of the lab explainer dashboard. It is a single HTML file with no external libraries, so it opens with a double-click and loads from the repository URL on GitHub Pages.

Written by Ahn Sangsun ([About](https://adminmrobo.github.io/who_am_i/who_am_i.html)) · CEO, M-Robo Inc.

**Open now:** https://adminmrobo.github.io/what_is_p_value_lab/index.en.html

## Language

This series is available in the original Korean and six translations.

- To choose: use the 🌐 language selector in the top menu or the 🌐 banner in the lower right. Your choice is remembered in the browser.
- Auto-switch: on first visit to the Korean page, if the browser language is supported, it moves you to that language version. Opening a translated address keeps that version.
- Append `?lang=en` (and so on) to the address to open it directly in that language.
- Translated files are named `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | Open now |
|---|---|---|
| 한국어 | `index.html` | [Open now](https://adminmrobo.github.io/what_is_p_value_lab/index.html) |
| English | `index.en.html` | [Open now](https://adminmrobo.github.io/what_is_p_value_lab/index.en.html) |
| 中文 | `index.zh.html` | [Open now](https://adminmrobo.github.io/what_is_p_value_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Open now](https://adminmrobo.github.io/what_is_p_value_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open now](https://adminmrobo.github.io/what_is_p_value_lab/index.uz.html) |
| Русский | `index.ru.html` | [Open now](https://adminmrobo.github.io/what_is_p_value_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open now](https://adminmrobo.github.io/what_is_p_value_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Storyline

In intern Moa's fertilizer-on-pots experiment, **p = 0.03** came out.

- **Act 1 · Intern team** — Intern Sia, Intern Moa, and assistant Haru read the result and all three misread it.
- **Act 2 · Secret team X** — X1 to X3 rush in, insisting "you're treating us as NPCs!" to set things straight, but they are wrong in a more convincing way.
- **Act 3 · Calming down** — As the two sides argue, AbaBot (calculation), the Fruit Fly Researcher (replication), and the Doctor (summary) step in and check each point one by one through seven stages of experiments.

| Who | Misconception | Correcting stage |
|---|---|---|
| Intern Sia | p is the probability the null hypothesis is true | ① The null-hypothesis world |
| Assistant Haru | α of 5% is the probability the conclusion is wrong | ② 5% alarm · ③ 1,000 studies |
| Intern Moa | If not significant, there is no effect | ④ The effect that was missed |
| Secret X1 | The smaller p, the bigger the effect | ⑤ Effect size and sample size |
| Secret X2 | 1 − p is the replication probability | ⑥ The replicate button |
| Secret X3 | 0.049 passes, and measuring twenty times, one always gets caught | ⑤ The threshold · ⑥ Twenty darts |
| Both | AI training/test validation and statistical population/sample validation | ⑦ Special roundtable |

## Models you can touch

| Step | Model | What you see |
|---|---|---|
| ① | Null-world simulator | 1,000 experiments in a world with effect 0 → \|t\| ≥ 2.28 비율이 p(0.029)로 수렴 |
| ② | p-value distribution model | With zero effect, p spreads evenly and 5% rings falsely (α) |
| ③ | Grid of 1,000 studies | With base rate 10% and power 80%, 36% of 'significant' results are false |
| ④ | Power model | Even with a real effect, at 10 pots per group about 81% are missed |
| ⑤ | Effect and sample separation model | With 10,000 pots, even a 1.25 mm difference gives p = 0.0004 / comparing 0.049 and 0.051 |
| ⑥ | Replicate button · twenty darts | Replication probability of p = 0.03 is about 58% / at least one significant in 20 measurements 64% |
| ⑦ | Test set reuse model | Of 20 models with 70% skill, the top one appeared at 76%, then fell to 70% on a new test set |
| Showdown | Of 100 "significant" results, how many are real? | With base rate 10%, 64% (Fruit Fly); at 50%, 94% (AbaBot) → **C conditional** |

At the end there is an **interpretation workbench** (10 statements, true/false), a 16-question quiz, a knowledge index (71 nodes, 73 relations), and an ontology & bibliography package (ZIP).

## Rules for reading the numbers

- All simulation figures on screen are **illustrative models with fixed seeds**, not real measurements. Each canvas carries a stamp to that effect.
- The average difference, standard deviation, and pot counts for fertilizer experiments A and B are example values; t, p, and intervals were calculated from them (t = 2.277, p = 0.0285 / t = 1.252, p = 0.227).
- Literature figures (for example, reproducibility project 97% → 36%, ImageNet drop of 11–14 points on a new test set) carry footnote numbers and sources in the footer.
- The materials in this repository are for educational use.

## Files

| Files | Content |
|---|---|
| `index.html` | Body (build output, single HTML, one external request for a font) |
| `src/parts/` | Body fragments (header, Acts 1–3, stages ①–⑦, showdown, summary, data, shared module, panels) |
| `src/gen_data.py` | Generation of knowledge index, JSON-LD, bibliography (CSL), and page metadata |
| `src/build.py` | Assembly — a single `python3 src/build.py` rebuilds `index.html` |
| `src/sprites/pack96.js` | 51 expressions extracted from the character pack (96px, 204.5 KB) |
| `COVER_pv.md` | Cover instruction for the post (Korean instructions + English prompt + update procedure) |
| `IMG_pv.md` | Image production spec (cover, outro, thumbnail) |
| `assets/img/` | Cover, outro, thumbnail, and share preview images |
| `cover_manifest.json` | Cover and scene art, ontology, translation language status |
| `docs/REVIEW_pv.md` | Review log and self-scoring of teaching method |

## Figure

| Files | Size | Original grid → enlarged |
|---|---|---|
| `assets/img/cover_pv.webp` | 1920×1080 | 480×270 → ×4 (NEAREST, lossless WebP) |
| `assets/img/sc_pv_outro.webp` | 1200×800 | 300×200 → ×4 |
| `assets/img/cover_pv_thumb.webp` | 810×540 | Center of cover 405×270 → ×2 |
| `assets/img/cover_pv_og.webp` | 960×504 | Cover 480×252 → ×2 (share preview) |

16-bit RPG pixel art, produced with Genspark. Prompts are in `COVER_pv.md` and `IMG_pv.md`.

## License

For documents and code, please contact the author. **The names, settings, and artwork of the characters (the Doctor, assistant Haru, Fruit Fly Researcher, AbaBot, Intern Sia, Intern Moa, Secret X1–X3) belong to the copyright holder, Ahn Sangsun, and may not be used without permission.**

As of 2026-11-24

---

<a id="zh"></a>

# 到底是对还是错？——每次都混淆的 p-value，一次弄懂

这是实验室解说仪表盘的**特别篇**。这是不依赖外部库的单一 HTML 文件，双击即可打开，在 GitHub Pages 上也可以直接用仓库地址打开。

文章 · 安相善（[简介](https://adminmrobo.github.io/who_am_i/who_am_i.html)） · M-Robo 公司 CEO

**直接查看：** https://adminmrobo.github.io/what_is_p_value_lab/index.zh.html

## 语言

本系列有韩语原版和 6 个外语版本。

- 选择方法：在页面顶部菜单的 🌐 语言选择框或右下角的 🌐 横幅中选择。所选语言会保存在浏览器中。
- 自动切换：首次进入韩语页面时，如果浏览器语言是受支持的语言，会切换到该语言版本。通过译文地址进入则直接打开。
- 在地址末尾加上 `?lang=en` 等即可直接以该语言打开。
- 语言版文件名的格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/what_is_p_value_lab/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/what_is_p_value_lab/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/what_is_p_value_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/what_is_p_value_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/what_is_p_value_lab/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/what_is_p_value_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/what_is_p_value_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 剧情

在实习生茉雅的花盆肥料实验中，得到了 **p = 0.03**。

- **第一幕 · 实习生组** — 实习生西娅、实习生茉雅、助手 Haru 读取结果，三人都读错了。
- **第二幕 · 未公开 X 组** — X1~X3 说“你们把我们当 NPC 无视吗”，冲去纠正，却以更有说服力的方式出错。
- **第三幕 · 平息** — 两组争执时，算盘宝（计算）、果蝇研究员（重现）、博士（整理）出面劝阻，并通过七步实验逐一核实。

| 人物 | 误解 | 纠正的步骤 |
|---|---|---|
| 实习生西娅 | p 是零假设为真的概率 | ① 零假设的世界 |
| 助手哈鲁 | α 5% 是结论出错的概率 | ② 5%警报 · ③ 1,000项研究 |
| 实习生茉雅 | 不显著就说明没有效果 | ④ 漏掉的效果 |
| 未公开 X1 | p 越小，效果越大 | ⑤ 效果大小与样本大小 |
| 未公开 X2 | 1 − p 就是重现概率 | ⑥ 重现按钮 |
| 未公开 X3 | 0.049 合格，测二十次总会有一个中 | ⑤ 门槛 · ⑥ 二十支飞镖 |
| 全部 | AI 的训练·测试验证与统计的总体·样本验证 | ⑦ 特别对谈 |

## 可直接操作的模型

| 步骤 | 模型 | 可见内容 |
|---|---|---|
| ① | 零假设世界模拟器 | 效应为0的世界里做1,000次实验 → \|t\| ≥ 2.28 비율이 p(0.029)로 수렴 |
| ② | p 值分布模型 | 效果为 0 时 p 均匀分散，5% 会错误拉响（α） |
| ③ | 1,000项研究方格 | 基础率 10%、检定力 80% 时，“显著”中有 36% 是假的 |
| ④ | 检定力模型 | 即使效果真实存在，每组 10 个花盆时约有 81% 被漏掉 |
| ⑤ | 效果·样本分离模型 | 每组10,000盆的话，1.25mm的差距也是p = 0.0004 / 对比0.049与0.051 |
| ⑥ | 重现按钮 · 二十支飞镖 | p = 0.03 的重现概率约 58% / 测量 20 次中至少一个显著 64% |
| ⑦ | 试卷复用模型 | 实力 70% 的 20 个模型中第 1 名在试卷上显示为 76%，在新试卷上变为 70% |
| 对决 | 100 个“显著”结果中，真实的有多少？ | 基础率 10% 时为 64%（果蝇），50% 时为 94%（算盘宝）→ **C 有条件** |

最后有**解读练习台**（10 句判断对错）、16 道测验题、知识索引（节点 71·关系 73）以及本体·文献包（ZIP）。

## 读数字的规则

- 画面中的模拟数值都是**固定随机种子的说明用模型**，并非实际测量值。每个画布都标有印章。
- 花盆实验 A·B 的平均差、标准差和花盆数为示例值，t、p、区间由这些值计算（t = 2.277，p = 0.0285 / t = 1.252，p = 0.227）。
- 文献数值（重现项目 97% → 36%，ImageNet 新试卷下降 11~14 个百分点等）附有脚注编号和页脚出处。
- 本仓库的资料仅供教学使用。

## 文件

| 文件 | 内容 |
|---|---|
| `index.html` | 正文（构建产物，单一 HTML，外部请求仅一个字体） |
| `src/parts/` | 正文片段（头部·第 1~3 幕·①~⑦步骤·对决·总结·数据·公共模块·面板） |
| `src/gen_data.py` | 生成知识索引·JSON-LD·参考文献（CSL）·页面元数据 |
| `src/build.py` | 组装 — 运行一次 `python3 src/build.py` 即可重新生成 `index.html` |
| `src/sprites/pack96.js` | 从角色包提取的 51 种表情（96px，204.5 KB） |
| `COVER_pv.md` | 文章封面指令（韩语指令 + 英文提示词 + 修改流程） |
| `IMG_pv.md` | 图像制作说明（封面·结尾·缩略图） |
| `assets/img/` | 封面·结尾·缩略图·分享预览图 |
| `cover_manifest.json` | 封面·场景图，本体，翻译语言现状 |
| `docs/REVIEW_pv.md` | 检查记录与教学方法自评 |

## 图

| 文件 | 尺寸 | 原始网格 → 放大 |
|---|---|---|
| `assets/img/cover_pv.webp` | 1920×1080 | 480×270 → ×4（NEAREST，无损 WebP） |
| `assets/img/sc_pv_outro.webp` | 1200×800 | 300×200 → ×4 |
| `assets/img/cover_pv_thumb.webp` | 810×540 | 封面中央 405×270 → ×2 |
| `assets/img/cover_pv_og.webp` | 960×504 | 封面 480×252 → ×2（分享预览） |

16 位 RPG 像素风，由 Genspark 制作。提示词见 `COVER_pv.md`、`IMG_pv.md`。

## 许可

文档与代码请咨询作者。**角色（博士、助手 Haru、果蝇研究员、算盘宝、实习生西娅、实习生茉雅、未公开 X1~X3）的名称、设定与画作的著作权归作者安相善所有，未经许可不得使用。**

截至 2026-11-24

---

<a id="ja"></a>

# 合っているのか、間違っているのか？ — いつも混乱する p-value を一度で理解する

研究室解説ダッシュボードの**特別編**です。外部ライブラリのない単一の HTML ファイルなので、ダブルクリックでそのまま開き、GitHub Pages ではリポジトリのアドレスからそのまま開けます。

文・Ahn Sangsun ([紹介](https://adminmrobo.github.io/who_am_i/who_am_i.html)) · (株)M-Robo 代表

**今すぐ見る:** https://adminmrobo.github.io/what_is_p_value_lab/index.ja.html

## 言語

このシリーズは韓国語の原本と外国語版 6 つで見られます。

- 選び方: 画面最上部のメニューの 🌐 言語選択ボックスか、右下の 🌐 バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え: 韓国語ページに初めて来たとき、ブラウザの言語が対応言語なら、その言語版へ移ります。翻訳版のアドレスから入った場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐ開きます。
- 言語版ファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | 今すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [今すぐ見る](https://adminmrobo.github.io/what_is_p_value_lab/index.html) |
| English | `index.en.html` | [今すぐ見る](https://adminmrobo.github.io/what_is_p_value_lab/index.en.html) |
| 中文 | `index.zh.html` | [今すぐ見る](https://adminmrobo.github.io/what_is_p_value_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [今すぐ見る](https://adminmrobo.github.io/what_is_p_value_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [今すぐ見る](https://adminmrobo.github.io/what_is_p_value_lab/index.uz.html) |
| Русский | `index.ru.html` | [今すぐ見る](https://adminmrobo.github.io/what_is_p_value_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [今すぐ見る](https://adminmrobo.github.io/what_is_p_value_lab/index.vi.html) |
<!-- /i18n:langtable -->

## あらすじ

インターンのモアが行った肥料と鉢の実験で **p = 0.03** が出ました。

- **第 1 幕 · インターン班** — インターンのシア、インターンのモア、助手のハルが結果を読み、三人とも誤って読みます。
- **第 2 幕 · 未公開 X 班** — X1〜X3 が「俺たちを NPC扱いするのか」と正しに出てきますが、もっともらしく間違えます。
- **第 3 幕 · 鎮静** — 二つの班が争うと、アバボット (計算)、フルーツ蠅の研究員 (再現)、博士 (整理) が止め、七段階の実験で一つずつ確かめます。

| 誰 | 誤解 | 正す段階 |
|---|---|---|
| インターンのシア | p は帰無仮説が正しい確率 | ① 帰無仮説の世界 |
| 助手のハル | α 5% は結論が誤る確率 | ② 5%の警報 · ③ 研究1,000本 |
| インターンのモア | 有意でなければ効果はない | ④ 捉えられなかった効果 |
| 未公開 X1 | pが小さいほど効果が大きい | ⑤ 効果の大きさと標本の大きさ |
| 未公開 X2 | 1 − p は再現確率 | ⑥ 再現ボタン |
| 未公開 X3 | 0.049は合格、二十個測れば一つは引っかかる | ⑤ 境界線 · ⑥ ダーツ二十本 |
| すべて | AI の学習・テストの検証と統計の母集団・標本の検証 | ⑦ 特別対談 |

## 直接触れるモデル

| 段階 | モデル | 見えるもの |
|---|---|---|
| ① | 帰無仮説の世界シミュレーター | 効果0の世界で実験1,000回 → \|t\| ≥ 2.28 비율이 p(0.029)로 수렴 |
| ② | p 値の分布モデル | 効果 0 なら p は一様に散らばり、5% が誤って鳴る (α) |
| ③ | 研究1,000本のグリッド | 基礎率 10%・検出力 80% なら「有意」の 36% が偽 |
| ④ | 検出力モデル | 効果が本当にあっても鉢 10 個ずつなら約 81% を見逃す |
| ⑤ | 効果・標本分離モデル | 鉢植え10,000個なら、1.25mmの差でもp = 0.0004 / 0.049と0.051の比較 |
| ⑥ | 再現ボタン · ダーツ二十本 | p = 0.03 の再現確率 約 58% / 測定 20 個のうち一つ以上有意 64% |
| ⑦ | 試験紙の再利用モデル | 実力 70% のモデル 20 個中の 1 位が 76% に見え、新しい試験紙で 70% に |
| 対決 | 「有意」な結果 100 個のうち本物は？ | 基礎率 10% なら 64% (フルーツ蠅)、50% なら 94% (アバボット) → **C 条件付き** |

最後に**解釈の練習帳** (文 10 個の ○×)、確認クイズ 16 問、知識索引 (点 71・関係 73)、オントロジー・書誌パッケージ (ZIP) があります。

## 数字の読み方のルール

- 画面のシミュレーション数値はすべて**シードを固定した説明用のモデル**で、実際の測定値ではありません。キャンバスごとにスタンプが付いています。
- 鉢実験 A・B の平均の差・標準偏差・鉢の数は例示値で、t・p・区間はその値から計算しました (t = 2.277, p = 0.0285 / t = 1.252, p = 0.227)。
- 文献の数値 (再現プロジェクト 97% → 36%、ImageNet の新しいテストで 11〜14%p 低下 など) には脚注番号と末尾の出典が付いています。
- このリポジトリの資料は教育用です。

## ファイル

| ファイル | 内容 |
|---|---|
| `index.html` | 本文 (ビルド結果、単一 HTML、外部リクエストはフォント一つ) |
| `src/parts/` | 本文の断片 (頭・1〜3 幕・①〜⑦段階・対決・整理・データ・共通モジュール・パネル) |
| `src/gen_data.py` | 知識索引・JSON-LD・参考文献 (CSL)・ページメタの生成 |
| `src/build.py` | 組み立て — `python3 src/build.py` を一度実行すると `index.html` が作り直されます |
| `src/sprites/pack96.js` | キャラクターパックから切り出した表情 51 種 (96px, 204.5 KB) |
| `COVER_pv.md` | 記事の表紙の指示文 (韓国語の指示 + 英語のプロンプト + 反映手順) |
| `IMG_pv.md` | 画像制作の仕様書 (表紙・アウトロ・サムネイル) |
| `assets/img/` | 表紙・アウトロ・サムネイル・共有プレビューの絵 |
| `cover_manifest.json` | 表紙・場面の絵、オントロジー、翻訳言語の状況 |
| `docs/REVIEW_pv.md` | 点検の記録と教授法の自己採点 |

## 図

| ファイル | 大きさ | 元の格子 → 拡大 |
|---|---|---|
| `assets/img/cover_pv.webp` | 1920×1080 | 480×270 → ×4 (NEAREST, 無損失 WebP) |
| `assets/img/sc_pv_outro.webp` | 1200×800 | 300×200 → ×4 |
| `assets/img/cover_pv_thumb.webp` | 810×540 | 表紙の中央 405×270 → ×2 |
| `assets/img/cover_pv_og.webp` | 960×504 | 表紙 480×252 → ×2 (共有プレビュー) |

16 ビット RPG ドット絵、Genspark で制作。プロンプトは `COVER_pv.md`、`IMG_pv.md` にあります。

## ライセンス

文書とコードは著者にお問い合わせください。**キャラクター (博士・助手のハル・フルーツ蠅の研究員・アバボット・インターンのシア・インターンのモア・未公開 X1〜X3) の名前・設定・絵は著作権者の Ahn Sangsun に帰属し、許可なく使用することはできません。**

基準時点 2026-11-24

---

<a id="uz"></a>

# Bu haqiqatmi yoki yo‘qmi? — har safar chalkashadigan p-value ni bir marta tushunish

Tadqiqot laboratoriyasi tushuntirish dashbordining **maxsus sonidir**. Tashqi kutubxonasiz yagona HTML fayl, shuning uchun ikki marta bosish bilan ochiladi, GitHub Pages da esa repozitoriy manzili orqali ochiladi.

Matn · Ahn Sangsun ([tanishtiruv](https://adminmrobo.github.io/who_am_i/who_am_i.html)) · (MChJ) M-Robo rahbari

**To‘g‘ridan-to‘g‘ri ochish:** https://adminmrobo.github.io/what_is_p_value_lab/index.uz.html

## Til

Bu seriya koreys asl nusxasi va 6 ta chet el tilidagi nashri bilan o‘qiladi.

- Tanlash: yuqori menyudagi 🌐 til tanlash kutisi yoki pastki o‘ng burchakdagi 🌐 banner orqali. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik o‘tish: koreyscha sahifaga birinchi marta kirilganda, brauzer tili qo‘llab-quvvatlansa, o‘sha tildagi nashrga o‘tiladi. Tarjima manzili bilan kirilsa, o‘sha holatda ochiladi.
- Manzil oxiriga `?lang=en` kabi qo‘shsangiz, o‘sha tilda to‘g‘ridan-to‘g‘ri ochiladi.
- Tildagi fayl nomi `nom.tilkodi.html` ko‘rinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | To‘g‘ridan-to‘g‘ri ochish |
|---|---|---|
| 한국어 | `index.html` | [To‘g‘ridan-to‘g‘ri ochish](https://adminmrobo.github.io/what_is_p_value_lab/index.html) |
| English | `index.en.html` | [To‘g‘ridan-to‘g‘ri ochish](https://adminmrobo.github.io/what_is_p_value_lab/index.en.html) |
| 中文 | `index.zh.html` | [To‘g‘ridan-to‘g‘ri ochish](https://adminmrobo.github.io/what_is_p_value_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [To‘g‘ridan-to‘g‘ri ochish](https://adminmrobo.github.io/what_is_p_value_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [To‘g‘ridan-to‘g‘ri ochish](https://adminmrobo.github.io/what_is_p_value_lab/index.uz.html) |
| Русский | `index.ru.html` | [To‘g‘ridan-to‘g‘ri ochish](https://adminmrobo.github.io/what_is_p_value_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [To‘g‘ridan-to‘g‘ri ochish](https://adminmrobo.github.io/what_is_p_value_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Syujet

Stajyor Moaning o‘g‘it tajribasida **p = 0.03** chiqdi.

- **1-pardа · Stajyorlar jamoasi** — stajyor Sia, stajyor Moa va yordamchi Haru natijani o‘qiydi va uchalasi ham noto‘g‘ri o‘qiydi.
- **2-pardа · Oshkor etilmagan X jamoasi** — X1–X3 “bizni NPC deb mensimaysizmi?” deb tuzatishga chiqadi, lekin yanada ishonarli xato qiladi.
- **3-pardа · Tinchlanish** — ikki tomon tortishganda, hisobchi bot (hisob), meva pashshasi tadqiqotchisi (takror) va doktor (xulosa) ajratadi va yetti bosqichli tajriba bilan birma-bir tekshiriladi.

| Kim | Xato | Tuzatish bosqichi |
|---|---|---|
| Stajyor Sia | p — nol gipoteza to‘g‘ri bo‘lish ehtimoli | ① nol gipotezaning dunyosi |
| Yordamchi Haru | α 5% — xulosa xato bo‘lish ehtimoli | ② 5% signal · ③ 1,000 ta tadqiqot |
| Stajyor Moa | Ahamiyatsiz bo‘lsa, effekt yo‘q | ④ o‘tkazib yuborilgan effekt |
| Maxfiy X1 | p qancha kichik boʻlsa, effekt shuncha katta | ⑤ effekt kattaligi va namuna hajmi |
| Maxfiy X2 | 1 − p — takror topilish ehtimoli | ⑥ takrorlash tugmasi |
| Maxfiy X3 | 0.049 o‘tdi, yigirmata o‘lchovda bittasi ilinadi | ⑤ chegara · ⑥ yigirma o‘q |
| Ikkalasi uchun umumiy | AI da o‘qitish–test tekshiruvi va statistikada populyatsiya–namuna tekshiruvi | ⑦ maxsus suhbat |

## Qo‘lda sinaladigan modellar

| Bosqich | Model | Ko‘rinadigan narsa |
|---|---|---|
| ① | Nol gipoteza dunyosi simulyatori | Ta’siri 0 bo‘lgan dunyoda 1,000 tajriba → \|t\| ≥ 2.28 비율이 p(0.029)로 수렴 |
| ② | p-qiymat taqsimoti modeli | effekt 0 bo‘lsa p teng taqsimlanadi va 5% noto‘g‘ri chalinadi (α) |
| ③ | 1,000 tadqiqot to‘ri | asos stavka 10%, quvvat 80% bo‘lsa, “ahamiyatli”larning 36% i soxta |
| ④ | quvvat modeli | effekt haqiqatan bor bo‘lsa ham, gullar 10 tadan bo‘lsa, taxminan 81% o‘tkazib yuboriladi |
| ⑤ | effekt va namuna ajratilgan model | 10,000 ta gulli idishda 1.25 mm farq ham p = 0.0004 / 0.049 va 0.051 solishtirish |
| ⑥ | takrorlash tugmasi · yigirma o‘q | p = 0.03 ning takror topilishi taxminan 58% / 20 o‘lchovda kamida bittasi ahamiyatli 64% |
| ⑦ | test varag‘ini qayta ishlatish modeli | mahorati 70% bo‘lgan 20 modeldan 1-o‘rin 76% ko‘rindi, yangi varaqda esa 70% chiqdi |
| Bellashuv | “Ahamiyatli” natijalarning 100 tasidan haqiqiysi qaysi? | asos stavka 10% bo‘lsa 64% (fizika), 50% bo‘lsa 94% (hisobchi) → **C shartli** |

Oxirida **talqin mashqlari** (10 ta gap, to‘g‘ri/noto‘g‘ri), 16 savollik test, bilimlar indeksi (nuqta 71, bog‘liqlik 73) va ontologiya va bibliografiya to‘plami (ZIP) bor.

## Raqamlarni o‘qish qoidasi

- Ekrandagi simulyatsiya raqamlarining hammasi **tohmi o‘zgarmas, tushuntirish uchun model**, haqiqiy o‘lchov qiymatlari emas. Har bir rasmda belgi bor.
- Gul tajribasi A va B ning o‘rtacha farqi, standart og‘ish va gullar soni misol qiymatlari, t, p va intervallar shu qiymatlardan hisoblangan (t = 2.277, p = 0.0285 / t = 1.252, p = 0.227).
- Adabiy raqamlar (takrorlash loyihasi 97% → 36%, ImageNet yangi test varag‘ida 11–14 foizpunkt pasayish va h.k.) izoh raqami va pastki manba bilan keltirilgan.
- Bu repozitoriydagi materiallar o‘quv maqsadida.

## Fayllar

| Fayllar | Mazmun |
|---|---|
| `index.html` | Asosiy matn (build natijasi, yagona HTML, tashqi so‘rov — bitta shrift) |
| `src/parts/` | Asosiy matn bo‘laklari (sarlavha, 1–3 pardalar, ①–⑦ bosqichlar, bellashuv, xulosa, ma’lumot, umumiy modul, panellar) |
| `src/gen_data.py` | Bilimlar indeksi · JSON-LD · adabiyotlar ro‘yxati (CSL) · sahifa meta yaratish |
| `src/build.py` | Yig‘ish — `python3 src/build.py` bir marta ishlatilsa, `index.html` qayta yaratiladi |
| `src/sprites/pack96.js` | Personaj paketidan olingan 51 ta ifoda (96px, 204.5 KB) |
| `COVER_pv.md` | Maqola muqovasi uchun ko‘rsatma (koreyscha ko‘rsatma + ingliz tilidagi prompt + qo‘llash tartibi) |
| `IMG_pv.md` | Tasvir ishlab chiqarish spetsifikatsiyasi (muqova, xotima, eskiz) |
| `assets/img/` | Muqova, xotima, eskiz va ulashish oldindan ko‘rinish rasmlari |
| `cover_manifest.json` | Muqova va sahna rasmlari, ontologiya, tarjima tillari holati |
| `docs/REVIEW_pv.md` | Tekshiruv yozuvlari va pedagogik o‘z-o‘zini baholash |

## Rasm

| Fayllar | Kattalik | Asl panjara → kattalashtirish |
|---|---|---|
| `assets/img/cover_pv.webp` | 1920×1080 | 480×270 → ×4 (NEAREST, yo‘qotishsiz WebP) |
| `assets/img/sc_pv_outro.webp` | 1200×800 | 300×200 → ×4 |
| `assets/img/cover_pv_thumb.webp` | 810×540 | Muqova markazi 405×270 → ×2 |
| `assets/img/cover_pv_og.webp` | 960×504 | Muqova 480×252 → ×2 (ulashish oldindan ko‘rinishi) |

16-bit RPG piksel san’ati, Genspark yordamida yaratilgan. Promptlar `COVER_pv.md` va `IMG_pv.md` da.

## Litsenziya

Hujjat va kod uchun muallifga murojaat qiling. **Personajlarning (doktor, yordamchi Haru, meva pashshasi tadqiqotchisi, hisobchi bot, stajyor Sia, stajyor Moa, oshkor etilmagan X1–X3) ismi, sozlamasi va rasmlari muallif Ahn Sangsun huquqiga ega va ruxsatsiz foydalanib bo‘lmaydi.**

Asos sana 2026-11-24

---

<a id="ru"></a>

# Верно или неверно? — p-value, которое всегда путает, разобранное за один раз

Специальный выпуск лабораторного обзора. Это один HTML-файл без внешних библиотек: открывается двойным щелчком и работает на GitHub Pages по адресу репозитория.

Автор: Ан Сансун ([о себе](https://adminmrobo.github.io/who_am_i/who_am_i.html)) · генеральный директор M-Robo

**Открыть сразу:** https://adminmrobo.github.io/what_is_p_value_lab/index.ru.html

## Язык

Этот цикл доступен на корейском оригинале и на шести переводах.

- Выбор: в верхнем меню выберите поле 🌐 или баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автопереход: при первом открытии корейской страницы, если язык браузера поддерживается, открывается перевод на этот язык. Если вы зашли по адресу перевода, он откроется как есть.
- Добавьте в конец адреса `?lang=en` (или другой код), чтобы открыть сразу на нужном языке.
- Файлы переводов называются `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/what_is_p_value_lab/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/what_is_p_value_lab/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/what_is_p_value_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/what_is_p_value_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/what_is_p_value_lab/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/what_is_p_value_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/what_is_p_value_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Сюжет

В эксперименте стажёра Моа с удобрением для горшков получилось **p = 0,03**.

- **Акт 1 · команда стажёров** — стажёрка Сия, стажёрка Моа и ассистент Хару читают результат и все трое читают его неправильно.
- **Акт 2 · команда X (Секрет)** — X1–X3 считают, что над ними насмехаются, и выходят поправить, но ошибаются ещё убедительнее.
- **Акт 3 · успокоение** — когда две команды спорят, АбаБот (расчёты), Исследователь-дрозофила (воспроизведение) и Доктор (итог) их останавливают, и семь шагов экспериментов проверяют всё по очереди.

| Кто | Заблуждение | Шаг исправления |
|---|---|---|
| Стажёрка Сия | p — вероятность, что нулевая гипотеза верна | ① Мир нулевой гипотезы |
| Ассистент Хару | α 5% — вероятность ошибиться в выводе | ② Тревога при 5% · ③ 1000 исследований |
| Стажёрка Моа | Не значимо — значит, эффекта нет | ④ Пропущенный эффект |
| Секрет X1 | Чем меньше p, тем больше эффект | ⑤ Величина эффекта и размер выборки |
| Секрет X2 | 1 − p — вероятность повторения | ⑥ Кнопка повтора |
| Секрет X3 | 0.049 — зачёт, двадцать признаков — один обязательно «сработает» | ⑤ Порог · ⑥ Двадцать дротиков |
| Общее | Проверка ИИ на обучении и тесте и проверка статистики на генеральной совокупности и выборке | ⑦ Особая беседа |

## Модели, которыми можно управлять

| Шаг | Модель | Что видно |
|---|---|---|
| ① | Симулятор мира нулевой гипотезы | 1000 экспериментов в мире с нулевым эффектом → \|t\| ≥ 2.28 비율이 p(0.029)로 수렴 |
| ② | Модель распределения p-значений | При эффекте 0 p равномерно разбросано, и 5% срабатывают ложно (α) |
| ③ | Решётка из 1000 исследований | При базовой доле 10% и мощности 80% 36% «значимых» — ложные |
| ④ | Модель мощности | Даже при настоящем эффекте с 10 горшками на группу пропускается около 81% |
| ⑤ | Модель с разделением эффекта и выборки | При 10 000 горшков даже разница в 1,25 мм даёт p = 0.0004 / Сравнение 0.049 и 0.051 |
| ⑥ | Кнопка повтора · двадцать дротиков | p = 0,03 — вероятность повтора около 58% / хотя бы один значимый из 20 замеров 64% |
| ⑦ | Модель повторного использования теста | Лучший из 20 моделей с истинными способностями 70% показал 76%, а на новой контрольной — 70% |
| Поединок | Из 100 «значимых» результатов сколько настоящих? | При базовой доле 10% — 64% (дрозофила), при 50% — 94% (АбаБот) → **C условно** |

В конце — **рабочая тетрадь по интерпретации** (10 утверждений верно/неверно), 16 вопросов для проверки, указатель знаний (точки 71, связи 73) и пакет онтологии и библиографии (ZIP).

## Правила чтения цифр

- Цифры симуляций на экране — **пояснительная модель с фиксированным seed**, а не реальные измерения. На каждом холсте есть отметка.
- Средняя разница, стандартное отклонение и число горшков в экспериментах A и B с горшками — примерные значения, а t, p и интервалы рассчитаны по ним (t = 2.277, p = 0.0285 / t = 1.252, p = 0.227).
- Литературные цифры (проект воспроизводимости 97% → 36%, падение на новой контрольной ImageNet на 11–14 п.п. и др.) сопровождаются номерами сносок и источниками внизу страницы.
- Материалы этого репозитория предназначены для обучения.

## Файлы

| Файлы | Содержание |
|---|---|
| `index.html` | Текст (результат сборки, один HTML, внешний запрос только для шрифта) |
| `src/parts/` | Фрагменты текста (шапка · акты 1–3 · шаги ①–⑦ · поединок · итог · данные · общие модули · панели) |
| `src/gen_data.py` | Генерация указателя знаний · JSON-LD · списка литературы (CSL) · метаданных страницы |
| `src/build.py` | Сборка — одна команда `python3 src/build.py` пересоздаёт `index.html` |
| `src/sprites/pack96.js` | 51 выражение персонажей, вырезанное из пакета (96px, 204,5 КБ) |
| `COVER_pv.md` | Инструкция для обложки статьи (русская инструкция + английский промпт + порядок внесения изменений) |
| `IMG_pv.md` | Спецификация для изображений (обложка, финал, миниатюра) |
| `assets/img/` | Картинки обложки, финала, миниатюры и превью для шаринга |
| `cover_manifest.json` | Обложка, сценовые картинки, онтология, статус языков перевода |
| `docs/REVIEW_pv.md` | Журнал проверок и самооценка методики преподавания |

## Рисунок

| Файлы | Размер | Исходная сетка → увеличение |
|---|---|---|
| `assets/img/cover_pv.webp` | 1920×1080 | 480×270 → ×4 (NEAREST, WebP без потерь) |
| `assets/img/sc_pv_outro.webp` | 1200×800 | 300×200 → ×4 |
| `assets/img/cover_pv_thumb.webp` | 810×540 | Центр обложки 405×270 → ×2 |
| `assets/img/cover_pv_og.webp` | 960×504 | Обложка 480×252 → ×2 (превью для шаринга) |

Пиксель-арт в стиле 16-битной RPG, создан в Genspark. Промпты — в `COVER_pv.md` и `IMG_pv.md`.

## Лицензия

По документам и коду обращайтесь к автору. **Имена, описания и изображения персонажей (Доктор, ассистент Хару, Исследователь-дрозофила, АбаБот, стажёрка Сия, стажёрка Моа, Секрет X1–X3) принадлежат правообладателю Ан Сансуну и не могут использоваться без разрешения.**

Дата среза 2026-11-24

---

<a id="vi"></a>

# Đúng hay sai? — Giải thích p-value một lần cho rõ, dù bạn đã nhầm nó nhiều lần

Đây là **bản đặc biệt** của dashboard giải thích Phòng thí nghiệm. Là một tệp HTML đơn không cần thư viện ngoài, nên mở bằng cách nhấp đúp và trên GitHub Pages có thể mở bằng đường dẫn kho lưu trữ.

Bài viết · Ahn Sangsun ([Giới thiệu](https://adminmrobo.github.io/who_am_i/who_am_i.html)) · Giám đốc điều hành M-Robo

**Xem ngay:** https://adminmrobo.github.io/what_is_p_value_lab/index.vi.html

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và 6 bản dịch.

- Cách chọn: chọn ở hộp 🌐 Ngôn ngữ trên menu cùng đầu trang hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn được trình duyệt ghi nhớ.
- Tự động chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt được hỗ trợ thì chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay bằng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mã-ngôn-ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/what_is_p_value_lab/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/what_is_p_value_lab/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/what_is_p_value_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/what_is_p_value_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/what_is_p_value_lab/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/what_is_p_value_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/what_is_p_value_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Tóm tắt nội dung

Trong thí nghiệm phân bón chậu của thực tập sinh Moa, đã có **p = 0,03**.

- **Hồi 1 · Nhóm thực tập** — Thực tập sinh Sia, thực tập sinh Moa và trợ lý Haru đọc kết quả và cả ba đều đọc sai.
- **Hồi 2 · Nhóm X bí mật** — X1~X3 kéo đến đính chính vì "coi chúng tôi là NPC à?", nhưng lại sai một cách thuyết phục hơn.
- **Hồi 3 · Hạ nhiệt** — Khi hai bên cãi nhau, AbaBot (tính toán), Nhà nghiên cứu Ruồi giấm (tái lập) và Tiến sĩ (tổng kết) can ngăn, rồi bảy bước thí nghiệm kiểm chứng từng điểm.

| Ai | Hiểu lầm | Bước đính chính |
|---|---|---|
| Thực tập sinh Sia | p là xác suất giả thuyết vô hiệu đúng | ① Thế giới của giả thuyết vô hiệu |
| Trợ lý Haru | α 5% là xác suất kết luận sai | ② Báo động 5% · ③ 1.000 nghiên cứu |
| Thực tập sinh Moa | Không có ý nghĩa thì không có hiệu ứng | ④ Hiệu ứng bị bỏsót |
| X1 chưa công bố | p càng nhỏ thì hiệu ứng càng lớn | ⑤ Kích thước hiệu ứng và cỡ mẫu |
| X2 chưa công bố | 1 − p là xác suất tái lập | ⑥ Nút tái lập |
| X3 chưa công bố | 0.049 là đậu, đo hai mươi cái thì sẽ vướng một cái | ⑤ Ngưỡng · ⑥ Hai mươi lần ném phi tiêu |
| Tất cả | Kiểm chứng huấn luyện–kiểm tra của AI và kiểm định tổng thể–mẫu của thống kê | ⑦ Đối thoại đặc biệt |

## Mô hình để tự thao tác

| Bước | Mô hình | Thứ hiển thị |
|---|---|---|
| ① | Bộ mô phỏng thế giới giả thuyết vô hiệu | Thí nghiệm 1.000 lần trong thế giới hiệu ứng 0 → \|t\| ≥ 2.28 비율이 p(0.029)로 수렴 |
| ② | Mô hình phân bố p-value | Khi hiệu ứng là 0, p phân tán đều và 5% báo động sai (α) |
| ③ | Lưới 1.000 nghiên cứu | Tỉ lệ nền 10%, power 80% thì 36% kết quả "có ý nghĩa" là giả |
| ④ | Mô hình power | Dù hiệu ứng thật tồn tại, với 10 chậu mỗi nhóm thì bỏ sót khoảng 81% |
| ⑤ | Mô hình tách hiệu ứng và cỡ mẫu | Với 10.000 chậu, chênh lệch 1.25 mm cũng cho p = 0.0004 / so sánh 0.049 và 0.051 |
| ⑥ | Nút tái lập · hai mươi lần ném phi tiêu | Xác suất tái lập của p = 0,03 khoảng 58% / có ít nhất một kết quả có ý nghĩa trong 20 phép đo là 64% |
| ⑦ | Mô hình tái dùng đề thi | Hạng nhất trong 20 mô hình có năng lực 70% hiện 76%, rồi trên đề mới còn 70% |
| Đối đầu | Trong 100 kết quả "có ý nghĩa", bao nhiêu là thật? | Tỉ lệ nền 10% thì 64% (Ruồi giấm), 50% thì 94% (AbaBot) → **C có điều kiện** |

Cuối cùng có **Sổ tay diễn giải** (10 câu Đúng/Sai), 16 câu quiz kiểm tra, chỉ mục tri thức (71 điểm, 73 quan hệ) và gói bản thể học–thư mục (ZIP).

## Quy tắc đọc số liệu

- Mọi số liệu mô phỏng trên màn hình đều là **mô hình minh họa với hạt giống cố định**, không phải số đo thực. Mỗi khung hình có dấu xác nhận.
- Chênh lệch trung bình, độ lệch chuẩn và số chậu của thí nghiệm chậu cây A·B là giá trị ví dụ, còn t·p·khoảng được tính từ các giá trị đó (t = 2.277, p = 0.0285 / t = 1.252, p = 0.227).
- Số liệu văn liệu (tái lập 97% → 36%, ImageNet giảm 11~14%p trên đề mới, v.v.) có số chú thích và nguồn ở chân trang.
- Tài liệu trong kho này chỉ dành cho mục đích giáo dục.

## Tệp

| Tệp | Nội dung |
|---|---|
| `index.html` | Nội dung (kết quả build, một HTML đơn, chỉ một yêu cầu ngoài là phông chữ) |
| `src/parts/` | Các đoạn nội dung (đầu trang, Hồi 1–3, bước ①~⑦, đối đầu, tổng kết, dữ liệu, mô-đun dùng chung, bảng điều khiển) |
| `src/gen_data.py` | Tạo chỉ mục tri thức·JSON-LD·tài liệu tham khảo (CSL)·siêu dữ liệu trang |
| `src/build.py` | Lắp ráp — chỉ cần `python3 src/build.py` một lần là `index.html` được tạo lại |
| `src/sprites/pack96.js` | 51 biểu cảm lấy từ bộ nhân vật (96px, 204,5 KB) |
| `COVER_pv.md` | Chỉ dẫn ảnh bìa bài viết (chỉ dẫn tiếng Hàn + prompt tiếng Anh + quy trình phản hồi) |
| `IMG_pv.md` | Bản đặc tả sản xuất hình ảnh (bìa, phần kết, thumbnail) |
| `assets/img/` | Hình bìa, kết, thumbnail, ảnh xem trước chia sẻ |
| `cover_manifest.json` | Hình bìa và hình cảnh, bản thể học, tình trạng ngôn ngữ dịch |
| `docs/REVIEW_pv.md` | Ghi chép kiểm tra và tự chấm phương pháp giảng dạy |

## Hình

| Tệp | Kích thước | Lưới gốc → phóng to |
|---|---|---|
| `assets/img/cover_pv.webp` | 1920×1080 | 480×270 → ×4 (NEAREST, WebP không mất dữ liệu) |
| `assets/img/sc_pv_outro.webp` | 1200×800 | 300×200 → ×4 |
| `assets/img/cover_pv_thumb.webp` | 810×540 | Giữa ảnh bìa 405×270 → ×2 |
| `assets/img/cover_pv_og.webp` | 960×504 | Ảnh bìa 480×252 → ×2 (xem trước chia sẻ) |

Pixel art RPG 16-bit, sản xuất bằng Genspark. Prompt nằm trong `COVER_pv.md`, `IMG_pv.md`.

## Giấy phép

Vui lòng liên hệ tác giả về tài liệu và mã nguồn. **Tên, thiết lập và hình vẽ của nhân vật (Tiến sĩ, trợ lý Haru, Nhà nghiên cứu Ruồi giấm, AbaBot, thực tập sinh Sia, thực tập sinh Moa, X1~X3 bí mật) thuộc về tác giả Ahn Sangsun và không được sử dụng khi chưa được phép.**

Thời điểm tham chiếu 2026-11-24

---

<a id="uz"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# Bu haqiqatmi yoki yo‘qmi? — har safar chalkashadigan p-value ni bir marta tushunish

Tadqiqot laboratoriyasi tushuntirish dashbordining **maxsus sonidir**. Tashqi kutubxonasiz yagona HTML fayl, shuning uchun ikki marta bosish bilan ochiladi, GitHub Pages da esa repozitoriy manzili orqali ochiladi.

Matn · Ahn Sangsun ([tanishtiruv](https://adminmrobo.github.io/who_am_i/who_am_i.html)) · (MChJ) M-Robo rahbari

**To‘g‘ridan-to‘g‘ri ochish:** https://adminmrobo.github.io/what_is_p_value_lab/index.uz.html

## Til

Bu seriya koreys asl nusxasi va 6 ta chet el tilidagi nashri bilan o‘qiladi.

- Tanlash: yuqori menyudagi 🌐 til tanlash kutisi yoki pastki o‘ng burchakdagi 🌐 banner orqali. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik o‘tish: koreyscha sahifaga birinchi marta kirilganda, brauzer tili qo‘llab-quvvatlansa, o‘sha tildagi nashrga o‘tiladi. Tarjima manzili bilan kirilsa, o‘sha holatda ochiladi.
- Manzil oxiriga `?lang=en` kabi qo‘shsangiz, o‘sha tilda to‘g‘ridan-to‘g‘ri ochiladi.
- Tildagi fayl nomi `nom.tilkodi.html` ko‘rinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | To‘g‘ridan-to‘g‘ri ochish |
|---|---|---|
| 한국어 | `index.html` | [To‘g‘ridan-to‘g‘ri ochish](https://adminmrobo.github.io/what_is_p_value_lab/index.html) |
| English | `index.en.html` | [To‘g‘ridan-to‘g‘ri ochish](https://adminmrobo.github.io/what_is_p_value_lab/index.en.html) |
| 中文 | `index.zh.html` | [To‘g‘ridan-to‘g‘ri ochish](https://adminmrobo.github.io/what_is_p_value_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [To‘g‘ridan-to‘g‘ri ochish](https://adminmrobo.github.io/what_is_p_value_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [To‘g‘ridan-to‘g‘ri ochish](https://adminmrobo.github.io/what_is_p_value_lab/index.uz.html) |
| Русский | `index.ru.html` | [To‘g‘ridan-to‘g‘ri ochish](https://adminmrobo.github.io/what_is_p_value_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [To‘g‘ridan-to‘g‘ri ochish](https://adminmrobo.github.io/what_is_p_value_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Syujet

Stajyor Moaning o‘g‘it tajribasida **p = 0.03** chiqdi.

- **1-pardа · Stajyorlar jamoasi** — stajyor Sia, stajyor Moa va yordamchi Haru natijani o‘qiydi va uchalasi ham noto‘g‘ri o‘qiydi.
- **2-pardа · Oshkor etilmagan X jamoasi** — X1–X3 “bizni NPC deb mensimaysizmi?” deb tuzatishga chiqadi, lekin yanada ishonarli xato qiladi.
- **3-pardа · Tinchlanish** — ikki tomon tortishganda, hisobchi bot (hisob), meva pashshasi tadqiqotchisi (takror) va doktor (xulosa) ajratadi va yetti bosqichli tajriba bilan birma-bir tekshiriladi.

| Kim | Xato | Tuzatish bosqichi |
|---|---|---|
| Stajyor Sia | p — nol gipoteza to‘g‘ri bo‘lish ehtimoli | ① nol gipotezaning dunyosi |
| Yordamchi Haru | α 5% — xulosa xato bo‘lish ehtimoli | ② 5% signal · ③ 1,000 ta tadqiqot |
| Stajyor Moa | Ahamiyatsiz bo‘lsa, effekt yo‘q | ④ o‘tkazib yuborilgan effekt |
| Maxfiy X1 | p qancha kichik boʻlsa, effekt shuncha katta | ⑤ effekt kattaligi va namuna hajmi |
| Maxfiy X2 | 1 − p — takror topilish ehtimoli | ⑥ takrorlash tugmasi |
| Maxfiy X3 | 0.049 o‘tdi, yigirmata o‘lchovda bittasi ilinadi | ⑤ chegara · ⑥ yigirma o‘q |
| Ikkalasi uchun umumiy | AI da o‘qitish–test tekshiruvi va statistikada populyatsiya–namuna tekshiruvi | ⑦ maxsus suhbat |

## Qo‘lda sinaladigan modellar

| Bosqich | Model | Ko‘rinadigan narsa |
|---|---|---|
| ① | Nol gipoteza dunyosi simulyatori | Ta’siri 0 bo‘lgan dunyoda 1,000 tajriba → \|t\| ≥ 2.28 비율이 p(0.029)로 수렴 |
| ② | p-qiymat taqsimoti modeli | effekt 0 bo‘lsa p teng taqsimlanadi va 5% noto‘g‘ri chalinadi (α) |
| ③ | 1,000 tadqiqot to‘ri | asos stavka 10%, quvvat 80% bo‘lsa, “ahamiyatli”larning 36% i soxta |
| ④ | quvvat modeli | effekt haqiqatan bor bo‘lsa ham, gullar 10 tadan bo‘lsa, taxminan 81% o‘tkazib yuboriladi |
| ⑤ | effekt va namuna ajratilgan model | 10,000 ta gulli idishda 1.25 mm farq ham p = 0.0004 / 0.049 va 0.051 solishtirish |
| ⑥ | takrorlash tugmasi · yigirma o‘q | p = 0.03 ning takror topilishi taxminan 58% / 20 o‘lchovda kamida bittasi ahamiyatli 64% |
| ⑦ | test varag‘ini qayta ishlatish modeli | mahorati 70% bo‘lgan 20 modeldan 1-o‘rin 76% ko‘rindi, yangi varaqda esa 70% chiqdi |
| Bellashuv | “Ahamiyatli” natijalarning 100 tasidan haqiqiysi qaysi? | asos stavka 10% bo‘lsa 64% (fizika), 50% bo‘lsa 94% (hisobchi) → **C shartli** |

Oxirida **talqin mashqlari** (10 ta gap, to‘g‘ri/noto‘g‘ri), 16 savollik test, bilimlar indeksi (nuqta 71, bog‘liqlik 73) va ontologiya va bibliografiya to‘plami (ZIP) bor.

## Raqamlarni o‘qish qoidasi

- Ekrandagi simulyatsiya raqamlarining hammasi **tohmi o‘zgarmas, tushuntirish uchun model**, haqiqiy o‘lchov qiymatlari emas. Har bir rasmda belgi bor.
- Gul tajribasi A va B ning o‘rtacha farqi, standart og‘ish va gullar soni misol qiymatlari, t, p va intervallar shu qiymatlardan hisoblangan (t = 2.277, p = 0.0285 / t = 1.252, p = 0.227).
- Adabiy raqamlar (takrorlash loyihasi 97% → 36%, ImageNet yangi test varag‘ida 11–14 foizpunkt pasayish va h.k.) izoh raqami va pastki manba bilan keltirilgan.
- Bu repozitoriydagi materiallar o‘quv maqsadida.

## Fayllar

| Fayllar | Mazmun |
|---|---|
| `index.html` | Asosiy matn (build natijasi, yagona HTML, tashqi so‘rov — bitta shrift) |
| `src/parts/` | Asosiy matn bo‘laklari (sarlavha, 1–3 pardalar, ①–⑦ bosqichlar, bellashuv, xulosa, ma’lumot, umumiy modul, panellar) |
| `src/gen_data.py` | Bilimlar indeksi · JSON-LD · adabiyotlar ro‘yxati (CSL) · sahifa meta yaratish |
| `src/build.py` | Yig‘ish — `python3 src/build.py` bir marta ishlatilsa, `index.html` qayta yaratiladi |
| `src/sprites/pack96.js` | Personaj paketidan olingan 51 ta ifoda (96px, 204.5 KB) |
| `COVER_pv.md` | Maqola muqovasi uchun ko‘rsatma (koreyscha ko‘rsatma + ingliz tilidagi prompt + qo‘llash tartibi) |
| `IMG_pv.md` | Tasvir ishlab chiqarish spetsifikatsiyasi (muqova, xotima, eskiz) |
| `assets/img/` | Muqova, xotima, eskiz va ulashish oldindan ko‘rinish rasmlari |
| `cover_manifest.json` | Muqova va sahna rasmlari, ontologiya, tarjima tillari holati |
| `docs/REVIEW_pv.md` | Tekshiruv yozuvlari va pedagogik o‘z-o‘zini baholash |

## Rasm

| Fayllar | Kattalik | Asl panjara → kattalashtirish |
|---|---|---|
| `assets/img/cover_pv.webp` | 1920×1080 | 480×270 → ×4 (NEAREST, yo‘qotishsiz WebP) |
| `assets/img/sc_pv_outro.webp` | 1200×800 | 300×200 → ×4 |
| `assets/img/cover_pv_thumb.webp` | 810×540 | Muqova markazi 405×270 → ×2 |
| `assets/img/cover_pv_og.webp` | 960×504 | Muqova 480×252 → ×2 (ulashish oldindan ko‘rinishi) |

16-bit RPG piksel san’ati, Genspark yordamida yaratilgan. Promptlar `COVER_pv.md` va `IMG_pv.md` da.

## Litsenziya

Hujjat va kod uchun muallifga murojaat qiling. **Personajlarning (doktor, yordamchi Haru, meva pashshasi tadqiqotchisi, hisobchi bot, stajyor Sia, stajyor Moa, oshkor etilmagan X1–X3) ismi, sozlamasi va rasmlari muallif Ahn Sangsun huquqiga ega va ruxsatsiz foydalanib bo‘lmaydi.**

Asos sana 2026-11-24

---

<a id="en"></a>

# Is it right or wrong? — Understanding the p-value you always get confused about, in one go

This is a **special edition** of the lab explainer dashboard. It is a single HTML file with no external libraries, so it opens with a double-click and loads from the repository URL on GitHub Pages.

Written by Ahn Sangsun ([About](https://adminmrobo.github.io/who_am_i/who_am_i.html)) · CEO, M-Robo Inc.

**Open now:** https://adminmrobo.github.io/what_is_p_value_lab/index.en.html

## Language

This series is available in the original Korean and six translations.

- To choose: use the 🌐 language selector in the top menu or the 🌐 banner in the lower right. Your choice is remembered in the browser.
- Auto-switch: on first visit to the Korean page, if the browser language is supported, it moves you to that language version. Opening a translated address keeps that version.
- Append `?lang=en` (and so on) to the address to open it directly in that language.
- Translated files are named `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | Open now |
|---|---|---|
| 한국어 | `index.html` | [Open now](https://adminmrobo.github.io/what_is_p_value_lab/index.html) |
| English | `index.en.html` | [Open now](https://adminmrobo.github.io/what_is_p_value_lab/index.en.html) |
| 中文 | `index.zh.html` | [Open now](https://adminmrobo.github.io/what_is_p_value_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Open now](https://adminmrobo.github.io/what_is_p_value_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open now](https://adminmrobo.github.io/what_is_p_value_lab/index.uz.html) |
| Русский | `index.ru.html` | [Open now](https://adminmrobo.github.io/what_is_p_value_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open now](https://adminmrobo.github.io/what_is_p_value_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Storyline

In intern Moa's fertilizer-on-pots experiment, **p = 0.03** came out.

- **Act 1 · Intern team** — Intern Sia, Intern Moa, and assistant Haru read the result and all three misread it.
- **Act 2 · Secret team X** — X1 to X3 rush in, insisting "you're treating us as NPCs!" to set things straight, but they are wrong in a more convincing way.
- **Act 3 · Calming down** — As the two sides argue, AbaBot (calculation), the Fruit Fly Researcher (replication), and the Doctor (summary) step in and check each point one by one through seven stages of experiments.

| Who | Misconception | Correcting stage |
|---|---|---|
| Intern Sia | p is the probability the null hypothesis is true | ① The null-hypothesis world |
| Assistant Haru | α of 5% is the probability the conclusion is wrong | ② 5% alarm · ③ 1,000 studies |
| Intern Moa | If not significant, there is no effect | ④ The effect that was missed |
| Secret X1 | The smaller p, the bigger the effect | ⑤ Effect size and sample size |
| Secret X2 | 1 − p is the replication probability | ⑥ The replicate button |
| Secret X3 | 0.049 passes, and measuring twenty times, one always gets caught | ⑤ The threshold · ⑥ Twenty darts |
| Both | AI training/test validation and statistical population/sample validation | ⑦ Special roundtable |

## Models you can touch

| Step | Model | What you see |
|---|---|---|
| ① | Null-world simulator | 1,000 experiments in a world with effect 0 → \|t\| ≥ 2.28 비율이 p(0.029)로 수렴 |
| ② | p-value distribution model | With zero effect, p spreads evenly and 5% rings falsely (α) |
| ③ | Grid of 1,000 studies | With base rate 10% and power 80%, 36% of 'significant' results are false |
| ④ | Power model | Even with a real effect, at 10 pots per group about 81% are missed |
| ⑤ | Effect and sample separation model | With 10,000 pots, even a 1.25 mm difference gives p = 0.0004 / comparing 0.049 and 0.051 |
| ⑥ | Replicate button · twenty darts | Replication probability of p = 0.03 is about 58% / at least one significant in 20 measurements 64% |
| ⑦ | Test set reuse model | Of 20 models with 70% skill, the top one appeared at 76%, then fell to 70% on a new test set |
| Showdown | Of 100 "significant" results, how many are real? | With base rate 10%, 64% (Fruit Fly); at 50%, 94% (AbaBot) → **C conditional** |

At the end there is an **interpretation workbench** (10 statements, true/false), a 16-question quiz, a knowledge index (71 nodes, 73 relations), and an ontology & bibliography package (ZIP).

## Rules for reading the numbers

- All simulation figures on screen are **illustrative models with fixed seeds**, not real measurements. Each canvas carries a stamp to that effect.
- The average difference, standard deviation, and pot counts for fertilizer experiments A and B are example values; t, p, and intervals were calculated from them (t = 2.277, p = 0.0285 / t = 1.252, p = 0.227).
- Literature figures (for example, reproducibility project 97% → 36%, ImageNet drop of 11–14 points on a new test set) carry footnote numbers and sources in the footer.
- The materials in this repository are for educational use.

## Files

| Files | Content |
|---|---|
| `index.html` | Body (build output, single HTML, one external request for a font) |
| `src/parts/` | Body fragments (header, Acts 1–3, stages ①–⑦, showdown, summary, data, shared module, panels) |
| `src/gen_data.py` | Generation of knowledge index, JSON-LD, bibliography (CSL), and page metadata |
| `src/build.py` | Assembly — a single `python3 src/build.py` rebuilds `index.html` |
| `src/sprites/pack96.js` | 51 expressions extracted from the character pack (96px, 204.5 KB) |
| `COVER_pv.md` | Cover instruction for the post (Korean instructions + English prompt + update procedure) |
| `IMG_pv.md` | Image production spec (cover, outro, thumbnail) |
| `assets/img/` | Cover, outro, thumbnail, and share preview images |
| `cover_manifest.json` | Cover and scene art, ontology, translation language status |
| `docs/REVIEW_pv.md` | Review log and self-scoring of teaching method |

## Figure

| Files | Size | Original grid → enlarged |
|---|---|---|
| `assets/img/cover_pv.webp` | 1920×1080 | 480×270 → ×4 (NEAREST, lossless WebP) |
| `assets/img/sc_pv_outro.webp` | 1200×800 | 300×200 → ×4 |
| `assets/img/cover_pv_thumb.webp` | 810×540 | Center of cover 405×270 → ×2 |
| `assets/img/cover_pv_og.webp` | 960×504 | Cover 480×252 → ×2 (share preview) |

16-bit RPG pixel art, produced with Genspark. Prompts are in `COVER_pv.md` and `IMG_pv.md`.

## License

For documents and code, please contact the author. **The names, settings, and artwork of the characters (the Doctor, assistant Haru, Fruit Fly Researcher, AbaBot, Intern Sia, Intern Moa, Secret X1–X3) belong to the copyright holder, Ahn Sangsun, and may not be used without permission.**

As of 2026-11-24

---

<a id="zh"></a>

# 到底是对还是错？——每次都混淆的 p-value，一次弄懂

这是实验室解说仪表盘的**特别篇**。这是不依赖外部库的单一 HTML 文件，双击即可打开，在 GitHub Pages 上也可以直接用仓库地址打开。

文章 · 安相善（[简介](https://adminmrobo.github.io/who_am_i/who_am_i.html)） · M-Robo 公司 CEO

**直接查看：** https://adminmrobo.github.io/what_is_p_value_lab/index.zh.html

## 语言

本系列有韩语原版和 6 个外语版本。

- 选择方法：在页面顶部菜单的 🌐 语言选择框或右下角的 🌐 横幅中选择。所选语言会保存在浏览器中。
- 自动切换：首次进入韩语页面时，如果浏览器语言是受支持的语言，会切换到该语言版本。通过译文地址进入则直接打开。
- 在地址末尾加上 `?lang=en` 等即可直接以该语言打开。
- 语言版文件名的格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/what_is_p_value_lab/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/what_is_p_value_lab/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/what_is_p_value_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/what_is_p_value_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/what_is_p_value_lab/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/what_is_p_value_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/what_is_p_value_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 剧情

在实习生茉雅的花盆肥料实验中，得到了 **p = 0.03**。

- **第一幕 · 实习生组** — 实习生西娅、实习生茉雅、助手 Haru 读取结果，三人都读错了。
- **第二幕 · 未公开 X 组** — X1~X3 说“你们把我们当 NPC 无视吗”，冲去纠正，却以更有说服力的方式出错。
- **第三幕 · 平息** — 两组争执时，算盘宝（计算）、果蝇研究员（重现）、博士（整理）出面劝阻，并通过七步实验逐一核实。

| 人物 | 误解 | 纠正的步骤 |
|---|---|---|
| 实习生西娅 | p 是零假设为真的概率 | ① 零假设的世界 |
| 助手哈鲁 | α 5% 是结论出错的概率 | ② 5%警报 · ③ 1,000项研究 |
| 实习生茉雅 | 不显著就说明没有效果 | ④ 漏掉的效果 |
| 未公开 X1 | p 越小，效果越大 | ⑤ 效果大小与样本大小 |
| 未公开 X2 | 1 − p 就是重现概率 | ⑥ 重现按钮 |
| 未公开 X3 | 0.049 合格，测二十次总会有一个中 | ⑤ 门槛 · ⑥ 二十支飞镖 |
| 全部 | AI 的训练·测试验证与统计的总体·样本验证 | ⑦ 特别对谈 |

## 可直接操作的模型

| 步骤 | 模型 | 可见内容 |
|---|---|---|
| ① | 零假设世界模拟器 | 效应为0的世界里做1,000次实验 → \|t\| ≥ 2.28 비율이 p(0.029)로 수렴 |
| ② | p 值分布模型 | 效果为 0 时 p 均匀分散，5% 会错误拉响（α） |
| ③ | 1,000项研究方格 | 基础率 10%、检定力 80% 时，“显著”中有 36% 是假的 |
| ④ | 检定力模型 | 即使效果真实存在，每组 10 个花盆时约有 81% 被漏掉 |
| ⑤ | 效果·样本分离模型 | 每组10,000盆的话，1.25mm的差距也是p = 0.0004 / 对比0.049与0.051 |
| ⑥ | 重现按钮 · 二十支飞镖 | p = 0.03 的重现概率约 58% / 测量 20 次中至少一个显著 64% |
| ⑦ | 试卷复用模型 | 实力 70% 的 20 个模型中第 1 名在试卷上显示为 76%，在新试卷上变为 70% |
| 对决 | 100 个“显著”结果中，真实的有多少？ | 基础率 10% 时为 64%（果蝇），50% 时为 94%（算盘宝）→ **C 有条件** |

最后有**解读练习台**（10 句判断对错）、16 道测验题、知识索引（节点 71·关系 73）以及本体·文献包（ZIP）。

## 读数字的规则

- 画面中的模拟数值都是**固定随机种子的说明用模型**，并非实际测量值。每个画布都标有印章。
- 花盆实验 A·B 的平均差、标准差和花盆数为示例值，t、p、区间由这些值计算（t = 2.277，p = 0.0285 / t = 1.252，p = 0.227）。
- 文献数值（重现项目 97% → 36%，ImageNet 新试卷下降 11~14 个百分点等）附有脚注编号和页脚出处。
- 本仓库的资料仅供教学使用。

## 文件

| 文件 | 内容 |
|---|---|
| `index.html` | 正文（构建产物，单一 HTML，外部请求仅一个字体） |
| `src/parts/` | 正文片段（头部·第 1~3 幕·①~⑦步骤·对决·总结·数据·公共模块·面板） |
| `src/gen_data.py` | 生成知识索引·JSON-LD·参考文献（CSL）·页面元数据 |
| `src/build.py` | 组装 — 运行一次 `python3 src/build.py` 即可重新生成 `index.html` |
| `src/sprites/pack96.js` | 从角色包提取的 51 种表情（96px，204.5 KB） |
| `COVER_pv.md` | 文章封面指令（韩语指令 + 英文提示词 + 修改流程） |
| `IMG_pv.md` | 图像制作说明（封面·结尾·缩略图） |
| `assets/img/` | 封面·结尾·缩略图·分享预览图 |
| `cover_manifest.json` | 封面·场景图，本体，翻译语言现状 |
| `docs/REVIEW_pv.md` | 检查记录与教学方法自评 |

## 图

| 文件 | 尺寸 | 原始网格 → 放大 |
|---|---|---|
| `assets/img/cover_pv.webp` | 1920×1080 | 480×270 → ×4（NEAREST，无损 WebP） |
| `assets/img/sc_pv_outro.webp` | 1200×800 | 300×200 → ×4 |
| `assets/img/cover_pv_thumb.webp` | 810×540 | 封面中央 405×270 → ×2 |
| `assets/img/cover_pv_og.webp` | 960×504 | 封面 480×252 → ×2（分享预览） |

16 位 RPG 像素风，由 Genspark 制作。提示词见 `COVER_pv.md`、`IMG_pv.md`。

## 许可

文档与代码请咨询作者。**角色（博士、助手 Haru、果蝇研究员、算盘宝、实习生西娅、实习生茉雅、未公开 X1~X3）的名称、设定与画作的著作权归作者安相善所有，未经许可不得使用。**

截至 2026-11-24

---

<a id="ja"></a>

# 合っているのか、間違っているのか？ — いつも混乱する p-value を一度で理解する

研究室解説ダッシュボードの**特別編**です。外部ライブラリのない単一の HTML ファイルなので、ダブルクリックでそのまま開き、GitHub Pages ではリポジトリのアドレスからそのまま開けます。

文・Ahn Sangsun ([紹介](https://adminmrobo.github.io/who_am_i/who_am_i.html)) · (株)M-Robo 代表

**今すぐ見る:** https://adminmrobo.github.io/what_is_p_value_lab/index.ja.html

## 言語

このシリーズは韓国語の原本と外国語版 6 つで見られます。

- 選び方: 画面最上部のメニューの 🌐 言語選択ボックスか、右下の 🌐 バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え: 韓国語ページに初めて来たとき、ブラウザの言語が対応言語なら、その言語版へ移ります。翻訳版のアドレスから入った場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐ開きます。
- 言語版ファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | 今すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [今すぐ見る](https://adminmrobo.github.io/what_is_p_value_lab/index.html) |
| English | `index.en.html` | [今すぐ見る](https://adminmrobo.github.io/what_is_p_value_lab/index.en.html) |
| 中文 | `index.zh.html` | [今すぐ見る](https://adminmrobo.github.io/what_is_p_value_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [今すぐ見る](https://adminmrobo.github.io/what_is_p_value_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [今すぐ見る](https://adminmrobo.github.io/what_is_p_value_lab/index.uz.html) |
| Русский | `index.ru.html` | [今すぐ見る](https://adminmrobo.github.io/what_is_p_value_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [今すぐ見る](https://adminmrobo.github.io/what_is_p_value_lab/index.vi.html) |
<!-- /i18n:langtable -->

## あらすじ

インターンのモアが行った肥料と鉢の実験で **p = 0.03** が出ました。

- **第 1 幕 · インターン班** — インターンのシア、インターンのモア、助手のハルが結果を読み、三人とも誤って読みます。
- **第 2 幕 · 未公開 X 班** — X1〜X3 が「俺たちを NPC扱いするのか」と正しに出てきますが、もっともらしく間違えます。
- **第 3 幕 · 鎮静** — 二つの班が争うと、アバボット (計算)、フルーツ蠅の研究員 (再現)、博士 (整理) が止め、七段階の実験で一つずつ確かめます。

| 誰 | 誤解 | 正す段階 |
|---|---|---|
| インターンのシア | p は帰無仮説が正しい確率 | ① 帰無仮説の世界 |
| 助手のハル | α 5% は結論が誤る確率 | ② 5%の警報 · ③ 研究1,000本 |
| インターンのモア | 有意でなければ効果はない | ④ 捉えられなかった効果 |
| 未公開 X1 | pが小さいほど効果が大きい | ⑤ 効果の大きさと標本の大きさ |
| 未公開 X2 | 1 − p は再現確率 | ⑥ 再現ボタン |
| 未公開 X3 | 0.049は合格、二十個測れば一つは引っかかる | ⑤ 境界線 · ⑥ ダーツ二十本 |
| すべて | AI の学習・テストの検証と統計の母集団・標本の検証 | ⑦ 特別対談 |

## 直接触れるモデル

| 段階 | モデル | 見えるもの |
|---|---|---|
| ① | 帰無仮説の世界シミュレーター | 効果0の世界で実験1,000回 → \|t\| ≥ 2.28 비율이 p(0.029)로 수렴 |
| ② | p 値の分布モデル | 効果 0 なら p は一様に散らばり、5% が誤って鳴る (α) |
| ③ | 研究1,000本のグリッド | 基礎率 10%・検出力 80% なら「有意」の 36% が偽 |
| ④ | 検出力モデル | 効果が本当にあっても鉢 10 個ずつなら約 81% を見逃す |
| ⑤ | 効果・標本分離モデル | 鉢植え10,000個なら、1.25mmの差でもp = 0.0004 / 0.049と0.051の比較 |
| ⑥ | 再現ボタン · ダーツ二十本 | p = 0.03 の再現確率 約 58% / 測定 20 個のうち一つ以上有意 64% |
| ⑦ | 試験紙の再利用モデル | 実力 70% のモデル 20 個中の 1 位が 76% に見え、新しい試験紙で 70% に |
| 対決 | 「有意」な結果 100 個のうち本物は？ | 基礎率 10% なら 64% (フルーツ蠅)、50% なら 94% (アバボット) → **C 条件付き** |

最後に**解釈の練習帳** (文 10 個の ○×)、確認クイズ 16 問、知識索引 (点 71・関係 73)、オントロジー・書誌パッケージ (ZIP) があります。

## 数字の読み方のルール

- 画面のシミュレーション数値はすべて**シードを固定した説明用のモデル**で、実際の測定値ではありません。キャンバスごとにスタンプが付いています。
- 鉢実験 A・B の平均の差・標準偏差・鉢の数は例示値で、t・p・区間はその値から計算しました (t = 2.277, p = 0.0285 / t = 1.252, p = 0.227)。
- 文献の数値 (再現プロジェクト 97% → 36%、ImageNet の新しいテストで 11〜14%p 低下 など) には脚注番号と末尾の出典が付いています。
- このリポジトリの資料は教育用です。

## ファイル

| ファイル | 内容 |
|---|---|
| `index.html` | 本文 (ビルド結果、単一 HTML、外部リクエストはフォント一つ) |
| `src/parts/` | 本文の断片 (頭・1〜3 幕・①〜⑦段階・対決・整理・データ・共通モジュール・パネル) |
| `src/gen_data.py` | 知識索引・JSON-LD・参考文献 (CSL)・ページメタの生成 |
| `src/build.py` | 組み立て — `python3 src/build.py` を一度実行すると `index.html` が作り直されます |
| `src/sprites/pack96.js` | キャラクターパックから切り出した表情 51 種 (96px, 204.5 KB) |
| `COVER_pv.md` | 記事の表紙の指示文 (韓国語の指示 + 英語のプロンプト + 反映手順) |
| `IMG_pv.md` | 画像制作の仕様書 (表紙・アウトロ・サムネイル) |
| `assets/img/` | 表紙・アウトロ・サムネイル・共有プレビューの絵 |
| `cover_manifest.json` | 表紙・場面の絵、オントロジー、翻訳言語の状況 |
| `docs/REVIEW_pv.md` | 点検の記録と教授法の自己採点 |

## 図

| ファイル | 大きさ | 元の格子 → 拡大 |
|---|---|---|
| `assets/img/cover_pv.webp` | 1920×1080 | 480×270 → ×4 (NEAREST, 無損失 WebP) |
| `assets/img/sc_pv_outro.webp` | 1200×800 | 300×200 → ×4 |
| `assets/img/cover_pv_thumb.webp` | 810×540 | 表紙の中央 405×270 → ×2 |
| `assets/img/cover_pv_og.webp` | 960×504 | 表紙 480×252 → ×2 (共有プレビュー) |

16 ビット RPG ドット絵、Genspark で制作。プロンプトは `COVER_pv.md`、`IMG_pv.md` にあります。

## ライセンス

文書とコードは著者にお問い合わせください。**キャラクター (博士・助手のハル・フルーツ蠅の研究員・アバボット・インターンのシア・インターンのモア・未公開 X1〜X3) の名前・設定・絵は著作権者の Ahn Sangsun に帰属し、許可なく使用することはできません。**

基準時点 2026-11-24

---

<a id="uz"></a>

# Bu haqiqatmi yoki yo‘qmi? — har safar chalkashadigan p-value ni bir marta tushunish

Tadqiqot laboratoriyasi tushuntirish dashbordining **maxsus sonidir**. Tashqi kutubxonasiz yagona HTML fayl, shuning uchun ikki marta bosish bilan ochiladi, GitHub Pages da esa repozitoriy manzili orqali ochiladi.

Matn · Ahn Sangsun ([tanishtiruv](https://adminmrobo.github.io/who_am_i/who_am_i.html)) · (MChJ) M-Robo rahbari

**To‘g‘ridan-to‘g‘ri ochish:** https://adminmrobo.github.io/what_is_p_value_lab/index.uz.html

## Til

Bu seriya koreys asl nusxasi va 6 ta chet el tilidagi nashri bilan o‘qiladi.

- Tanlash: yuqori menyudagi 🌐 til tanlash kutisi yoki pastki o‘ng burchakdagi 🌐 banner orqali. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik o‘tish: koreyscha sahifaga birinchi marta kirilganda, brauzer tili qo‘llab-quvvatlansa, o‘sha tildagi nashrga o‘tiladi. Tarjima manzili bilan kirilsa, o‘sha holatda ochiladi.
- Manzil oxiriga `?lang=en` kabi qo‘shsangiz, o‘sha tilda to‘g‘ridan-to‘g‘ri ochiladi.
- Tildagi fayl nomi `nom.tilkodi.html` ko‘rinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | To‘g‘ridan-to‘g‘ri ochish |
|---|---|---|
| 한국어 | `index.html` | [To‘g‘ridan-to‘g‘ri ochish](https://adminmrobo.github.io/what_is_p_value_lab/index.html) |
| English | `index.en.html` | [To‘g‘ridan-to‘g‘ri ochish](https://adminmrobo.github.io/what_is_p_value_lab/index.en.html) |
| 中文 | `index.zh.html` | [To‘g‘ridan-to‘g‘ri ochish](https://adminmrobo.github.io/what_is_p_value_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [To‘g‘ridan-to‘g‘ri ochish](https://adminmrobo.github.io/what_is_p_value_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [To‘g‘ridan-to‘g‘ri ochish](https://adminmrobo.github.io/what_is_p_value_lab/index.uz.html) |
| Русский | `index.ru.html` | [To‘g‘ridan-to‘g‘ri ochish](https://adminmrobo.github.io/what_is_p_value_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [To‘g‘ridan-to‘g‘ri ochish](https://adminmrobo.github.io/what_is_p_value_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Syujet

Stajyor Moaning o‘g‘it tajribasida **p = 0.03** chiqdi.

- **1-pardа · Stajyorlar jamoasi** — stajyor Sia, stajyor Moa va yordamchi Haru natijani o‘qiydi va uchalasi ham noto‘g‘ri o‘qiydi.
- **2-pardа · Oshkor etilmagan X jamoasi** — X1–X3 “bizni NPC deb mensimaysizmi?” deb tuzatishga chiqadi, lekin yanada ishonarli xato qiladi.
- **3-pardа · Tinchlanish** — ikki tomon tortishganda, hisobchi bot (hisob), meva pashshasi tadqiqotchisi (takror) va doktor (xulosa) ajratadi va yetti bosqichli tajriba bilan birma-bir tekshiriladi.

| Kim | Xato | Tuzatish bosqichi |
|---|---|---|
| Stajyor Sia | p — nol gipoteza to‘g‘ri bo‘lish ehtimoli | ① nol gipotezaning dunyosi |
| Yordamchi Haru | α 5% — xulosa xato bo‘lish ehtimoli | ② 5% signal · ③ 1,000 ta tadqiqot |
| Stajyor Moa | Ahamiyatsiz bo‘lsa, effekt yo‘q | ④ o‘tkazib yuborilgan effekt |
| Maxfiy X1 | p qancha kichik boʻlsa, effekt shuncha katta | ⑤ effekt kattaligi va namuna hajmi |
| Maxfiy X2 | 1 − p — takror topilish ehtimoli | ⑥ takrorlash tugmasi |
| Maxfiy X3 | 0.049 o‘tdi, yigirmata o‘lchovda bittasi ilinadi | ⑤ chegara · ⑥ yigirma o‘q |
| Ikkalasi uchun umumiy | AI da o‘qitish–test tekshiruvi va statistikada populyatsiya–namuna tekshiruvi | ⑦ maxsus suhbat |

## Qo‘lda sinaladigan modellar

| Bosqich | Model | Ko‘rinadigan narsa |
|---|---|---|
| ① | Nol gipoteza dunyosi simulyatori | Ta’siri 0 bo‘lgan dunyoda 1,000 tajriba → \|t\| ≥ 2.28 비율이 p(0.029)로 수렴 |
| ② | p-qiymat taqsimoti modeli | effekt 0 bo‘lsa p teng taqsimlanadi va 5% noto‘g‘ri chalinadi (α) |
| ③ | 1,000 tadqiqot to‘ri | asos stavka 10%, quvvat 80% bo‘lsa, “ahamiyatli”larning 36% i soxta |
| ④ | quvvat modeli | effekt haqiqatan bor bo‘lsa ham, gullar 10 tadan bo‘lsa, taxminan 81% o‘tkazib yuboriladi |
| ⑤ | effekt va namuna ajratilgan model | 10,000 ta gulli idishda 1.25 mm farq ham p = 0.0004 / 0.049 va 0.051 solishtirish |
| ⑥ | takrorlash tugmasi · yigirma o‘q | p = 0.03 ning takror topilishi taxminan 58% / 20 o‘lchovda kamida bittasi ahamiyatli 64% |
| ⑦ | test varag‘ini qayta ishlatish modeli | mahorati 70% bo‘lgan 20 modeldan 1-o‘rin 76% ko‘rindi, yangi varaqda esa 70% chiqdi |
| Bellashuv | “Ahamiyatli” natijalarning 100 tasidan haqiqiysi qaysi? | asos stavka 10% bo‘lsa 64% (fizika), 50% bo‘lsa 94% (hisobchi) → **C shartli** |

Oxirida **talqin mashqlari** (10 ta gap, to‘g‘ri/noto‘g‘ri), 16 savollik test, bilimlar indeksi (nuqta 71, bog‘liqlik 73) va ontologiya va bibliografiya to‘plami (ZIP) bor.

## Raqamlarni o‘qish qoidasi

- Ekrandagi simulyatsiya raqamlarining hammasi **tohmi o‘zgarmas, tushuntirish uchun model**, haqiqiy o‘lchov qiymatlari emas. Har bir rasmda belgi bor.
- Gul tajribasi A va B ning o‘rtacha farqi, standart og‘ish va gullar soni misol qiymatlari, t, p va intervallar shu qiymatlardan hisoblangan (t = 2.277, p = 0.0285 / t = 1.252, p = 0.227).
- Adabiy raqamlar (takrorlash loyihasi 97% → 36%, ImageNet yangi test varag‘ida 11–14 foizpunkt pasayish va h.k.) izoh raqami va pastki manba bilan keltirilgan.
- Bu repozitoriydagi materiallar o‘quv maqsadida.

## Fayllar

| Fayllar | Mazmun |
|---|---|
| `index.html` | Asosiy matn (build natijasi, yagona HTML, tashqi so‘rov — bitta shrift) |
| `src/parts/` | Asosiy matn bo‘laklari (sarlavha, 1–3 pardalar, ①–⑦ bosqichlar, bellashuv, xulosa, ma’lumot, umumiy modul, panellar) |
| `src/gen_data.py` | Bilimlar indeksi · JSON-LD · adabiyotlar ro‘yxati (CSL) · sahifa meta yaratish |
| `src/build.py` | Yig‘ish — `python3 src/build.py` bir marta ishlatilsa, `index.html` qayta yaratiladi |
| `src/sprites/pack96.js` | Personaj paketidan olingan 51 ta ifoda (96px, 204.5 KB) |
| `COVER_pv.md` | Maqola muqovasi uchun ko‘rsatma (koreyscha ko‘rsatma + ingliz tilidagi prompt + qo‘llash tartibi) |
| `IMG_pv.md` | Tasvir ishlab chiqarish spetsifikatsiyasi (muqova, xotima, eskiz) |
| `assets/img/` | Muqova, xotima, eskiz va ulashish oldindan ko‘rinish rasmlari |
| `cover_manifest.json` | Muqova va sahna rasmlari, ontologiya, tarjima tillari holati |
| `docs/REVIEW_pv.md` | Tekshiruv yozuvlari va pedagogik o‘z-o‘zini baholash |

## Rasm

| Fayllar | Kattalik | Asl panjara → kattalashtirish |
|---|---|---|
| `assets/img/cover_pv.webp` | 1920×1080 | 480×270 → ×4 (NEAREST, yo‘qotishsiz WebP) |
| `assets/img/sc_pv_outro.webp` | 1200×800 | 300×200 → ×4 |
| `assets/img/cover_pv_thumb.webp` | 810×540 | Muqova markazi 405×270 → ×2 |
| `assets/img/cover_pv_og.webp` | 960×504 | Muqova 480×252 → ×2 (ulashish oldindan ko‘rinishi) |

16-bit RPG piksel san’ati, Genspark yordamida yaratilgan. Promptlar `COVER_pv.md` va `IMG_pv.md` da.

## Litsenziya

Hujjat va kod uchun muallifga murojaat qiling. **Personajlarning (doktor, yordamchi Haru, meva pashshasi tadqiqotchisi, hisobchi bot, stajyor Sia, stajyor Moa, oshkor etilmagan X1–X3) ismi, sozlamasi va rasmlari muallif Ahn Sangsun huquqiga ega va ruxsatsiz foydalanib bo‘lmaydi.**

Asos sana 2026-11-24

---

<a id="ru"></a>

# Верно или неверно? — p-value, которое всегда путает, разобранное за один раз

Специальный выпуск лабораторного обзора. Это один HTML-файл без внешних библиотек: открывается двойным щелчком и работает на GitHub Pages по адресу репозитория.

Автор: Ан Сансун ([о себе](https://adminmrobo.github.io/who_am_i/who_am_i.html)) · генеральный директор M-Robo

**Открыть сразу:** https://adminmrobo.github.io/what_is_p_value_lab/index.ru.html

## Язык

Этот цикл доступен на корейском оригинале и на шести переводах.

- Выбор: в верхнем меню выберите поле 🌐 или баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автопереход: при первом открытии корейской страницы, если язык браузера поддерживается, открывается перевод на этот язык. Если вы зашли по адресу перевода, он откроется как есть.
- Добавьте в конец адреса `?lang=en` (или другой код), чтобы открыть сразу на нужном языке.
- Файлы переводов называются `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/what_is_p_value_lab/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/what_is_p_value_lab/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/what_is_p_value_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/what_is_p_value_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/what_is_p_value_lab/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/what_is_p_value_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/what_is_p_value_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Сюжет

В эксперименте стажёра Моа с удобрением для горшков получилось **p = 0,03**.

- **Акт 1 · команда стажёров** — стажёрка Сия, стажёрка Моа и ассистент Хару читают результат и все трое читают его неправильно.
- **Акт 2 · команда X (Секрет)** — X1–X3 считают, что над ними насмехаются, и выходят поправить, но ошибаются ещё убедительнее.
- **Акт 3 · успокоение** — когда две команды спорят, АбаБот (расчёты), Исследователь-дрозофила (воспроизведение) и Доктор (итог) их останавливают, и семь шагов экспериментов проверяют всё по очереди.

| Кто | Заблуждение | Шаг исправления |
|---|---|---|
| Стажёрка Сия | p — вероятность, что нулевая гипотеза верна | ① Мир нулевой гипотезы |
| Ассистент Хару | α 5% — вероятность ошибиться в выводе | ② Тревога при 5% · ③ 1000 исследований |
| Стажёрка Моа | Не значимо — значит, эффекта нет | ④ Пропущенный эффект |
| Секрет X1 | Чем меньше p, тем больше эффект | ⑤ Величина эффекта и размер выборки |
| Секрет X2 | 1 − p — вероятность повторения | ⑥ Кнопка повтора |
| Секрет X3 | 0.049 — зачёт, двадцать признаков — один обязательно «сработает» | ⑤ Порог · ⑥ Двадцать дротиков |
| Общее | Проверка ИИ на обучении и тесте и проверка статистики на генеральной совокупности и выборке | ⑦ Особая беседа |

## Модели, которыми можно управлять

| Шаг | Модель | Что видно |
|---|---|---|
| ① | Симулятор мира нулевой гипотезы | 1000 экспериментов в мире с нулевым эффектом → \|t\| ≥ 2.28 비율이 p(0.029)로 수렴 |
| ② | Модель распределения p-значений | При эффекте 0 p равномерно разбросано, и 5% срабатывают ложно (α) |
| ③ | Решётка из 1000 исследований | При базовой доле 10% и мощности 80% 36% «значимых» — ложные |
| ④ | Модель мощности | Даже при настоящем эффекте с 10 горшками на группу пропускается около 81% |
| ⑤ | Модель с разделением эффекта и выборки | При 10 000 горшков даже разница в 1,25 мм даёт p = 0.0004 / Сравнение 0.049 и 0.051 |
| ⑥ | Кнопка повтора · двадцать дротиков | p = 0,03 — вероятность повтора около 58% / хотя бы один значимый из 20 замеров 64% |
| ⑦ | Модель повторного использования теста | Лучший из 20 моделей с истинными способностями 70% показал 76%, а на новой контрольной — 70% |
| Поединок | Из 100 «значимых» результатов сколько настоящих? | При базовой доле 10% — 64% (дрозофила), при 50% — 94% (АбаБот) → **C условно** |

В конце — **рабочая тетрадь по интерпретации** (10 утверждений верно/неверно), 16 вопросов для проверки, указатель знаний (точки 71, связи 73) и пакет онтологии и библиографии (ZIP).

## Правила чтения цифр

- Цифры симуляций на экране — **пояснительная модель с фиксированным seed**, а не реальные измерения. На каждом холсте есть отметка.
- Средняя разница, стандартное отклонение и число горшков в экспериментах A и B с горшками — примерные значения, а t, p и интервалы рассчитаны по ним (t = 2.277, p = 0.0285 / t = 1.252, p = 0.227).
- Литературные цифры (проект воспроизводимости 97% → 36%, падение на новой контрольной ImageNet на 11–14 п.п. и др.) сопровождаются номерами сносок и источниками внизу страницы.
- Материалы этого репозитория предназначены для обучения.

## Файлы

| Файлы | Содержание |
|---|---|
| `index.html` | Текст (результат сборки, один HTML, внешний запрос только для шрифта) |
| `src/parts/` | Фрагменты текста (шапка · акты 1–3 · шаги ①–⑦ · поединок · итог · данные · общие модули · панели) |
| `src/gen_data.py` | Генерация указателя знаний · JSON-LD · списка литературы (CSL) · метаданных страницы |
| `src/build.py` | Сборка — одна команда `python3 src/build.py` пересоздаёт `index.html` |
| `src/sprites/pack96.js` | 51 выражение персонажей, вырезанное из пакета (96px, 204,5 КБ) |
| `COVER_pv.md` | Инструкция для обложки статьи (русская инструкция + английский промпт + порядок внесения изменений) |
| `IMG_pv.md` | Спецификация для изображений (обложка, финал, миниатюра) |
| `assets/img/` | Картинки обложки, финала, миниатюры и превью для шаринга |
| `cover_manifest.json` | Обложка, сценовые картинки, онтология, статус языков перевода |
| `docs/REVIEW_pv.md` | Журнал проверок и самооценка методики преподавания |

## Рисунок

| Файлы | Размер | Исходная сетка → увеличение |
|---|---|---|
| `assets/img/cover_pv.webp` | 1920×1080 | 480×270 → ×4 (NEAREST, WebP без потерь) |
| `assets/img/sc_pv_outro.webp` | 1200×800 | 300×200 → ×4 |
| `assets/img/cover_pv_thumb.webp` | 810×540 | Центр обложки 405×270 → ×2 |
| `assets/img/cover_pv_og.webp` | 960×504 | Обложка 480×252 → ×2 (превью для шаринга) |

Пиксель-арт в стиле 16-битной RPG, создан в Genspark. Промпты — в `COVER_pv.md` и `IMG_pv.md`.

## Лицензия

По документам и коду обращайтесь к автору. **Имена, описания и изображения персонажей (Доктор, ассистент Хару, Исследователь-дрозофила, АбаБот, стажёрка Сия, стажёрка Моа, Секрет X1–X3) принадлежат правообладателю Ан Сансуну и не могут использоваться без разрешения.**

Дата среза 2026-11-24

---

<a id="vi"></a>

# Đúng hay sai? — Giải thích p-value một lần cho rõ, dù bạn đã nhầm nó nhiều lần

Đây là **bản đặc biệt** của dashboard giải thích Phòng thí nghiệm. Là một tệp HTML đơn không cần thư viện ngoài, nên mở bằng cách nhấp đúp và trên GitHub Pages có thể mở bằng đường dẫn kho lưu trữ.

Bài viết · Ahn Sangsun ([Giới thiệu](https://adminmrobo.github.io/who_am_i/who_am_i.html)) · Giám đốc điều hành M-Robo

**Xem ngay:** https://adminmrobo.github.io/what_is_p_value_lab/index.vi.html

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và 6 bản dịch.

- Cách chọn: chọn ở hộp 🌐 Ngôn ngữ trên menu cùng đầu trang hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn được trình duyệt ghi nhớ.
- Tự động chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt được hỗ trợ thì chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay bằng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mã-ngôn-ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/what_is_p_value_lab/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/what_is_p_value_lab/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/what_is_p_value_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/what_is_p_value_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/what_is_p_value_lab/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/what_is_p_value_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/what_is_p_value_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Tóm tắt nội dung

Trong thí nghiệm phân bón chậu của thực tập sinh Moa, đã có **p = 0,03**.

- **Hồi 1 · Nhóm thực tập** — Thực tập sinh Sia, thực tập sinh Moa và trợ lý Haru đọc kết quả và cả ba đều đọc sai.
- **Hồi 2 · Nhóm X bí mật** — X1~X3 kéo đến đính chính vì "coi chúng tôi là NPC à?", nhưng lại sai một cách thuyết phục hơn.
- **Hồi 3 · Hạ nhiệt** — Khi hai bên cãi nhau, AbaBot (tính toán), Nhà nghiên cứu Ruồi giấm (tái lập) và Tiến sĩ (tổng kết) can ngăn, rồi bảy bước thí nghiệm kiểm chứng từng điểm.

| Ai | Hiểu lầm | Bước đính chính |
|---|---|---|
| Thực tập sinh Sia | p là xác suất giả thuyết vô hiệu đúng | ① Thế giới của giả thuyết vô hiệu |
| Trợ lý Haru | α 5% là xác suất kết luận sai | ② Báo động 5% · ③ 1.000 nghiên cứu |
| Thực tập sinh Moa | Không có ý nghĩa thì không có hiệu ứng | ④ Hiệu ứng bị bỏsót |
| X1 chưa công bố | p càng nhỏ thì hiệu ứng càng lớn | ⑤ Kích thước hiệu ứng và cỡ mẫu |
| X2 chưa công bố | 1 − p là xác suất tái lập | ⑥ Nút tái lập |
| X3 chưa công bố | 0.049 là đậu, đo hai mươi cái thì sẽ vướng một cái | ⑤ Ngưỡng · ⑥ Hai mươi lần ném phi tiêu |
| Tất cả | Kiểm chứng huấn luyện–kiểm tra của AI và kiểm định tổng thể–mẫu của thống kê | ⑦ Đối thoại đặc biệt |

## Mô hình để tự thao tác

| Bước | Mô hình | Thứ hiển thị |
|---|---|---|
| ① | Bộ mô phỏng thế giới giả thuyết vô hiệu | Thí nghiệm 1.000 lần trong thế giới hiệu ứng 0 → \|t\| ≥ 2.28 비율이 p(0.029)로 수렴 |
| ② | Mô hình phân bố p-value | Khi hiệu ứng là 0, p phân tán đều và 5% báo động sai (α) |
| ③ | Lưới 1.000 nghiên cứu | Tỉ lệ nền 10%, power 80% thì 36% kết quả "có ý nghĩa" là giả |
| ④ | Mô hình power | Dù hiệu ứng thật tồn tại, với 10 chậu mỗi nhóm thì bỏ sót khoảng 81% |
| ⑤ | Mô hình tách hiệu ứng và cỡ mẫu | Với 10.000 chậu, chênh lệch 1.25 mm cũng cho p = 0.0004 / so sánh 0.049 và 0.051 |
| ⑥ | Nút tái lập · hai mươi lần ném phi tiêu | Xác suất tái lập của p = 0,03 khoảng 58% / có ít nhất một kết quả có ý nghĩa trong 20 phép đo là 64% |
| ⑦ | Mô hình tái dùng đề thi | Hạng nhất trong 20 mô hình có năng lực 70% hiện 76%, rồi trên đề mới còn 70% |
| Đối đầu | Trong 100 kết quả "có ý nghĩa", bao nhiêu là thật? | Tỉ lệ nền 10% thì 64% (Ruồi giấm), 50% thì 94% (AbaBot) → **C có điều kiện** |

Cuối cùng có **Sổ tay diễn giải** (10 câu Đúng/Sai), 16 câu quiz kiểm tra, chỉ mục tri thức (71 điểm, 73 quan hệ) và gói bản thể học–thư mục (ZIP).

## Quy tắc đọc số liệu

- Mọi số liệu mô phỏng trên màn hình đều là **mô hình minh họa với hạt giống cố định**, không phải số đo thực. Mỗi khung hình có dấu xác nhận.
- Chênh lệch trung bình, độ lệch chuẩn và số chậu của thí nghiệm chậu cây A·B là giá trị ví dụ, còn t·p·khoảng được tính từ các giá trị đó (t = 2.277, p = 0.0285 / t = 1.252, p = 0.227).
- Số liệu văn liệu (tái lập 97% → 36%, ImageNet giảm 11~14%p trên đề mới, v.v.) có số chú thích và nguồn ở chân trang.
- Tài liệu trong kho này chỉ dành cho mục đích giáo dục.

## Tệp

| Tệp | Nội dung |
|---|---|
| `index.html` | Nội dung (kết quả build, một HTML đơn, chỉ một yêu cầu ngoài là phông chữ) |
| `src/parts/` | Các đoạn nội dung (đầu trang, Hồi 1–3, bước ①~⑦, đối đầu, tổng kết, dữ liệu, mô-đun dùng chung, bảng điều khiển) |
| `src/gen_data.py` | Tạo chỉ mục tri thức·JSON-LD·tài liệu tham khảo (CSL)·siêu dữ liệu trang |
| `src/build.py` | Lắp ráp — chỉ cần `python3 src/build.py` một lần là `index.html` được tạo lại |
| `src/sprites/pack96.js` | 51 biểu cảm lấy từ bộ nhân vật (96px, 204,5 KB) |
| `COVER_pv.md` | Chỉ dẫn ảnh bìa bài viết (chỉ dẫn tiếng Hàn + prompt tiếng Anh + quy trình phản hồi) |
| `IMG_pv.md` | Bản đặc tả sản xuất hình ảnh (bìa, phần kết, thumbnail) |
| `assets/img/` | Hình bìa, kết, thumbnail, ảnh xem trước chia sẻ |
| `cover_manifest.json` | Hình bìa và hình cảnh, bản thể học, tình trạng ngôn ngữ dịch |
| `docs/REVIEW_pv.md` | Ghi chép kiểm tra và tự chấm phương pháp giảng dạy |

## Hình

| Tệp | Kích thước | Lưới gốc → phóng to |
|---|---|---|
| `assets/img/cover_pv.webp` | 1920×1080 | 480×270 → ×4 (NEAREST, WebP không mất dữ liệu) |
| `assets/img/sc_pv_outro.webp` | 1200×800 | 300×200 → ×4 |
| `assets/img/cover_pv_thumb.webp` | 810×540 | Giữa ảnh bìa 405×270 → ×2 |
| `assets/img/cover_pv_og.webp` | 960×504 | Ảnh bìa 480×252 → ×2 (xem trước chia sẻ) |

Pixel art RPG 16-bit, sản xuất bằng Genspark. Prompt nằm trong `COVER_pv.md`, `IMG_pv.md`.

## Giấy phép

Vui lòng liên hệ tác giả về tài liệu và mã nguồn. **Tên, thiết lập và hình vẽ của nhân vật (Tiến sĩ, trợ lý Haru, Nhà nghiên cứu Ruồi giấm, AbaBot, thực tập sinh Sia, thực tập sinh Moa, X1~X3 bí mật) thuộc về tác giả Ahn Sangsun và không được sử dụng khi chưa được phép.**

Thời điểm tham chiếu 2026-11-24

---

<a id="ru"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# Верно или неверно? — p-value, которое всегда путает, разобранное за один раз

Специальный выпуск лабораторного обзора. Это один HTML-файл без внешних библиотек: открывается двойным щелчком и работает на GitHub Pages по адресу репозитория.

Автор: Ан Сансун ([о себе](https://adminmrobo.github.io/who_am_i/who_am_i.html)) · генеральный директор M-Robo

**Открыть сразу:** https://adminmrobo.github.io/what_is_p_value_lab/index.ru.html

## Язык

Этот цикл доступен на корейском оригинале и на шести переводах.

- Выбор: в верхнем меню выберите поле 🌐 или баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автопереход: при первом открытии корейской страницы, если язык браузера поддерживается, открывается перевод на этот язык. Если вы зашли по адресу перевода, он откроется как есть.
- Добавьте в конец адреса `?lang=en` (или другой код), чтобы открыть сразу на нужном языке.
- Файлы переводов называются `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/what_is_p_value_lab/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/what_is_p_value_lab/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/what_is_p_value_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/what_is_p_value_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/what_is_p_value_lab/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/what_is_p_value_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/what_is_p_value_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Сюжет

В эксперименте стажёра Моа с удобрением для горшков получилось **p = 0,03**.

- **Акт 1 · команда стажёров** — стажёрка Сия, стажёрка Моа и ассистент Хару читают результат и все трое читают его неправильно.
- **Акт 2 · команда X (Секрет)** — X1–X3 считают, что над ними насмехаются, и выходят поправить, но ошибаются ещё убедительнее.
- **Акт 3 · успокоение** — когда две команды спорят, АбаБот (расчёты), Исследователь-дрозофила (воспроизведение) и Доктор (итог) их останавливают, и семь шагов экспериментов проверяют всё по очереди.

| Кто | Заблуждение | Шаг исправления |
|---|---|---|
| Стажёрка Сия | p — вероятность, что нулевая гипотеза верна | ① Мир нулевой гипотезы |
| Ассистент Хару | α 5% — вероятность ошибиться в выводе | ② Тревога при 5% · ③ 1000 исследований |
| Стажёрка Моа | Не значимо — значит, эффекта нет | ④ Пропущенный эффект |
| Секрет X1 | Чем меньше p, тем больше эффект | ⑤ Величина эффекта и размер выборки |
| Секрет X2 | 1 − p — вероятность повторения | ⑥ Кнопка повтора |
| Секрет X3 | 0.049 — зачёт, двадцать признаков — один обязательно «сработает» | ⑤ Порог · ⑥ Двадцать дротиков |
| Общее | Проверка ИИ на обучении и тесте и проверка статистики на генеральной совокупности и выборке | ⑦ Особая беседа |

## Модели, которыми можно управлять

| Шаг | Модель | Что видно |
|---|---|---|
| ① | Симулятор мира нулевой гипотезы | 1000 экспериментов в мире с нулевым эффектом → \|t\| ≥ 2.28 비율이 p(0.029)로 수렴 |
| ② | Модель распределения p-значений | При эффекте 0 p равномерно разбросано, и 5% срабатывают ложно (α) |
| ③ | Решётка из 1000 исследований | При базовой доле 10% и мощности 80% 36% «значимых» — ложные |
| ④ | Модель мощности | Даже при настоящем эффекте с 10 горшками на группу пропускается около 81% |
| ⑤ | Модель с разделением эффекта и выборки | При 10 000 горшков даже разница в 1,25 мм даёт p = 0.0004 / Сравнение 0.049 и 0.051 |
| ⑥ | Кнопка повтора · двадцать дротиков | p = 0,03 — вероятность повтора около 58% / хотя бы один значимый из 20 замеров 64% |
| ⑦ | Модель повторного использования теста | Лучший из 20 моделей с истинными способностями 70% показал 76%, а на новой контрольной — 70% |
| Поединок | Из 100 «значимых» результатов сколько настоящих? | При базовой доле 10% — 64% (дрозофила), при 50% — 94% (АбаБот) → **C условно** |

В конце — **рабочая тетрадь по интерпретации** (10 утверждений верно/неверно), 16 вопросов для проверки, указатель знаний (точки 71, связи 73) и пакет онтологии и библиографии (ZIP).

## Правила чтения цифр

- Цифры симуляций на экране — **пояснительная модель с фиксированным seed**, а не реальные измерения. На каждом холсте есть отметка.
- Средняя разница, стандартное отклонение и число горшков в экспериментах A и B с горшками — примерные значения, а t, p и интервалы рассчитаны по ним (t = 2.277, p = 0.0285 / t = 1.252, p = 0.227).
- Литературные цифры (проект воспроизводимости 97% → 36%, падение на новой контрольной ImageNet на 11–14 п.п. и др.) сопровождаются номерами сносок и источниками внизу страницы.
- Материалы этого репозитория предназначены для обучения.

## Файлы

| Файлы | Содержание |
|---|---|
| `index.html` | Текст (результат сборки, один HTML, внешний запрос только для шрифта) |
| `src/parts/` | Фрагменты текста (шапка · акты 1–3 · шаги ①–⑦ · поединок · итог · данные · общие модули · панели) |
| `src/gen_data.py` | Генерация указателя знаний · JSON-LD · списка литературы (CSL) · метаданных страницы |
| `src/build.py` | Сборка — одна команда `python3 src/build.py` пересоздаёт `index.html` |
| `src/sprites/pack96.js` | 51 выражение персонажей, вырезанное из пакета (96px, 204,5 КБ) |
| `COVER_pv.md` | Инструкция для обложки статьи (русская инструкция + английский промпт + порядок внесения изменений) |
| `IMG_pv.md` | Спецификация для изображений (обложка, финал, миниатюра) |
| `assets/img/` | Картинки обложки, финала, миниатюры и превью для шаринга |
| `cover_manifest.json` | Обложка, сценовые картинки, онтология, статус языков перевода |
| `docs/REVIEW_pv.md` | Журнал проверок и самооценка методики преподавания |

## Рисунок

| Файлы | Размер | Исходная сетка → увеличение |
|---|---|---|
| `assets/img/cover_pv.webp` | 1920×1080 | 480×270 → ×4 (NEAREST, WebP без потерь) |
| `assets/img/sc_pv_outro.webp` | 1200×800 | 300×200 → ×4 |
| `assets/img/cover_pv_thumb.webp` | 810×540 | Центр обложки 405×270 → ×2 |
| `assets/img/cover_pv_og.webp` | 960×504 | Обложка 480×252 → ×2 (превью для шаринга) |

Пиксель-арт в стиле 16-битной RPG, создан в Genspark. Промпты — в `COVER_pv.md` и `IMG_pv.md`.

## Лицензия

По документам и коду обращайтесь к автору. **Имена, описания и изображения персонажей (Доктор, ассистент Хару, Исследователь-дрозофила, АбаБот, стажёрка Сия, стажёрка Моа, Секрет X1–X3) принадлежат правообладателю Ан Сансуну и не могут использоваться без разрешения.**

Дата среза 2026-11-24

---

<a id="en"></a>

# Is it right or wrong? — Understanding the p-value you always get confused about, in one go

This is a **special edition** of the lab explainer dashboard. It is a single HTML file with no external libraries, so it opens with a double-click and loads from the repository URL on GitHub Pages.

Written by Ahn Sangsun ([About](https://adminmrobo.github.io/who_am_i/who_am_i.html)) · CEO, M-Robo Inc.

**Open now:** https://adminmrobo.github.io/what_is_p_value_lab/index.en.html

## Language

This series is available in the original Korean and six translations.

- To choose: use the 🌐 language selector in the top menu or the 🌐 banner in the lower right. Your choice is remembered in the browser.
- Auto-switch: on first visit to the Korean page, if the browser language is supported, it moves you to that language version. Opening a translated address keeps that version.
- Append `?lang=en` (and so on) to the address to open it directly in that language.
- Translated files are named `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | Open now |
|---|---|---|
| 한국어 | `index.html` | [Open now](https://adminmrobo.github.io/what_is_p_value_lab/index.html) |
| English | `index.en.html` | [Open now](https://adminmrobo.github.io/what_is_p_value_lab/index.en.html) |
| 中文 | `index.zh.html` | [Open now](https://adminmrobo.github.io/what_is_p_value_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Open now](https://adminmrobo.github.io/what_is_p_value_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open now](https://adminmrobo.github.io/what_is_p_value_lab/index.uz.html) |
| Русский | `index.ru.html` | [Open now](https://adminmrobo.github.io/what_is_p_value_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open now](https://adminmrobo.github.io/what_is_p_value_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Storyline

In intern Moa's fertilizer-on-pots experiment, **p = 0.03** came out.

- **Act 1 · Intern team** — Intern Sia, Intern Moa, and assistant Haru read the result and all three misread it.
- **Act 2 · Secret team X** — X1 to X3 rush in, insisting "you're treating us as NPCs!" to set things straight, but they are wrong in a more convincing way.
- **Act 3 · Calming down** — As the two sides argue, AbaBot (calculation), the Fruit Fly Researcher (replication), and the Doctor (summary) step in and check each point one by one through seven stages of experiments.

| Who | Misconception | Correcting stage |
|---|---|---|
| Intern Sia | p is the probability the null hypothesis is true | ① The null-hypothesis world |
| Assistant Haru | α of 5% is the probability the conclusion is wrong | ② 5% alarm · ③ 1,000 studies |
| Intern Moa | If not significant, there is no effect | ④ The effect that was missed |
| Secret X1 | The smaller p, the bigger the effect | ⑤ Effect size and sample size |
| Secret X2 | 1 − p is the replication probability | ⑥ The replicate button |
| Secret X3 | 0.049 passes, and measuring twenty times, one always gets caught | ⑤ The threshold · ⑥ Twenty darts |
| Both | AI training/test validation and statistical population/sample validation | ⑦ Special roundtable |

## Models you can touch

| Step | Model | What you see |
|---|---|---|
| ① | Null-world simulator | 1,000 experiments in a world with effect 0 → \|t\| ≥ 2.28 비율이 p(0.029)로 수렴 |
| ② | p-value distribution model | With zero effect, p spreads evenly and 5% rings falsely (α) |
| ③ | Grid of 1,000 studies | With base rate 10% and power 80%, 36% of 'significant' results are false |
| ④ | Power model | Even with a real effect, at 10 pots per group about 81% are missed |
| ⑤ | Effect and sample separation model | With 10,000 pots, even a 1.25 mm difference gives p = 0.0004 / comparing 0.049 and 0.051 |
| ⑥ | Replicate button · twenty darts | Replication probability of p = 0.03 is about 58% / at least one significant in 20 measurements 64% |
| ⑦ | Test set reuse model | Of 20 models with 70% skill, the top one appeared at 76%, then fell to 70% on a new test set |
| Showdown | Of 100 "significant" results, how many are real? | With base rate 10%, 64% (Fruit Fly); at 50%, 94% (AbaBot) → **C conditional** |

At the end there is an **interpretation workbench** (10 statements, true/false), a 16-question quiz, a knowledge index (71 nodes, 73 relations), and an ontology & bibliography package (ZIP).

## Rules for reading the numbers

- All simulation figures on screen are **illustrative models with fixed seeds**, not real measurements. Each canvas carries a stamp to that effect.
- The average difference, standard deviation, and pot counts for fertilizer experiments A and B are example values; t, p, and intervals were calculated from them (t = 2.277, p = 0.0285 / t = 1.252, p = 0.227).
- Literature figures (for example, reproducibility project 97% → 36%, ImageNet drop of 11–14 points on a new test set) carry footnote numbers and sources in the footer.
- The materials in this repository are for educational use.

## Files

| Files | Content |
|---|---|
| `index.html` | Body (build output, single HTML, one external request for a font) |
| `src/parts/` | Body fragments (header, Acts 1–3, stages ①–⑦, showdown, summary, data, shared module, panels) |
| `src/gen_data.py` | Generation of knowledge index, JSON-LD, bibliography (CSL), and page metadata |
| `src/build.py` | Assembly — a single `python3 src/build.py` rebuilds `index.html` |
| `src/sprites/pack96.js` | 51 expressions extracted from the character pack (96px, 204.5 KB) |
| `COVER_pv.md` | Cover instruction for the post (Korean instructions + English prompt + update procedure) |
| `IMG_pv.md` | Image production spec (cover, outro, thumbnail) |
| `assets/img/` | Cover, outro, thumbnail, and share preview images |
| `cover_manifest.json` | Cover and scene art, ontology, translation language status |
| `docs/REVIEW_pv.md` | Review log and self-scoring of teaching method |

## Figure

| Files | Size | Original grid → enlarged |
|---|---|---|
| `assets/img/cover_pv.webp` | 1920×1080 | 480×270 → ×4 (NEAREST, lossless WebP) |
| `assets/img/sc_pv_outro.webp` | 1200×800 | 300×200 → ×4 |
| `assets/img/cover_pv_thumb.webp` | 810×540 | Center of cover 405×270 → ×2 |
| `assets/img/cover_pv_og.webp` | 960×504 | Cover 480×252 → ×2 (share preview) |

16-bit RPG pixel art, produced with Genspark. Prompts are in `COVER_pv.md` and `IMG_pv.md`.

## License

For documents and code, please contact the author. **The names, settings, and artwork of the characters (the Doctor, assistant Haru, Fruit Fly Researcher, AbaBot, Intern Sia, Intern Moa, Secret X1–X3) belong to the copyright holder, Ahn Sangsun, and may not be used without permission.**

As of 2026-11-24

---

<a id="zh"></a>

# 到底是对还是错？——每次都混淆的 p-value，一次弄懂

这是实验室解说仪表盘的**特别篇**。这是不依赖外部库的单一 HTML 文件，双击即可打开，在 GitHub Pages 上也可以直接用仓库地址打开。

文章 · 安相善（[简介](https://adminmrobo.github.io/who_am_i/who_am_i.html)） · M-Robo 公司 CEO

**直接查看：** https://adminmrobo.github.io/what_is_p_value_lab/index.zh.html

## 语言

本系列有韩语原版和 6 个外语版本。

- 选择方法：在页面顶部菜单的 🌐 语言选择框或右下角的 🌐 横幅中选择。所选语言会保存在浏览器中。
- 自动切换：首次进入韩语页面时，如果浏览器语言是受支持的语言，会切换到该语言版本。通过译文地址进入则直接打开。
- 在地址末尾加上 `?lang=en` 等即可直接以该语言打开。
- 语言版文件名的格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/what_is_p_value_lab/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/what_is_p_value_lab/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/what_is_p_value_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/what_is_p_value_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/what_is_p_value_lab/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/what_is_p_value_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/what_is_p_value_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 剧情

在实习生茉雅的花盆肥料实验中，得到了 **p = 0.03**。

- **第一幕 · 实习生组** — 实习生西娅、实习生茉雅、助手 Haru 读取结果，三人都读错了。
- **第二幕 · 未公开 X 组** — X1~X3 说“你们把我们当 NPC 无视吗”，冲去纠正，却以更有说服力的方式出错。
- **第三幕 · 平息** — 两组争执时，算盘宝（计算）、果蝇研究员（重现）、博士（整理）出面劝阻，并通过七步实验逐一核实。

| 人物 | 误解 | 纠正的步骤 |
|---|---|---|
| 实习生西娅 | p 是零假设为真的概率 | ① 零假设的世界 |
| 助手哈鲁 | α 5% 是结论出错的概率 | ② 5%警报 · ③ 1,000项研究 |
| 实习生茉雅 | 不显著就说明没有效果 | ④ 漏掉的效果 |
| 未公开 X1 | p 越小，效果越大 | ⑤ 效果大小与样本大小 |
| 未公开 X2 | 1 − p 就是重现概率 | ⑥ 重现按钮 |
| 未公开 X3 | 0.049 合格，测二十次总会有一个中 | ⑤ 门槛 · ⑥ 二十支飞镖 |
| 全部 | AI 的训练·测试验证与统计的总体·样本验证 | ⑦ 特别对谈 |

## 可直接操作的模型

| 步骤 | 模型 | 可见内容 |
|---|---|---|
| ① | 零假设世界模拟器 | 效应为0的世界里做1,000次实验 → \|t\| ≥ 2.28 비율이 p(0.029)로 수렴 |
| ② | p 值分布模型 | 效果为 0 时 p 均匀分散，5% 会错误拉响（α） |
| ③ | 1,000项研究方格 | 基础率 10%、检定力 80% 时，“显著”中有 36% 是假的 |
| ④ | 检定力模型 | 即使效果真实存在，每组 10 个花盆时约有 81% 被漏掉 |
| ⑤ | 效果·样本分离模型 | 每组10,000盆的话，1.25mm的差距也是p = 0.0004 / 对比0.049与0.051 |
| ⑥ | 重现按钮 · 二十支飞镖 | p = 0.03 的重现概率约 58% / 测量 20 次中至少一个显著 64% |
| ⑦ | 试卷复用模型 | 实力 70% 的 20 个模型中第 1 名在试卷上显示为 76%，在新试卷上变为 70% |
| 对决 | 100 个“显著”结果中，真实的有多少？ | 基础率 10% 时为 64%（果蝇），50% 时为 94%（算盘宝）→ **C 有条件** |

最后有**解读练习台**（10 句判断对错）、16 道测验题、知识索引（节点 71·关系 73）以及本体·文献包（ZIP）。

## 读数字的规则

- 画面中的模拟数值都是**固定随机种子的说明用模型**，并非实际测量值。每个画布都标有印章。
- 花盆实验 A·B 的平均差、标准差和花盆数为示例值，t、p、区间由这些值计算（t = 2.277，p = 0.0285 / t = 1.252，p = 0.227）。
- 文献数值（重现项目 97% → 36%，ImageNet 新试卷下降 11~14 个百分点等）附有脚注编号和页脚出处。
- 本仓库的资料仅供教学使用。

## 文件

| 文件 | 内容 |
|---|---|
| `index.html` | 正文（构建产物，单一 HTML，外部请求仅一个字体） |
| `src/parts/` | 正文片段（头部·第 1~3 幕·①~⑦步骤·对决·总结·数据·公共模块·面板） |
| `src/gen_data.py` | 生成知识索引·JSON-LD·参考文献（CSL）·页面元数据 |
| `src/build.py` | 组装 — 运行一次 `python3 src/build.py` 即可重新生成 `index.html` |
| `src/sprites/pack96.js` | 从角色包提取的 51 种表情（96px，204.5 KB） |
| `COVER_pv.md` | 文章封面指令（韩语指令 + 英文提示词 + 修改流程） |
| `IMG_pv.md` | 图像制作说明（封面·结尾·缩略图） |
| `assets/img/` | 封面·结尾·缩略图·分享预览图 |
| `cover_manifest.json` | 封面·场景图，本体，翻译语言现状 |
| `docs/REVIEW_pv.md` | 检查记录与教学方法自评 |

## 图

| 文件 | 尺寸 | 原始网格 → 放大 |
|---|---|---|
| `assets/img/cover_pv.webp` | 1920×1080 | 480×270 → ×4（NEAREST，无损 WebP） |
| `assets/img/sc_pv_outro.webp` | 1200×800 | 300×200 → ×4 |
| `assets/img/cover_pv_thumb.webp` | 810×540 | 封面中央 405×270 → ×2 |
| `assets/img/cover_pv_og.webp` | 960×504 | 封面 480×252 → ×2（分享预览） |

16 位 RPG 像素风，由 Genspark 制作。提示词见 `COVER_pv.md`、`IMG_pv.md`。

## 许可

文档与代码请咨询作者。**角色（博士、助手 Haru、果蝇研究员、算盘宝、实习生西娅、实习生茉雅、未公开 X1~X3）的名称、设定与画作的著作权归作者安相善所有，未经许可不得使用。**

截至 2026-11-24

---

<a id="ja"></a>

# 合っているのか、間違っているのか？ — いつも混乱する p-value を一度で理解する

研究室解説ダッシュボードの**特別編**です。外部ライブラリのない単一の HTML ファイルなので、ダブルクリックでそのまま開き、GitHub Pages ではリポジトリのアドレスからそのまま開けます。

文・Ahn Sangsun ([紹介](https://adminmrobo.github.io/who_am_i/who_am_i.html)) · (株)M-Robo 代表

**今すぐ見る:** https://adminmrobo.github.io/what_is_p_value_lab/index.ja.html

## 言語

このシリーズは韓国語の原本と外国語版 6 つで見られます。

- 選び方: 画面最上部のメニューの 🌐 言語選択ボックスか、右下の 🌐 バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え: 韓国語ページに初めて来たとき、ブラウザの言語が対応言語なら、その言語版へ移ります。翻訳版のアドレスから入った場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐ開きます。
- 言語版ファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | 今すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [今すぐ見る](https://adminmrobo.github.io/what_is_p_value_lab/index.html) |
| English | `index.en.html` | [今すぐ見る](https://adminmrobo.github.io/what_is_p_value_lab/index.en.html) |
| 中文 | `index.zh.html` | [今すぐ見る](https://adminmrobo.github.io/what_is_p_value_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [今すぐ見る](https://adminmrobo.github.io/what_is_p_value_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [今すぐ見る](https://adminmrobo.github.io/what_is_p_value_lab/index.uz.html) |
| Русский | `index.ru.html` | [今すぐ見る](https://adminmrobo.github.io/what_is_p_value_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [今すぐ見る](https://adminmrobo.github.io/what_is_p_value_lab/index.vi.html) |
<!-- /i18n:langtable -->

## あらすじ

インターンのモアが行った肥料と鉢の実験で **p = 0.03** が出ました。

- **第 1 幕 · インターン班** — インターンのシア、インターンのモア、助手のハルが結果を読み、三人とも誤って読みます。
- **第 2 幕 · 未公開 X 班** — X1〜X3 が「俺たちを NPC扱いするのか」と正しに出てきますが、もっともらしく間違えます。
- **第 3 幕 · 鎮静** — 二つの班が争うと、アバボット (計算)、フルーツ蠅の研究員 (再現)、博士 (整理) が止め、七段階の実験で一つずつ確かめます。

| 誰 | 誤解 | 正す段階 |
|---|---|---|
| インターンのシア | p は帰無仮説が正しい確率 | ① 帰無仮説の世界 |
| 助手のハル | α 5% は結論が誤る確率 | ② 5%の警報 · ③ 研究1,000本 |
| インターンのモア | 有意でなければ効果はない | ④ 捉えられなかった効果 |
| 未公開 X1 | pが小さいほど効果が大きい | ⑤ 効果の大きさと標本の大きさ |
| 未公開 X2 | 1 − p は再現確率 | ⑥ 再現ボタン |
| 未公開 X3 | 0.049は合格、二十個測れば一つは引っかかる | ⑤ 境界線 · ⑥ ダーツ二十本 |
| すべて | AI の学習・テストの検証と統計の母集団・標本の検証 | ⑦ 特別対談 |

## 直接触れるモデル

| 段階 | モデル | 見えるもの |
|---|---|---|
| ① | 帰無仮説の世界シミュレーター | 効果0の世界で実験1,000回 → \|t\| ≥ 2.28 비율이 p(0.029)로 수렴 |
| ② | p 値の分布モデル | 効果 0 なら p は一様に散らばり、5% が誤って鳴る (α) |
| ③ | 研究1,000本のグリッド | 基礎率 10%・検出力 80% なら「有意」の 36% が偽 |
| ④ | 検出力モデル | 効果が本当にあっても鉢 10 個ずつなら約 81% を見逃す |
| ⑤ | 効果・標本分離モデル | 鉢植え10,000個なら、1.25mmの差でもp = 0.0004 / 0.049と0.051の比較 |
| ⑥ | 再現ボタン · ダーツ二十本 | p = 0.03 の再現確率 約 58% / 測定 20 個のうち一つ以上有意 64% |
| ⑦ | 試験紙の再利用モデル | 実力 70% のモデル 20 個中の 1 位が 76% に見え、新しい試験紙で 70% に |
| 対決 | 「有意」な結果 100 個のうち本物は？ | 基礎率 10% なら 64% (フルーツ蠅)、50% なら 94% (アバボット) → **C 条件付き** |

最後に**解釈の練習帳** (文 10 個の ○×)、確認クイズ 16 問、知識索引 (点 71・関係 73)、オントロジー・書誌パッケージ (ZIP) があります。

## 数字の読み方のルール

- 画面のシミュレーション数値はすべて**シードを固定した説明用のモデル**で、実際の測定値ではありません。キャンバスごとにスタンプが付いています。
- 鉢実験 A・B の平均の差・標準偏差・鉢の数は例示値で、t・p・区間はその値から計算しました (t = 2.277, p = 0.0285 / t = 1.252, p = 0.227)。
- 文献の数値 (再現プロジェクト 97% → 36%、ImageNet の新しいテストで 11〜14%p 低下 など) には脚注番号と末尾の出典が付いています。
- このリポジトリの資料は教育用です。

## ファイル

| ファイル | 内容 |
|---|---|
| `index.html` | 本文 (ビルド結果、単一 HTML、外部リクエストはフォント一つ) |
| `src/parts/` | 本文の断片 (頭・1〜3 幕・①〜⑦段階・対決・整理・データ・共通モジュール・パネル) |
| `src/gen_data.py` | 知識索引・JSON-LD・参考文献 (CSL)・ページメタの生成 |
| `src/build.py` | 組み立て — `python3 src/build.py` を一度実行すると `index.html` が作り直されます |
| `src/sprites/pack96.js` | キャラクターパックから切り出した表情 51 種 (96px, 204.5 KB) |
| `COVER_pv.md` | 記事の表紙の指示文 (韓国語の指示 + 英語のプロンプト + 反映手順) |
| `IMG_pv.md` | 画像制作の仕様書 (表紙・アウトロ・サムネイル) |
| `assets/img/` | 表紙・アウトロ・サムネイル・共有プレビューの絵 |
| `cover_manifest.json` | 表紙・場面の絵、オントロジー、翻訳言語の状況 |
| `docs/REVIEW_pv.md` | 点検の記録と教授法の自己採点 |

## 図

| ファイル | 大きさ | 元の格子 → 拡大 |
|---|---|---|
| `assets/img/cover_pv.webp` | 1920×1080 | 480×270 → ×4 (NEAREST, 無損失 WebP) |
| `assets/img/sc_pv_outro.webp` | 1200×800 | 300×200 → ×4 |
| `assets/img/cover_pv_thumb.webp` | 810×540 | 表紙の中央 405×270 → ×2 |
| `assets/img/cover_pv_og.webp` | 960×504 | 表紙 480×252 → ×2 (共有プレビュー) |

16 ビット RPG ドット絵、Genspark で制作。プロンプトは `COVER_pv.md`、`IMG_pv.md` にあります。

## ライセンス

文書とコードは著者にお問い合わせください。**キャラクター (博士・助手のハル・フルーツ蠅の研究員・アバボット・インターンのシア・インターンのモア・未公開 X1〜X3) の名前・設定・絵は著作権者の Ahn Sangsun に帰属し、許可なく使用することはできません。**

基準時点 2026-11-24

---

<a id="uz"></a>

# Bu haqiqatmi yoki yo‘qmi? — har safar chalkashadigan p-value ni bir marta tushunish

Tadqiqot laboratoriyasi tushuntirish dashbordining **maxsus sonidir**. Tashqi kutubxonasiz yagona HTML fayl, shuning uchun ikki marta bosish bilan ochiladi, GitHub Pages da esa repozitoriy manzili orqali ochiladi.

Matn · Ahn Sangsun ([tanishtiruv](https://adminmrobo.github.io/who_am_i/who_am_i.html)) · (MChJ) M-Robo rahbari

**To‘g‘ridan-to‘g‘ri ochish:** https://adminmrobo.github.io/what_is_p_value_lab/index.uz.html

## Til

Bu seriya koreys asl nusxasi va 6 ta chet el tilidagi nashri bilan o‘qiladi.

- Tanlash: yuqori menyudagi 🌐 til tanlash kutisi yoki pastki o‘ng burchakdagi 🌐 banner orqali. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik o‘tish: koreyscha sahifaga birinchi marta kirilganda, brauzer tili qo‘llab-quvvatlansa, o‘sha tildagi nashrga o‘tiladi. Tarjima manzili bilan kirilsa, o‘sha holatda ochiladi.
- Manzil oxiriga `?lang=en` kabi qo‘shsangiz, o‘sha tilda to‘g‘ridan-to‘g‘ri ochiladi.
- Tildagi fayl nomi `nom.tilkodi.html` ko‘rinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | To‘g‘ridan-to‘g‘ri ochish |
|---|---|---|
| 한국어 | `index.html` | [To‘g‘ridan-to‘g‘ri ochish](https://adminmrobo.github.io/what_is_p_value_lab/index.html) |
| English | `index.en.html` | [To‘g‘ridan-to‘g‘ri ochish](https://adminmrobo.github.io/what_is_p_value_lab/index.en.html) |
| 中文 | `index.zh.html` | [To‘g‘ridan-to‘g‘ri ochish](https://adminmrobo.github.io/what_is_p_value_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [To‘g‘ridan-to‘g‘ri ochish](https://adminmrobo.github.io/what_is_p_value_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [To‘g‘ridan-to‘g‘ri ochish](https://adminmrobo.github.io/what_is_p_value_lab/index.uz.html) |
| Русский | `index.ru.html` | [To‘g‘ridan-to‘g‘ri ochish](https://adminmrobo.github.io/what_is_p_value_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [To‘g‘ridan-to‘g‘ri ochish](https://adminmrobo.github.io/what_is_p_value_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Syujet

Stajyor Moaning o‘g‘it tajribasida **p = 0.03** chiqdi.

- **1-pardа · Stajyorlar jamoasi** — stajyor Sia, stajyor Moa va yordamchi Haru natijani o‘qiydi va uchalasi ham noto‘g‘ri o‘qiydi.
- **2-pardа · Oshkor etilmagan X jamoasi** — X1–X3 “bizni NPC deb mensimaysizmi?” deb tuzatishga chiqadi, lekin yanada ishonarli xato qiladi.
- **3-pardа · Tinchlanish** — ikki tomon tortishganda, hisobchi bot (hisob), meva pashshasi tadqiqotchisi (takror) va doktor (xulosa) ajratadi va yetti bosqichli tajriba bilan birma-bir tekshiriladi.

| Kim | Xato | Tuzatish bosqichi |
|---|---|---|
| Stajyor Sia | p — nol gipoteza to‘g‘ri bo‘lish ehtimoli | ① nol gipotezaning dunyosi |
| Yordamchi Haru | α 5% — xulosa xato bo‘lish ehtimoli | ② 5% signal · ③ 1,000 ta tadqiqot |
| Stajyor Moa | Ahamiyatsiz bo‘lsa, effekt yo‘q | ④ o‘tkazib yuborilgan effekt |
| Maxfiy X1 | p qancha kichik boʻlsa, effekt shuncha katta | ⑤ effekt kattaligi va namuna hajmi |
| Maxfiy X2 | 1 − p — takror topilish ehtimoli | ⑥ takrorlash tugmasi |
| Maxfiy X3 | 0.049 o‘tdi, yigirmata o‘lchovda bittasi ilinadi | ⑤ chegara · ⑥ yigirma o‘q |
| Ikkalasi uchun umumiy | AI da o‘qitish–test tekshiruvi va statistikada populyatsiya–namuna tekshiruvi | ⑦ maxsus suhbat |

## Qo‘lda sinaladigan modellar

| Bosqich | Model | Ko‘rinadigan narsa |
|---|---|---|
| ① | Nol gipoteza dunyosi simulyatori | Ta’siri 0 bo‘lgan dunyoda 1,000 tajriba → \|t\| ≥ 2.28 비율이 p(0.029)로 수렴 |
| ② | p-qiymat taqsimoti modeli | effekt 0 bo‘lsa p teng taqsimlanadi va 5% noto‘g‘ri chalinadi (α) |
| ③ | 1,000 tadqiqot to‘ri | asos stavka 10%, quvvat 80% bo‘lsa, “ahamiyatli”larning 36% i soxta |
| ④ | quvvat modeli | effekt haqiqatan bor bo‘lsa ham, gullar 10 tadan bo‘lsa, taxminan 81% o‘tkazib yuboriladi |
| ⑤ | effekt va namuna ajratilgan model | 10,000 ta gulli idishda 1.25 mm farq ham p = 0.0004 / 0.049 va 0.051 solishtirish |
| ⑥ | takrorlash tugmasi · yigirma o‘q | p = 0.03 ning takror topilishi taxminan 58% / 20 o‘lchovda kamida bittasi ahamiyatli 64% |
| ⑦ | test varag‘ini qayta ishlatish modeli | mahorati 70% bo‘lgan 20 modeldan 1-o‘rin 76% ko‘rindi, yangi varaqda esa 70% chiqdi |
| Bellashuv | “Ahamiyatli” natijalarning 100 tasidan haqiqiysi qaysi? | asos stavka 10% bo‘lsa 64% (fizika), 50% bo‘lsa 94% (hisobchi) → **C shartli** |

Oxirida **talqin mashqlari** (10 ta gap, to‘g‘ri/noto‘g‘ri), 16 savollik test, bilimlar indeksi (nuqta 71, bog‘liqlik 73) va ontologiya va bibliografiya to‘plami (ZIP) bor.

## Raqamlarni o‘qish qoidasi

- Ekrandagi simulyatsiya raqamlarining hammasi **tohmi o‘zgarmas, tushuntirish uchun model**, haqiqiy o‘lchov qiymatlari emas. Har bir rasmda belgi bor.
- Gul tajribasi A va B ning o‘rtacha farqi, standart og‘ish va gullar soni misol qiymatlari, t, p va intervallar shu qiymatlardan hisoblangan (t = 2.277, p = 0.0285 / t = 1.252, p = 0.227).
- Adabiy raqamlar (takrorlash loyihasi 97% → 36%, ImageNet yangi test varag‘ida 11–14 foizpunkt pasayish va h.k.) izoh raqami va pastki manba bilan keltirilgan.
- Bu repozitoriydagi materiallar o‘quv maqsadida.

## Fayllar

| Fayllar | Mazmun |
|---|---|
| `index.html` | Asosiy matn (build natijasi, yagona HTML, tashqi so‘rov — bitta shrift) |
| `src/parts/` | Asosiy matn bo‘laklari (sarlavha, 1–3 pardalar, ①–⑦ bosqichlar, bellashuv, xulosa, ma’lumot, umumiy modul, panellar) |
| `src/gen_data.py` | Bilimlar indeksi · JSON-LD · adabiyotlar ro‘yxati (CSL) · sahifa meta yaratish |
| `src/build.py` | Yig‘ish — `python3 src/build.py` bir marta ishlatilsa, `index.html` qayta yaratiladi |
| `src/sprites/pack96.js` | Personaj paketidan olingan 51 ta ifoda (96px, 204.5 KB) |
| `COVER_pv.md` | Maqola muqovasi uchun ko‘rsatma (koreyscha ko‘rsatma + ingliz tilidagi prompt + qo‘llash tartibi) |
| `IMG_pv.md` | Tasvir ishlab chiqarish spetsifikatsiyasi (muqova, xotima, eskiz) |
| `assets/img/` | Muqova, xotima, eskiz va ulashish oldindan ko‘rinish rasmlari |
| `cover_manifest.json` | Muqova va sahna rasmlari, ontologiya, tarjima tillari holati |
| `docs/REVIEW_pv.md` | Tekshiruv yozuvlari va pedagogik o‘z-o‘zini baholash |

## Rasm

| Fayllar | Kattalik | Asl panjara → kattalashtirish |
|---|---|---|
| `assets/img/cover_pv.webp` | 1920×1080 | 480×270 → ×4 (NEAREST, yo‘qotishsiz WebP) |
| `assets/img/sc_pv_outro.webp` | 1200×800 | 300×200 → ×4 |
| `assets/img/cover_pv_thumb.webp` | 810×540 | Muqova markazi 405×270 → ×2 |
| `assets/img/cover_pv_og.webp` | 960×504 | Muqova 480×252 → ×2 (ulashish oldindan ko‘rinishi) |

16-bit RPG piksel san’ati, Genspark yordamida yaratilgan. Promptlar `COVER_pv.md` va `IMG_pv.md` da.

## Litsenziya

Hujjat va kod uchun muallifga murojaat qiling. **Personajlarning (doktor, yordamchi Haru, meva pashshasi tadqiqotchisi, hisobchi bot, stajyor Sia, stajyor Moa, oshkor etilmagan X1–X3) ismi, sozlamasi va rasmlari muallif Ahn Sangsun huquqiga ega va ruxsatsiz foydalanib bo‘lmaydi.**

Asos sana 2026-11-24

---

<a id="ru"></a>

# Верно или неверно? — p-value, которое всегда путает, разобранное за один раз

Специальный выпуск лабораторного обзора. Это один HTML-файл без внешних библиотек: открывается двойным щелчком и работает на GitHub Pages по адресу репозитория.

Автор: Ан Сансун ([о себе](https://adminmrobo.github.io/who_am_i/who_am_i.html)) · генеральный директор M-Robo

**Открыть сразу:** https://adminmrobo.github.io/what_is_p_value_lab/index.ru.html

## Язык

Этот цикл доступен на корейском оригинале и на шести переводах.

- Выбор: в верхнем меню выберите поле 🌐 или баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автопереход: при первом открытии корейской страницы, если язык браузера поддерживается, открывается перевод на этот язык. Если вы зашли по адресу перевода, он откроется как есть.
- Добавьте в конец адреса `?lang=en` (или другой код), чтобы открыть сразу на нужном языке.
- Файлы переводов называются `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/what_is_p_value_lab/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/what_is_p_value_lab/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/what_is_p_value_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/what_is_p_value_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/what_is_p_value_lab/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/what_is_p_value_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/what_is_p_value_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Сюжет

В эксперименте стажёра Моа с удобрением для горшков получилось **p = 0,03**.

- **Акт 1 · команда стажёров** — стажёрка Сия, стажёрка Моа и ассистент Хару читают результат и все трое читают его неправильно.
- **Акт 2 · команда X (Секрет)** — X1–X3 считают, что над ними насмехаются, и выходят поправить, но ошибаются ещё убедительнее.
- **Акт 3 · успокоение** — когда две команды спорят, АбаБот (расчёты), Исследователь-дрозофила (воспроизведение) и Доктор (итог) их останавливают, и семь шагов экспериментов проверяют всё по очереди.

| Кто | Заблуждение | Шаг исправления |
|---|---|---|
| Стажёрка Сия | p — вероятность, что нулевая гипотеза верна | ① Мир нулевой гипотезы |
| Ассистент Хару | α 5% — вероятность ошибиться в выводе | ② Тревога при 5% · ③ 1000 исследований |
| Стажёрка Моа | Не значимо — значит, эффекта нет | ④ Пропущенный эффект |
| Секрет X1 | Чем меньше p, тем больше эффект | ⑤ Величина эффекта и размер выборки |
| Секрет X2 | 1 − p — вероятность повторения | ⑥ Кнопка повтора |
| Секрет X3 | 0.049 — зачёт, двадцать признаков — один обязательно «сработает» | ⑤ Порог · ⑥ Двадцать дротиков |
| Общее | Проверка ИИ на обучении и тесте и проверка статистики на генеральной совокупности и выборке | ⑦ Особая беседа |

## Модели, которыми можно управлять

| Шаг | Модель | Что видно |
|---|---|---|
| ① | Симулятор мира нулевой гипотезы | 1000 экспериментов в мире с нулевым эффектом → \|t\| ≥ 2.28 비율이 p(0.029)로 수렴 |
| ② | Модель распределения p-значений | При эффекте 0 p равномерно разбросано, и 5% срабатывают ложно (α) |
| ③ | Решётка из 1000 исследований | При базовой доле 10% и мощности 80% 36% «значимых» — ложные |
| ④ | Модель мощности | Даже при настоящем эффекте с 10 горшками на группу пропускается около 81% |
| ⑤ | Модель с разделением эффекта и выборки | При 10 000 горшков даже разница в 1,25 мм даёт p = 0.0004 / Сравнение 0.049 и 0.051 |
| ⑥ | Кнопка повтора · двадцать дротиков | p = 0,03 — вероятность повтора около 58% / хотя бы один значимый из 20 замеров 64% |
| ⑦ | Модель повторного использования теста | Лучший из 20 моделей с истинными способностями 70% показал 76%, а на новой контрольной — 70% |
| Поединок | Из 100 «значимых» результатов сколько настоящих? | При базовой доле 10% — 64% (дрозофила), при 50% — 94% (АбаБот) → **C условно** |

В конце — **рабочая тетрадь по интерпретации** (10 утверждений верно/неверно), 16 вопросов для проверки, указатель знаний (точки 71, связи 73) и пакет онтологии и библиографии (ZIP).

## Правила чтения цифр

- Цифры симуляций на экране — **пояснительная модель с фиксированным seed**, а не реальные измерения. На каждом холсте есть отметка.
- Средняя разница, стандартное отклонение и число горшков в экспериментах A и B с горшками — примерные значения, а t, p и интервалы рассчитаны по ним (t = 2.277, p = 0.0285 / t = 1.252, p = 0.227).
- Литературные цифры (проект воспроизводимости 97% → 36%, падение на новой контрольной ImageNet на 11–14 п.п. и др.) сопровождаются номерами сносок и источниками внизу страницы.
- Материалы этого репозитория предназначены для обучения.

## Файлы

| Файлы | Содержание |
|---|---|
| `index.html` | Текст (результат сборки, один HTML, внешний запрос только для шрифта) |
| `src/parts/` | Фрагменты текста (шапка · акты 1–3 · шаги ①–⑦ · поединок · итог · данные · общие модули · панели) |
| `src/gen_data.py` | Генерация указателя знаний · JSON-LD · списка литературы (CSL) · метаданных страницы |
| `src/build.py` | Сборка — одна команда `python3 src/build.py` пересоздаёт `index.html` |
| `src/sprites/pack96.js` | 51 выражение персонажей, вырезанное из пакета (96px, 204,5 КБ) |
| `COVER_pv.md` | Инструкция для обложки статьи (русская инструкция + английский промпт + порядок внесения изменений) |
| `IMG_pv.md` | Спецификация для изображений (обложка, финал, миниатюра) |
| `assets/img/` | Картинки обложки, финала, миниатюры и превью для шаринга |
| `cover_manifest.json` | Обложка, сценовые картинки, онтология, статус языков перевода |
| `docs/REVIEW_pv.md` | Журнал проверок и самооценка методики преподавания |

## Рисунок

| Файлы | Размер | Исходная сетка → увеличение |
|---|---|---|
| `assets/img/cover_pv.webp` | 1920×1080 | 480×270 → ×4 (NEAREST, WebP без потерь) |
| `assets/img/sc_pv_outro.webp` | 1200×800 | 300×200 → ×4 |
| `assets/img/cover_pv_thumb.webp` | 810×540 | Центр обложки 405×270 → ×2 |
| `assets/img/cover_pv_og.webp` | 960×504 | Обложка 480×252 → ×2 (превью для шаринга) |

Пиксель-арт в стиле 16-битной RPG, создан в Genspark. Промпты — в `COVER_pv.md` и `IMG_pv.md`.

## Лицензия

По документам и коду обращайтесь к автору. **Имена, описания и изображения персонажей (Доктор, ассистент Хару, Исследователь-дрозофила, АбаБот, стажёрка Сия, стажёрка Моа, Секрет X1–X3) принадлежат правообладателю Ан Сансуну и не могут использоваться без разрешения.**

Дата среза 2026-11-24

---

<a id="vi"></a>

# Đúng hay sai? — Giải thích p-value một lần cho rõ, dù bạn đã nhầm nó nhiều lần

Đây là **bản đặc biệt** của dashboard giải thích Phòng thí nghiệm. Là một tệp HTML đơn không cần thư viện ngoài, nên mở bằng cách nhấp đúp và trên GitHub Pages có thể mở bằng đường dẫn kho lưu trữ.

Bài viết · Ahn Sangsun ([Giới thiệu](https://adminmrobo.github.io/who_am_i/who_am_i.html)) · Giám đốc điều hành M-Robo

**Xem ngay:** https://adminmrobo.github.io/what_is_p_value_lab/index.vi.html

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và 6 bản dịch.

- Cách chọn: chọn ở hộp 🌐 Ngôn ngữ trên menu cùng đầu trang hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn được trình duyệt ghi nhớ.
- Tự động chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt được hỗ trợ thì chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay bằng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mã-ngôn-ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/what_is_p_value_lab/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/what_is_p_value_lab/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/what_is_p_value_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/what_is_p_value_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/what_is_p_value_lab/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/what_is_p_value_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/what_is_p_value_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Tóm tắt nội dung

Trong thí nghiệm phân bón chậu của thực tập sinh Moa, đã có **p = 0,03**.

- **Hồi 1 · Nhóm thực tập** — Thực tập sinh Sia, thực tập sinh Moa và trợ lý Haru đọc kết quả và cả ba đều đọc sai.
- **Hồi 2 · Nhóm X bí mật** — X1~X3 kéo đến đính chính vì "coi chúng tôi là NPC à?", nhưng lại sai một cách thuyết phục hơn.
- **Hồi 3 · Hạ nhiệt** — Khi hai bên cãi nhau, AbaBot (tính toán), Nhà nghiên cứu Ruồi giấm (tái lập) và Tiến sĩ (tổng kết) can ngăn, rồi bảy bước thí nghiệm kiểm chứng từng điểm.

| Ai | Hiểu lầm | Bước đính chính |
|---|---|---|
| Thực tập sinh Sia | p là xác suất giả thuyết vô hiệu đúng | ① Thế giới của giả thuyết vô hiệu |
| Trợ lý Haru | α 5% là xác suất kết luận sai | ② Báo động 5% · ③ 1.000 nghiên cứu |
| Thực tập sinh Moa | Không có ý nghĩa thì không có hiệu ứng | ④ Hiệu ứng bị bỏsót |
| X1 chưa công bố | p càng nhỏ thì hiệu ứng càng lớn | ⑤ Kích thước hiệu ứng và cỡ mẫu |
| X2 chưa công bố | 1 − p là xác suất tái lập | ⑥ Nút tái lập |
| X3 chưa công bố | 0.049 là đậu, đo hai mươi cái thì sẽ vướng một cái | ⑤ Ngưỡng · ⑥ Hai mươi lần ném phi tiêu |
| Tất cả | Kiểm chứng huấn luyện–kiểm tra của AI và kiểm định tổng thể–mẫu của thống kê | ⑦ Đối thoại đặc biệt |

## Mô hình để tự thao tác

| Bước | Mô hình | Thứ hiển thị |
|---|---|---|
| ① | Bộ mô phỏng thế giới giả thuyết vô hiệu | Thí nghiệm 1.000 lần trong thế giới hiệu ứng 0 → \|t\| ≥ 2.28 비율이 p(0.029)로 수렴 |
| ② | Mô hình phân bố p-value | Khi hiệu ứng là 0, p phân tán đều và 5% báo động sai (α) |
| ③ | Lưới 1.000 nghiên cứu | Tỉ lệ nền 10%, power 80% thì 36% kết quả "có ý nghĩa" là giả |
| ④ | Mô hình power | Dù hiệu ứng thật tồn tại, với 10 chậu mỗi nhóm thì bỏ sót khoảng 81% |
| ⑤ | Mô hình tách hiệu ứng và cỡ mẫu | Với 10.000 chậu, chênh lệch 1.25 mm cũng cho p = 0.0004 / so sánh 0.049 và 0.051 |
| ⑥ | Nút tái lập · hai mươi lần ném phi tiêu | Xác suất tái lập của p = 0,03 khoảng 58% / có ít nhất một kết quả có ý nghĩa trong 20 phép đo là 64% |
| ⑦ | Mô hình tái dùng đề thi | Hạng nhất trong 20 mô hình có năng lực 70% hiện 76%, rồi trên đề mới còn 70% |
| Đối đầu | Trong 100 kết quả "có ý nghĩa", bao nhiêu là thật? | Tỉ lệ nền 10% thì 64% (Ruồi giấm), 50% thì 94% (AbaBot) → **C có điều kiện** |

Cuối cùng có **Sổ tay diễn giải** (10 câu Đúng/Sai), 16 câu quiz kiểm tra, chỉ mục tri thức (71 điểm, 73 quan hệ) và gói bản thể học–thư mục (ZIP).

## Quy tắc đọc số liệu

- Mọi số liệu mô phỏng trên màn hình đều là **mô hình minh họa với hạt giống cố định**, không phải số đo thực. Mỗi khung hình có dấu xác nhận.
- Chênh lệch trung bình, độ lệch chuẩn và số chậu của thí nghiệm chậu cây A·B là giá trị ví dụ, còn t·p·khoảng được tính từ các giá trị đó (t = 2.277, p = 0.0285 / t = 1.252, p = 0.227).
- Số liệu văn liệu (tái lập 97% → 36%, ImageNet giảm 11~14%p trên đề mới, v.v.) có số chú thích và nguồn ở chân trang.
- Tài liệu trong kho này chỉ dành cho mục đích giáo dục.

## Tệp

| Tệp | Nội dung |
|---|---|
| `index.html` | Nội dung (kết quả build, một HTML đơn, chỉ một yêu cầu ngoài là phông chữ) |
| `src/parts/` | Các đoạn nội dung (đầu trang, Hồi 1–3, bước ①~⑦, đối đầu, tổng kết, dữ liệu, mô-đun dùng chung, bảng điều khiển) |
| `src/gen_data.py` | Tạo chỉ mục tri thức·JSON-LD·tài liệu tham khảo (CSL)·siêu dữ liệu trang |
| `src/build.py` | Lắp ráp — chỉ cần `python3 src/build.py` một lần là `index.html` được tạo lại |
| `src/sprites/pack96.js` | 51 biểu cảm lấy từ bộ nhân vật (96px, 204,5 KB) |
| `COVER_pv.md` | Chỉ dẫn ảnh bìa bài viết (chỉ dẫn tiếng Hàn + prompt tiếng Anh + quy trình phản hồi) |
| `IMG_pv.md` | Bản đặc tả sản xuất hình ảnh (bìa, phần kết, thumbnail) |
| `assets/img/` | Hình bìa, kết, thumbnail, ảnh xem trước chia sẻ |
| `cover_manifest.json` | Hình bìa và hình cảnh, bản thể học, tình trạng ngôn ngữ dịch |
| `docs/REVIEW_pv.md` | Ghi chép kiểm tra và tự chấm phương pháp giảng dạy |

## Hình

| Tệp | Kích thước | Lưới gốc → phóng to |
|---|---|---|
| `assets/img/cover_pv.webp` | 1920×1080 | 480×270 → ×4 (NEAREST, WebP không mất dữ liệu) |
| `assets/img/sc_pv_outro.webp` | 1200×800 | 300×200 → ×4 |
| `assets/img/cover_pv_thumb.webp` | 810×540 | Giữa ảnh bìa 405×270 → ×2 |
| `assets/img/cover_pv_og.webp` | 960×504 | Ảnh bìa 480×252 → ×2 (xem trước chia sẻ) |

Pixel art RPG 16-bit, sản xuất bằng Genspark. Prompt nằm trong `COVER_pv.md`, `IMG_pv.md`.

## Giấy phép

Vui lòng liên hệ tác giả về tài liệu và mã nguồn. **Tên, thiết lập và hình vẽ của nhân vật (Tiến sĩ, trợ lý Haru, Nhà nghiên cứu Ruồi giấm, AbaBot, thực tập sinh Sia, thực tập sinh Moa, X1~X3 bí mật) thuộc về tác giả Ahn Sangsun và không được sử dụng khi chưa được phép.**

Thời điểm tham chiếu 2026-11-24

---

<a id="vi"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# Đúng hay sai? — Giải thích p-value một lần cho rõ, dù bạn đã nhầm nó nhiều lần

Đây là **bản đặc biệt** của dashboard giải thích Phòng thí nghiệm. Là một tệp HTML đơn không cần thư viện ngoài, nên mở bằng cách nhấp đúp và trên GitHub Pages có thể mở bằng đường dẫn kho lưu trữ.

Bài viết · Ahn Sangsun ([Giới thiệu](https://adminmrobo.github.io/who_am_i/who_am_i.html)) · Giám đốc điều hành M-Robo

**Xem ngay:** https://adminmrobo.github.io/what_is_p_value_lab/index.vi.html

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và 6 bản dịch.

- Cách chọn: chọn ở hộp 🌐 Ngôn ngữ trên menu cùng đầu trang hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn được trình duyệt ghi nhớ.
- Tự động chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt được hỗ trợ thì chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay bằng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mã-ngôn-ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/what_is_p_value_lab/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/what_is_p_value_lab/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/what_is_p_value_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/what_is_p_value_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/what_is_p_value_lab/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/what_is_p_value_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/what_is_p_value_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Tóm tắt nội dung

Trong thí nghiệm phân bón chậu của thực tập sinh Moa, đã có **p = 0,03**.

- **Hồi 1 · Nhóm thực tập** — Thực tập sinh Sia, thực tập sinh Moa và trợ lý Haru đọc kết quả và cả ba đều đọc sai.
- **Hồi 2 · Nhóm X bí mật** — X1~X3 kéo đến đính chính vì "coi chúng tôi là NPC à?", nhưng lại sai một cách thuyết phục hơn.
- **Hồi 3 · Hạ nhiệt** — Khi hai bên cãi nhau, AbaBot (tính toán), Nhà nghiên cứu Ruồi giấm (tái lập) và Tiến sĩ (tổng kết) can ngăn, rồi bảy bước thí nghiệm kiểm chứng từng điểm.

| Ai | Hiểu lầm | Bước đính chính |
|---|---|---|
| Thực tập sinh Sia | p là xác suất giả thuyết vô hiệu đúng | ① Thế giới của giả thuyết vô hiệu |
| Trợ lý Haru | α 5% là xác suất kết luận sai | ② Báo động 5% · ③ 1.000 nghiên cứu |
| Thực tập sinh Moa | Không có ý nghĩa thì không có hiệu ứng | ④ Hiệu ứng bị bỏsót |
| X1 chưa công bố | p càng nhỏ thì hiệu ứng càng lớn | ⑤ Kích thước hiệu ứng và cỡ mẫu |
| X2 chưa công bố | 1 − p là xác suất tái lập | ⑥ Nút tái lập |
| X3 chưa công bố | 0.049 là đậu, đo hai mươi cái thì sẽ vướng một cái | ⑤ Ngưỡng · ⑥ Hai mươi lần ném phi tiêu |
| Tất cả | Kiểm chứng huấn luyện–kiểm tra của AI và kiểm định tổng thể–mẫu của thống kê | ⑦ Đối thoại đặc biệt |

## Mô hình để tự thao tác

| Bước | Mô hình | Thứ hiển thị |
|---|---|---|
| ① | Bộ mô phỏng thế giới giả thuyết vô hiệu | Thí nghiệm 1.000 lần trong thế giới hiệu ứng 0 → \|t\| ≥ 2.28 비율이 p(0.029)로 수렴 |
| ② | Mô hình phân bố p-value | Khi hiệu ứng là 0, p phân tán đều và 5% báo động sai (α) |
| ③ | Lưới 1.000 nghiên cứu | Tỉ lệ nền 10%, power 80% thì 36% kết quả "có ý nghĩa" là giả |
| ④ | Mô hình power | Dù hiệu ứng thật tồn tại, với 10 chậu mỗi nhóm thì bỏ sót khoảng 81% |
| ⑤ | Mô hình tách hiệu ứng và cỡ mẫu | Với 10.000 chậu, chênh lệch 1.25 mm cũng cho p = 0.0004 / so sánh 0.049 và 0.051 |
| ⑥ | Nút tái lập · hai mươi lần ném phi tiêu | Xác suất tái lập của p = 0,03 khoảng 58% / có ít nhất một kết quả có ý nghĩa trong 20 phép đo là 64% |
| ⑦ | Mô hình tái dùng đề thi | Hạng nhất trong 20 mô hình có năng lực 70% hiện 76%, rồi trên đề mới còn 70% |
| Đối đầu | Trong 100 kết quả "có ý nghĩa", bao nhiêu là thật? | Tỉ lệ nền 10% thì 64% (Ruồi giấm), 50% thì 94% (AbaBot) → **C có điều kiện** |

Cuối cùng có **Sổ tay diễn giải** (10 câu Đúng/Sai), 16 câu quiz kiểm tra, chỉ mục tri thức (71 điểm, 73 quan hệ) và gói bản thể học–thư mục (ZIP).

## Quy tắc đọc số liệu

- Mọi số liệu mô phỏng trên màn hình đều là **mô hình minh họa với hạt giống cố định**, không phải số đo thực. Mỗi khung hình có dấu xác nhận.
- Chênh lệch trung bình, độ lệch chuẩn và số chậu của thí nghiệm chậu cây A·B là giá trị ví dụ, còn t·p·khoảng được tính từ các giá trị đó (t = 2.277, p = 0.0285 / t = 1.252, p = 0.227).
- Số liệu văn liệu (tái lập 97% → 36%, ImageNet giảm 11~14%p trên đề mới, v.v.) có số chú thích và nguồn ở chân trang.
- Tài liệu trong kho này chỉ dành cho mục đích giáo dục.

## Tệp

| Tệp | Nội dung |
|---|---|
| `index.html` | Nội dung (kết quả build, một HTML đơn, chỉ một yêu cầu ngoài là phông chữ) |
| `src/parts/` | Các đoạn nội dung (đầu trang, Hồi 1–3, bước ①~⑦, đối đầu, tổng kết, dữ liệu, mô-đun dùng chung, bảng điều khiển) |
| `src/gen_data.py` | Tạo chỉ mục tri thức·JSON-LD·tài liệu tham khảo (CSL)·siêu dữ liệu trang |
| `src/build.py` | Lắp ráp — chỉ cần `python3 src/build.py` một lần là `index.html` được tạo lại |
| `src/sprites/pack96.js` | 51 biểu cảm lấy từ bộ nhân vật (96px, 204,5 KB) |
| `COVER_pv.md` | Chỉ dẫn ảnh bìa bài viết (chỉ dẫn tiếng Hàn + prompt tiếng Anh + quy trình phản hồi) |
| `IMG_pv.md` | Bản đặc tả sản xuất hình ảnh (bìa, phần kết, thumbnail) |
| `assets/img/` | Hình bìa, kết, thumbnail, ảnh xem trước chia sẻ |
| `cover_manifest.json` | Hình bìa và hình cảnh, bản thể học, tình trạng ngôn ngữ dịch |
| `docs/REVIEW_pv.md` | Ghi chép kiểm tra và tự chấm phương pháp giảng dạy |

## Hình

| Tệp | Kích thước | Lưới gốc → phóng to |
|---|---|---|
| `assets/img/cover_pv.webp` | 1920×1080 | 480×270 → ×4 (NEAREST, WebP không mất dữ liệu) |
| `assets/img/sc_pv_outro.webp` | 1200×800 | 300×200 → ×4 |
| `assets/img/cover_pv_thumb.webp` | 810×540 | Giữa ảnh bìa 405×270 → ×2 |
| `assets/img/cover_pv_og.webp` | 960×504 | Ảnh bìa 480×252 → ×2 (xem trước chia sẻ) |

Pixel art RPG 16-bit, sản xuất bằng Genspark. Prompt nằm trong `COVER_pv.md`, `IMG_pv.md`.

## Giấy phép

Vui lòng liên hệ tác giả về tài liệu và mã nguồn. **Tên, thiết lập và hình vẽ của nhân vật (Tiến sĩ, trợ lý Haru, Nhà nghiên cứu Ruồi giấm, AbaBot, thực tập sinh Sia, thực tập sinh Moa, X1~X3 bí mật) thuộc về tác giả Ahn Sangsun và không được sử dụng khi chưa được phép.**

Thời điểm tham chiếu 2026-11-24

---

<a id="en"></a>

# Is it right or wrong? — Understanding the p-value you always get confused about, in one go

This is a **special edition** of the lab explainer dashboard. It is a single HTML file with no external libraries, so it opens with a double-click and loads from the repository URL on GitHub Pages.

Written by Ahn Sangsun ([About](https://adminmrobo.github.io/who_am_i/who_am_i.html)) · CEO, M-Robo Inc.

**Open now:** https://adminmrobo.github.io/what_is_p_value_lab/index.en.html

## Language

This series is available in the original Korean and six translations.

- To choose: use the 🌐 language selector in the top menu or the 🌐 banner in the lower right. Your choice is remembered in the browser.
- Auto-switch: on first visit to the Korean page, if the browser language is supported, it moves you to that language version. Opening a translated address keeps that version.
- Append `?lang=en` (and so on) to the address to open it directly in that language.
- Translated files are named `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | Open now |
|---|---|---|
| 한국어 | `index.html` | [Open now](https://adminmrobo.github.io/what_is_p_value_lab/index.html) |
| English | `index.en.html` | [Open now](https://adminmrobo.github.io/what_is_p_value_lab/index.en.html) |
| 中文 | `index.zh.html` | [Open now](https://adminmrobo.github.io/what_is_p_value_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Open now](https://adminmrobo.github.io/what_is_p_value_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open now](https://adminmrobo.github.io/what_is_p_value_lab/index.uz.html) |
| Русский | `index.ru.html` | [Open now](https://adminmrobo.github.io/what_is_p_value_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open now](https://adminmrobo.github.io/what_is_p_value_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Storyline

In intern Moa's fertilizer-on-pots experiment, **p = 0.03** came out.

- **Act 1 · Intern team** — Intern Sia, Intern Moa, and assistant Haru read the result and all three misread it.
- **Act 2 · Secret team X** — X1 to X3 rush in, insisting "you're treating us as NPCs!" to set things straight, but they are wrong in a more convincing way.
- **Act 3 · Calming down** — As the two sides argue, AbaBot (calculation), the Fruit Fly Researcher (replication), and the Doctor (summary) step in and check each point one by one through seven stages of experiments.

| Who | Misconception | Correcting stage |
|---|---|---|
| Intern Sia | p is the probability the null hypothesis is true | ① The null-hypothesis world |
| Assistant Haru | α of 5% is the probability the conclusion is wrong | ② 5% alarm · ③ 1,000 studies |
| Intern Moa | If not significant, there is no effect | ④ The effect that was missed |
| Secret X1 | The smaller p, the bigger the effect | ⑤ Effect size and sample size |
| Secret X2 | 1 − p is the replication probability | ⑥ The replicate button |
| Secret X3 | 0.049 passes, and measuring twenty times, one always gets caught | ⑤ The threshold · ⑥ Twenty darts |
| Both | AI training/test validation and statistical population/sample validation | ⑦ Special roundtable |

## Models you can touch

| Step | Model | What you see |
|---|---|---|
| ① | Null-world simulator | 1,000 experiments in a world with effect 0 → \|t\| ≥ 2.28 비율이 p(0.029)로 수렴 |
| ② | p-value distribution model | With zero effect, p spreads evenly and 5% rings falsely (α) |
| ③ | Grid of 1,000 studies | With base rate 10% and power 80%, 36% of 'significant' results are false |
| ④ | Power model | Even with a real effect, at 10 pots per group about 81% are missed |
| ⑤ | Effect and sample separation model | With 10,000 pots, even a 1.25 mm difference gives p = 0.0004 / comparing 0.049 and 0.051 |
| ⑥ | Replicate button · twenty darts | Replication probability of p = 0.03 is about 58% / at least one significant in 20 measurements 64% |
| ⑦ | Test set reuse model | Of 20 models with 70% skill, the top one appeared at 76%, then fell to 70% on a new test set |
| Showdown | Of 100 "significant" results, how many are real? | With base rate 10%, 64% (Fruit Fly); at 50%, 94% (AbaBot) → **C conditional** |

At the end there is an **interpretation workbench** (10 statements, true/false), a 16-question quiz, a knowledge index (71 nodes, 73 relations), and an ontology & bibliography package (ZIP).

## Rules for reading the numbers

- All simulation figures on screen are **illustrative models with fixed seeds**, not real measurements. Each canvas carries a stamp to that effect.
- The average difference, standard deviation, and pot counts for fertilizer experiments A and B are example values; t, p, and intervals were calculated from them (t = 2.277, p = 0.0285 / t = 1.252, p = 0.227).
- Literature figures (for example, reproducibility project 97% → 36%, ImageNet drop of 11–14 points on a new test set) carry footnote numbers and sources in the footer.
- The materials in this repository are for educational use.

## Files

| Files | Content |
|---|---|
| `index.html` | Body (build output, single HTML, one external request for a font) |
| `src/parts/` | Body fragments (header, Acts 1–3, stages ①–⑦, showdown, summary, data, shared module, panels) |
| `src/gen_data.py` | Generation of knowledge index, JSON-LD, bibliography (CSL), and page metadata |
| `src/build.py` | Assembly — a single `python3 src/build.py` rebuilds `index.html` |
| `src/sprites/pack96.js` | 51 expressions extracted from the character pack (96px, 204.5 KB) |
| `COVER_pv.md` | Cover instruction for the post (Korean instructions + English prompt + update procedure) |
| `IMG_pv.md` | Image production spec (cover, outro, thumbnail) |
| `assets/img/` | Cover, outro, thumbnail, and share preview images |
| `cover_manifest.json` | Cover and scene art, ontology, translation language status |
| `docs/REVIEW_pv.md` | Review log and self-scoring of teaching method |

## Figure

| Files | Size | Original grid → enlarged |
|---|---|---|
| `assets/img/cover_pv.webp` | 1920×1080 | 480×270 → ×4 (NEAREST, lossless WebP) |
| `assets/img/sc_pv_outro.webp` | 1200×800 | 300×200 → ×4 |
| `assets/img/cover_pv_thumb.webp` | 810×540 | Center of cover 405×270 → ×2 |
| `assets/img/cover_pv_og.webp` | 960×504 | Cover 480×252 → ×2 (share preview) |

16-bit RPG pixel art, produced with Genspark. Prompts are in `COVER_pv.md` and `IMG_pv.md`.

## License

For documents and code, please contact the author. **The names, settings, and artwork of the characters (the Doctor, assistant Haru, Fruit Fly Researcher, AbaBot, Intern Sia, Intern Moa, Secret X1–X3) belong to the copyright holder, Ahn Sangsun, and may not be used without permission.**

As of 2026-11-24

---

<a id="zh"></a>

# 到底是对还是错？——每次都混淆的 p-value，一次弄懂

这是实验室解说仪表盘的**特别篇**。这是不依赖外部库的单一 HTML 文件，双击即可打开，在 GitHub Pages 上也可以直接用仓库地址打开。

文章 · 安相善（[简介](https://adminmrobo.github.io/who_am_i/who_am_i.html)） · M-Robo 公司 CEO

**直接查看：** https://adminmrobo.github.io/what_is_p_value_lab/index.zh.html

## 语言

本系列有韩语原版和 6 个外语版本。

- 选择方法：在页面顶部菜单的 🌐 语言选择框或右下角的 🌐 横幅中选择。所选语言会保存在浏览器中。
- 自动切换：首次进入韩语页面时，如果浏览器语言是受支持的语言，会切换到该语言版本。通过译文地址进入则直接打开。
- 在地址末尾加上 `?lang=en` 等即可直接以该语言打开。
- 语言版文件名的格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/what_is_p_value_lab/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/what_is_p_value_lab/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/what_is_p_value_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/what_is_p_value_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/what_is_p_value_lab/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/what_is_p_value_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/what_is_p_value_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 剧情

在实习生茉雅的花盆肥料实验中，得到了 **p = 0.03**。

- **第一幕 · 实习生组** — 实习生西娅、实习生茉雅、助手 Haru 读取结果，三人都读错了。
- **第二幕 · 未公开 X 组** — X1~X3 说“你们把我们当 NPC 无视吗”，冲去纠正，却以更有说服力的方式出错。
- **第三幕 · 平息** — 两组争执时，算盘宝（计算）、果蝇研究员（重现）、博士（整理）出面劝阻，并通过七步实验逐一核实。

| 人物 | 误解 | 纠正的步骤 |
|---|---|---|
| 实习生西娅 | p 是零假设为真的概率 | ① 零假设的世界 |
| 助手哈鲁 | α 5% 是结论出错的概率 | ② 5%警报 · ③ 1,000项研究 |
| 实习生茉雅 | 不显著就说明没有效果 | ④ 漏掉的效果 |
| 未公开 X1 | p 越小，效果越大 | ⑤ 效果大小与样本大小 |
| 未公开 X2 | 1 − p 就是重现概率 | ⑥ 重现按钮 |
| 未公开 X3 | 0.049 合格，测二十次总会有一个中 | ⑤ 门槛 · ⑥ 二十支飞镖 |
| 全部 | AI 的训练·测试验证与统计的总体·样本验证 | ⑦ 特别对谈 |

## 可直接操作的模型

| 步骤 | 模型 | 可见内容 |
|---|---|---|
| ① | 零假设世界模拟器 | 效应为0的世界里做1,000次实验 → \|t\| ≥ 2.28 비율이 p(0.029)로 수렴 |
| ② | p 值分布模型 | 效果为 0 时 p 均匀分散，5% 会错误拉响（α） |
| ③ | 1,000项研究方格 | 基础率 10%、检定力 80% 时，“显著”中有 36% 是假的 |
| ④ | 检定力模型 | 即使效果真实存在，每组 10 个花盆时约有 81% 被漏掉 |
| ⑤ | 效果·样本分离模型 | 每组10,000盆的话，1.25mm的差距也是p = 0.0004 / 对比0.049与0.051 |
| ⑥ | 重现按钮 · 二十支飞镖 | p = 0.03 的重现概率约 58% / 测量 20 次中至少一个显著 64% |
| ⑦ | 试卷复用模型 | 实力 70% 的 20 个模型中第 1 名在试卷上显示为 76%，在新试卷上变为 70% |
| 对决 | 100 个“显著”结果中，真实的有多少？ | 基础率 10% 时为 64%（果蝇），50% 时为 94%（算盘宝）→ **C 有条件** |

最后有**解读练习台**（10 句判断对错）、16 道测验题、知识索引（节点 71·关系 73）以及本体·文献包（ZIP）。

## 读数字的规则

- 画面中的模拟数值都是**固定随机种子的说明用模型**，并非实际测量值。每个画布都标有印章。
- 花盆实验 A·B 的平均差、标准差和花盆数为示例值，t、p、区间由这些值计算（t = 2.277，p = 0.0285 / t = 1.252，p = 0.227）。
- 文献数值（重现项目 97% → 36%，ImageNet 新试卷下降 11~14 个百分点等）附有脚注编号和页脚出处。
- 本仓库的资料仅供教学使用。

## 文件

| 文件 | 内容 |
|---|---|
| `index.html` | 正文（构建产物，单一 HTML，外部请求仅一个字体） |
| `src/parts/` | 正文片段（头部·第 1~3 幕·①~⑦步骤·对决·总结·数据·公共模块·面板） |
| `src/gen_data.py` | 生成知识索引·JSON-LD·参考文献（CSL）·页面元数据 |
| `src/build.py` | 组装 — 运行一次 `python3 src/build.py` 即可重新生成 `index.html` |
| `src/sprites/pack96.js` | 从角色包提取的 51 种表情（96px，204.5 KB） |
| `COVER_pv.md` | 文章封面指令（韩语指令 + 英文提示词 + 修改流程） |
| `IMG_pv.md` | 图像制作说明（封面·结尾·缩略图） |
| `assets/img/` | 封面·结尾·缩略图·分享预览图 |
| `cover_manifest.json` | 封面·场景图，本体，翻译语言现状 |
| `docs/REVIEW_pv.md` | 检查记录与教学方法自评 |

## 图

| 文件 | 尺寸 | 原始网格 → 放大 |
|---|---|---|
| `assets/img/cover_pv.webp` | 1920×1080 | 480×270 → ×4（NEAREST，无损 WebP） |
| `assets/img/sc_pv_outro.webp` | 1200×800 | 300×200 → ×4 |
| `assets/img/cover_pv_thumb.webp` | 810×540 | 封面中央 405×270 → ×2 |
| `assets/img/cover_pv_og.webp` | 960×504 | 封面 480×252 → ×2（分享预览） |

16 位 RPG 像素风，由 Genspark 制作。提示词见 `COVER_pv.md`、`IMG_pv.md`。

## 许可

文档与代码请咨询作者。**角色（博士、助手 Haru、果蝇研究员、算盘宝、实习生西娅、实习生茉雅、未公开 X1~X3）的名称、设定与画作的著作权归作者安相善所有，未经许可不得使用。**

截至 2026-11-24

---

<a id="ja"></a>

# 合っているのか、間違っているのか？ — いつも混乱する p-value を一度で理解する

研究室解説ダッシュボードの**特別編**です。外部ライブラリのない単一の HTML ファイルなので、ダブルクリックでそのまま開き、GitHub Pages ではリポジトリのアドレスからそのまま開けます。

文・Ahn Sangsun ([紹介](https://adminmrobo.github.io/who_am_i/who_am_i.html)) · (株)M-Robo 代表

**今すぐ見る:** https://adminmrobo.github.io/what_is_p_value_lab/index.ja.html

## 言語

このシリーズは韓国語の原本と外国語版 6 つで見られます。

- 選び方: 画面最上部のメニューの 🌐 言語選択ボックスか、右下の 🌐 バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え: 韓国語ページに初めて来たとき、ブラウザの言語が対応言語なら、その言語版へ移ります。翻訳版のアドレスから入った場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐ開きます。
- 言語版ファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | 今すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [今すぐ見る](https://adminmrobo.github.io/what_is_p_value_lab/index.html) |
| English | `index.en.html` | [今すぐ見る](https://adminmrobo.github.io/what_is_p_value_lab/index.en.html) |
| 中文 | `index.zh.html` | [今すぐ見る](https://adminmrobo.github.io/what_is_p_value_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [今すぐ見る](https://adminmrobo.github.io/what_is_p_value_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [今すぐ見る](https://adminmrobo.github.io/what_is_p_value_lab/index.uz.html) |
| Русский | `index.ru.html` | [今すぐ見る](https://adminmrobo.github.io/what_is_p_value_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [今すぐ見る](https://adminmrobo.github.io/what_is_p_value_lab/index.vi.html) |
<!-- /i18n:langtable -->

## あらすじ

インターンのモアが行った肥料と鉢の実験で **p = 0.03** が出ました。

- **第 1 幕 · インターン班** — インターンのシア、インターンのモア、助手のハルが結果を読み、三人とも誤って読みます。
- **第 2 幕 · 未公開 X 班** — X1〜X3 が「俺たちを NPC扱いするのか」と正しに出てきますが、もっともらしく間違えます。
- **第 3 幕 · 鎮静** — 二つの班が争うと、アバボット (計算)、フルーツ蠅の研究員 (再現)、博士 (整理) が止め、七段階の実験で一つずつ確かめます。

| 誰 | 誤解 | 正す段階 |
|---|---|---|
| インターンのシア | p は帰無仮説が正しい確率 | ① 帰無仮説の世界 |
| 助手のハル | α 5% は結論が誤る確率 | ② 5%の警報 · ③ 研究1,000本 |
| インターンのモア | 有意でなければ効果はない | ④ 捉えられなかった効果 |
| 未公開 X1 | pが小さいほど効果が大きい | ⑤ 効果の大きさと標本の大きさ |
| 未公開 X2 | 1 − p は再現確率 | ⑥ 再現ボタン |
| 未公開 X3 | 0.049は合格、二十個測れば一つは引っかかる | ⑤ 境界線 · ⑥ ダーツ二十本 |
| すべて | AI の学習・テストの検証と統計の母集団・標本の検証 | ⑦ 特別対談 |

## 直接触れるモデル

| 段階 | モデル | 見えるもの |
|---|---|---|
| ① | 帰無仮説の世界シミュレーター | 効果0の世界で実験1,000回 → \|t\| ≥ 2.28 비율이 p(0.029)로 수렴 |
| ② | p 値の分布モデル | 効果 0 なら p は一様に散らばり、5% が誤って鳴る (α) |
| ③ | 研究1,000本のグリッド | 基礎率 10%・検出力 80% なら「有意」の 36% が偽 |
| ④ | 検出力モデル | 効果が本当にあっても鉢 10 個ずつなら約 81% を見逃す |
| ⑤ | 効果・標本分離モデル | 鉢植え10,000個なら、1.25mmの差でもp = 0.0004 / 0.049と0.051の比較 |
| ⑥ | 再現ボタン · ダーツ二十本 | p = 0.03 の再現確率 約 58% / 測定 20 個のうち一つ以上有意 64% |
| ⑦ | 試験紙の再利用モデル | 実力 70% のモデル 20 個中の 1 位が 76% に見え、新しい試験紙で 70% に |
| 対決 | 「有意」な結果 100 個のうち本物は？ | 基礎率 10% なら 64% (フルーツ蠅)、50% なら 94% (アバボット) → **C 条件付き** |

最後に**解釈の練習帳** (文 10 個の ○×)、確認クイズ 16 問、知識索引 (点 71・関係 73)、オントロジー・書誌パッケージ (ZIP) があります。

## 数字の読み方のルール

- 画面のシミュレーション数値はすべて**シードを固定した説明用のモデル**で、実際の測定値ではありません。キャンバスごとにスタンプが付いています。
- 鉢実験 A・B の平均の差・標準偏差・鉢の数は例示値で、t・p・区間はその値から計算しました (t = 2.277, p = 0.0285 / t = 1.252, p = 0.227)。
- 文献の数値 (再現プロジェクト 97% → 36%、ImageNet の新しいテストで 11〜14%p 低下 など) には脚注番号と末尾の出典が付いています。
- このリポジトリの資料は教育用です。

## ファイル

| ファイル | 内容 |
|---|---|
| `index.html` | 本文 (ビルド結果、単一 HTML、外部リクエストはフォント一つ) |
| `src/parts/` | 本文の断片 (頭・1〜3 幕・①〜⑦段階・対決・整理・データ・共通モジュール・パネル) |
| `src/gen_data.py` | 知識索引・JSON-LD・参考文献 (CSL)・ページメタの生成 |
| `src/build.py` | 組み立て — `python3 src/build.py` を一度実行すると `index.html` が作り直されます |
| `src/sprites/pack96.js` | キャラクターパックから切り出した表情 51 種 (96px, 204.5 KB) |
| `COVER_pv.md` | 記事の表紙の指示文 (韓国語の指示 + 英語のプロンプト + 反映手順) |
| `IMG_pv.md` | 画像制作の仕様書 (表紙・アウトロ・サムネイル) |
| `assets/img/` | 表紙・アウトロ・サムネイル・共有プレビューの絵 |
| `cover_manifest.json` | 表紙・場面の絵、オントロジー、翻訳言語の状況 |
| `docs/REVIEW_pv.md` | 点検の記録と教授法の自己採点 |

## 図

| ファイル | 大きさ | 元の格子 → 拡大 |
|---|---|---|
| `assets/img/cover_pv.webp` | 1920×1080 | 480×270 → ×4 (NEAREST, 無損失 WebP) |
| `assets/img/sc_pv_outro.webp` | 1200×800 | 300×200 → ×4 |
| `assets/img/cover_pv_thumb.webp` | 810×540 | 表紙の中央 405×270 → ×2 |
| `assets/img/cover_pv_og.webp` | 960×504 | 表紙 480×252 → ×2 (共有プレビュー) |

16 ビット RPG ドット絵、Genspark で制作。プロンプトは `COVER_pv.md`、`IMG_pv.md` にあります。

## ライセンス

文書とコードは著者にお問い合わせください。**キャラクター (博士・助手のハル・フルーツ蠅の研究員・アバボット・インターンのシア・インターンのモア・未公開 X1〜X3) の名前・設定・絵は著作権者の Ahn Sangsun に帰属し、許可なく使用することはできません。**

基準時点 2026-11-24

---

<a id="uz"></a>

# Bu haqiqatmi yoki yo‘qmi? — har safar chalkashadigan p-value ni bir marta tushunish

Tadqiqot laboratoriyasi tushuntirish dashbordining **maxsus sonidir**. Tashqi kutubxonasiz yagona HTML fayl, shuning uchun ikki marta bosish bilan ochiladi, GitHub Pages da esa repozitoriy manzili orqali ochiladi.

Matn · Ahn Sangsun ([tanishtiruv](https://adminmrobo.github.io/who_am_i/who_am_i.html)) · (MChJ) M-Robo rahbari

**To‘g‘ridan-to‘g‘ri ochish:** https://adminmrobo.github.io/what_is_p_value_lab/index.uz.html

## Til

Bu seriya koreys asl nusxasi va 6 ta chet el tilidagi nashri bilan o‘qiladi.

- Tanlash: yuqori menyudagi 🌐 til tanlash kutisi yoki pastki o‘ng burchakdagi 🌐 banner orqali. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik o‘tish: koreyscha sahifaga birinchi marta kirilganda, brauzer tili qo‘llab-quvvatlansa, o‘sha tildagi nashrga o‘tiladi. Tarjima manzili bilan kirilsa, o‘sha holatda ochiladi.
- Manzil oxiriga `?lang=en` kabi qo‘shsangiz, o‘sha tilda to‘g‘ridan-to‘g‘ri ochiladi.
- Tildagi fayl nomi `nom.tilkodi.html` ko‘rinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | To‘g‘ridan-to‘g‘ri ochish |
|---|---|---|
| 한국어 | `index.html` | [To‘g‘ridan-to‘g‘ri ochish](https://adminmrobo.github.io/what_is_p_value_lab/index.html) |
| English | `index.en.html` | [To‘g‘ridan-to‘g‘ri ochish](https://adminmrobo.github.io/what_is_p_value_lab/index.en.html) |
| 中文 | `index.zh.html` | [To‘g‘ridan-to‘g‘ri ochish](https://adminmrobo.github.io/what_is_p_value_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [To‘g‘ridan-to‘g‘ri ochish](https://adminmrobo.github.io/what_is_p_value_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [To‘g‘ridan-to‘g‘ri ochish](https://adminmrobo.github.io/what_is_p_value_lab/index.uz.html) |
| Русский | `index.ru.html` | [To‘g‘ridan-to‘g‘ri ochish](https://adminmrobo.github.io/what_is_p_value_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [To‘g‘ridan-to‘g‘ri ochish](https://adminmrobo.github.io/what_is_p_value_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Syujet

Stajyor Moaning o‘g‘it tajribasida **p = 0.03** chiqdi.

- **1-pardа · Stajyorlar jamoasi** — stajyor Sia, stajyor Moa va yordamchi Haru natijani o‘qiydi va uchalasi ham noto‘g‘ri o‘qiydi.
- **2-pardа · Oshkor etilmagan X jamoasi** — X1–X3 “bizni NPC deb mensimaysizmi?” deb tuzatishga chiqadi, lekin yanada ishonarli xato qiladi.
- **3-pardа · Tinchlanish** — ikki tomon tortishganda, hisobchi bot (hisob), meva pashshasi tadqiqotchisi (takror) va doktor (xulosa) ajratadi va yetti bosqichli tajriba bilan birma-bir tekshiriladi.

| Kim | Xato | Tuzatish bosqichi |
|---|---|---|
| Stajyor Sia | p — nol gipoteza to‘g‘ri bo‘lish ehtimoli | ① nol gipotezaning dunyosi |
| Yordamchi Haru | α 5% — xulosa xato bo‘lish ehtimoli | ② 5% signal · ③ 1,000 ta tadqiqot |
| Stajyor Moa | Ahamiyatsiz bo‘lsa, effekt yo‘q | ④ o‘tkazib yuborilgan effekt |
| Maxfiy X1 | p qancha kichik boʻlsa, effekt shuncha katta | ⑤ effekt kattaligi va namuna hajmi |
| Maxfiy X2 | 1 − p — takror topilish ehtimoli | ⑥ takrorlash tugmasi |
| Maxfiy X3 | 0.049 o‘tdi, yigirmata o‘lchovda bittasi ilinadi | ⑤ chegara · ⑥ yigirma o‘q |
| Ikkalasi uchun umumiy | AI da o‘qitish–test tekshiruvi va statistikada populyatsiya–namuna tekshiruvi | ⑦ maxsus suhbat |

## Qo‘lda sinaladigan modellar

| Bosqich | Model | Ko‘rinadigan narsa |
|---|---|---|
| ① | Nol gipoteza dunyosi simulyatori | Ta’siri 0 bo‘lgan dunyoda 1,000 tajriba → \|t\| ≥ 2.28 비율이 p(0.029)로 수렴 |
| ② | p-qiymat taqsimoti modeli | effekt 0 bo‘lsa p teng taqsimlanadi va 5% noto‘g‘ri chalinadi (α) |
| ③ | 1,000 tadqiqot to‘ri | asos stavka 10%, quvvat 80% bo‘lsa, “ahamiyatli”larning 36% i soxta |
| ④ | quvvat modeli | effekt haqiqatan bor bo‘lsa ham, gullar 10 tadan bo‘lsa, taxminan 81% o‘tkazib yuboriladi |
| ⑤ | effekt va namuna ajratilgan model | 10,000 ta gulli idishda 1.25 mm farq ham p = 0.0004 / 0.049 va 0.051 solishtirish |
| ⑥ | takrorlash tugmasi · yigirma o‘q | p = 0.03 ning takror topilishi taxminan 58% / 20 o‘lchovda kamida bittasi ahamiyatli 64% |
| ⑦ | test varag‘ini qayta ishlatish modeli | mahorati 70% bo‘lgan 20 modeldan 1-o‘rin 76% ko‘rindi, yangi varaqda esa 70% chiqdi |
| Bellashuv | “Ahamiyatli” natijalarning 100 tasidan haqiqiysi qaysi? | asos stavka 10% bo‘lsa 64% (fizika), 50% bo‘lsa 94% (hisobchi) → **C shartli** |

Oxirida **talqin mashqlari** (10 ta gap, to‘g‘ri/noto‘g‘ri), 16 savollik test, bilimlar indeksi (nuqta 71, bog‘liqlik 73) va ontologiya va bibliografiya to‘plami (ZIP) bor.

## Raqamlarni o‘qish qoidasi

- Ekrandagi simulyatsiya raqamlarining hammasi **tohmi o‘zgarmas, tushuntirish uchun model**, haqiqiy o‘lchov qiymatlari emas. Har bir rasmda belgi bor.
- Gul tajribasi A va B ning o‘rtacha farqi, standart og‘ish va gullar soni misol qiymatlari, t, p va intervallar shu qiymatlardan hisoblangan (t = 2.277, p = 0.0285 / t = 1.252, p = 0.227).
- Adabiy raqamlar (takrorlash loyihasi 97% → 36%, ImageNet yangi test varag‘ida 11–14 foizpunkt pasayish va h.k.) izoh raqami va pastki manba bilan keltirilgan.
- Bu repozitoriydagi materiallar o‘quv maqsadida.

## Fayllar

| Fayllar | Mazmun |
|---|---|
| `index.html` | Asosiy matn (build natijasi, yagona HTML, tashqi so‘rov — bitta shrift) |
| `src/parts/` | Asosiy matn bo‘laklari (sarlavha, 1–3 pardalar, ①–⑦ bosqichlar, bellashuv, xulosa, ma’lumot, umumiy modul, panellar) |
| `src/gen_data.py` | Bilimlar indeksi · JSON-LD · adabiyotlar ro‘yxati (CSL) · sahifa meta yaratish |
| `src/build.py` | Yig‘ish — `python3 src/build.py` bir marta ishlatilsa, `index.html` qayta yaratiladi |
| `src/sprites/pack96.js` | Personaj paketidan olingan 51 ta ifoda (96px, 204.5 KB) |
| `COVER_pv.md` | Maqola muqovasi uchun ko‘rsatma (koreyscha ko‘rsatma + ingliz tilidagi prompt + qo‘llash tartibi) |
| `IMG_pv.md` | Tasvir ishlab chiqarish spetsifikatsiyasi (muqova, xotima, eskiz) |
| `assets/img/` | Muqova, xotima, eskiz va ulashish oldindan ko‘rinish rasmlari |
| `cover_manifest.json` | Muqova va sahna rasmlari, ontologiya, tarjima tillari holati |
| `docs/REVIEW_pv.md` | Tekshiruv yozuvlari va pedagogik o‘z-o‘zini baholash |

## Rasm

| Fayllar | Kattalik | Asl panjara → kattalashtirish |
|---|---|---|
| `assets/img/cover_pv.webp` | 1920×1080 | 480×270 → ×4 (NEAREST, yo‘qotishsiz WebP) |
| `assets/img/sc_pv_outro.webp` | 1200×800 | 300×200 → ×4 |
| `assets/img/cover_pv_thumb.webp` | 810×540 | Muqova markazi 405×270 → ×2 |
| `assets/img/cover_pv_og.webp` | 960×504 | Muqova 480×252 → ×2 (ulashish oldindan ko‘rinishi) |

16-bit RPG piksel san’ati, Genspark yordamida yaratilgan. Promptlar `COVER_pv.md` va `IMG_pv.md` da.

## Litsenziya

Hujjat va kod uchun muallifga murojaat qiling. **Personajlarning (doktor, yordamchi Haru, meva pashshasi tadqiqotchisi, hisobchi bot, stajyor Sia, stajyor Moa, oshkor etilmagan X1–X3) ismi, sozlamasi va rasmlari muallif Ahn Sangsun huquqiga ega va ruxsatsiz foydalanib bo‘lmaydi.**

Asos sana 2026-11-24

---

<a id="ru"></a>

# Верно или неверно? — p-value, которое всегда путает, разобранное за один раз

Специальный выпуск лабораторного обзора. Это один HTML-файл без внешних библиотек: открывается двойным щелчком и работает на GitHub Pages по адресу репозитория.

Автор: Ан Сансун ([о себе](https://adminmrobo.github.io/who_am_i/who_am_i.html)) · генеральный директор M-Robo

**Открыть сразу:** https://adminmrobo.github.io/what_is_p_value_lab/index.ru.html

## Язык

Этот цикл доступен на корейском оригинале и на шести переводах.

- Выбор: в верхнем меню выберите поле 🌐 или баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автопереход: при первом открытии корейской страницы, если язык браузера поддерживается, открывается перевод на этот язык. Если вы зашли по адресу перевода, он откроется как есть.
- Добавьте в конец адреса `?lang=en` (или другой код), чтобы открыть сразу на нужном языке.
- Файлы переводов называются `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/what_is_p_value_lab/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/what_is_p_value_lab/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/what_is_p_value_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/what_is_p_value_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/what_is_p_value_lab/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/what_is_p_value_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/what_is_p_value_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Сюжет

В эксперименте стажёра Моа с удобрением для горшков получилось **p = 0,03**.

- **Акт 1 · команда стажёров** — стажёрка Сия, стажёрка Моа и ассистент Хару читают результат и все трое читают его неправильно.
- **Акт 2 · команда X (Секрет)** — X1–X3 считают, что над ними насмехаются, и выходят поправить, но ошибаются ещё убедительнее.
- **Акт 3 · успокоение** — когда две команды спорят, АбаБот (расчёты), Исследователь-дрозофила (воспроизведение) и Доктор (итог) их останавливают, и семь шагов экспериментов проверяют всё по очереди.

| Кто | Заблуждение | Шаг исправления |
|---|---|---|
| Стажёрка Сия | p — вероятность, что нулевая гипотеза верна | ① Мир нулевой гипотезы |
| Ассистент Хару | α 5% — вероятность ошибиться в выводе | ② Тревога при 5% · ③ 1000 исследований |
| Стажёрка Моа | Не значимо — значит, эффекта нет | ④ Пропущенный эффект |
| Секрет X1 | Чем меньше p, тем больше эффект | ⑤ Величина эффекта и размер выборки |
| Секрет X2 | 1 − p — вероятность повторения | ⑥ Кнопка повтора |
| Секрет X3 | 0.049 — зачёт, двадцать признаков — один обязательно «сработает» | ⑤ Порог · ⑥ Двадцать дротиков |
| Общее | Проверка ИИ на обучении и тесте и проверка статистики на генеральной совокупности и выборке | ⑦ Особая беседа |

## Модели, которыми можно управлять

| Шаг | Модель | Что видно |
|---|---|---|
| ① | Симулятор мира нулевой гипотезы | 1000 экспериментов в мире с нулевым эффектом → \|t\| ≥ 2.28 비율이 p(0.029)로 수렴 |
| ② | Модель распределения p-значений | При эффекте 0 p равномерно разбросано, и 5% срабатывают ложно (α) |
| ③ | Решётка из 1000 исследований | При базовой доле 10% и мощности 80% 36% «значимых» — ложные |
| ④ | Модель мощности | Даже при настоящем эффекте с 10 горшками на группу пропускается около 81% |
| ⑤ | Модель с разделением эффекта и выборки | При 10 000 горшков даже разница в 1,25 мм даёт p = 0.0004 / Сравнение 0.049 и 0.051 |
| ⑥ | Кнопка повтора · двадцать дротиков | p = 0,03 — вероятность повтора около 58% / хотя бы один значимый из 20 замеров 64% |
| ⑦ | Модель повторного использования теста | Лучший из 20 моделей с истинными способностями 70% показал 76%, а на новой контрольной — 70% |
| Поединок | Из 100 «значимых» результатов сколько настоящих? | При базовой доле 10% — 64% (дрозофила), при 50% — 94% (АбаБот) → **C условно** |

В конце — **рабочая тетрадь по интерпретации** (10 утверждений верно/неверно), 16 вопросов для проверки, указатель знаний (точки 71, связи 73) и пакет онтологии и библиографии (ZIP).

## Правила чтения цифр

- Цифры симуляций на экране — **пояснительная модель с фиксированным seed**, а не реальные измерения. На каждом холсте есть отметка.
- Средняя разница, стандартное отклонение и число горшков в экспериментах A и B с горшками — примерные значения, а t, p и интервалы рассчитаны по ним (t = 2.277, p = 0.0285 / t = 1.252, p = 0.227).
- Литературные цифры (проект воспроизводимости 97% → 36%, падение на новой контрольной ImageNet на 11–14 п.п. и др.) сопровождаются номерами сносок и источниками внизу страницы.
- Материалы этого репозитория предназначены для обучения.

## Файлы

| Файлы | Содержание |
|---|---|
| `index.html` | Текст (результат сборки, один HTML, внешний запрос только для шрифта) |
| `src/parts/` | Фрагменты текста (шапка · акты 1–3 · шаги ①–⑦ · поединок · итог · данные · общие модули · панели) |
| `src/gen_data.py` | Генерация указателя знаний · JSON-LD · списка литературы (CSL) · метаданных страницы |
| `src/build.py` | Сборка — одна команда `python3 src/build.py` пересоздаёт `index.html` |
| `src/sprites/pack96.js` | 51 выражение персонажей, вырезанное из пакета (96px, 204,5 КБ) |
| `COVER_pv.md` | Инструкция для обложки статьи (русская инструкция + английский промпт + порядок внесения изменений) |
| `IMG_pv.md` | Спецификация для изображений (обложка, финал, миниатюра) |
| `assets/img/` | Картинки обложки, финала, миниатюры и превью для шаринга |
| `cover_manifest.json` | Обложка, сценовые картинки, онтология, статус языков перевода |
| `docs/REVIEW_pv.md` | Журнал проверок и самооценка методики преподавания |

## Рисунок

| Файлы | Размер | Исходная сетка → увеличение |
|---|---|---|
| `assets/img/cover_pv.webp` | 1920×1080 | 480×270 → ×4 (NEAREST, WebP без потерь) |
| `assets/img/sc_pv_outro.webp` | 1200×800 | 300×200 → ×4 |
| `assets/img/cover_pv_thumb.webp` | 810×540 | Центр обложки 405×270 → ×2 |
| `assets/img/cover_pv_og.webp` | 960×504 | Обложка 480×252 → ×2 (превью для шаринга) |

Пиксель-арт в стиле 16-битной RPG, создан в Genspark. Промпты — в `COVER_pv.md` и `IMG_pv.md`.

## Лицензия

По документам и коду обращайтесь к автору. **Имена, описания и изображения персонажей (Доктор, ассистент Хару, Исследователь-дрозофила, АбаБот, стажёрка Сия, стажёрка Моа, Секрет X1–X3) принадлежат правообладателю Ан Сансуну и не могут использоваться без разрешения.**

Дата среза 2026-11-24

---

<a id="vi"></a>

# Đúng hay sai? — Giải thích p-value một lần cho rõ, dù bạn đã nhầm nó nhiều lần

Đây là **bản đặc biệt** của dashboard giải thích Phòng thí nghiệm. Là một tệp HTML đơn không cần thư viện ngoài, nên mở bằng cách nhấp đúp và trên GitHub Pages có thể mở bằng đường dẫn kho lưu trữ.

Bài viết · Ahn Sangsun ([Giới thiệu](https://adminmrobo.github.io/who_am_i/who_am_i.html)) · Giám đốc điều hành M-Robo

**Xem ngay:** https://adminmrobo.github.io/what_is_p_value_lab/index.vi.html

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và 6 bản dịch.

- Cách chọn: chọn ở hộp 🌐 Ngôn ngữ trên menu cùng đầu trang hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn được trình duyệt ghi nhớ.
- Tự động chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt được hỗ trợ thì chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay bằng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mã-ngôn-ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/what_is_p_value_lab/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/what_is_p_value_lab/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/what_is_p_value_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/what_is_p_value_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/what_is_p_value_lab/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/what_is_p_value_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/what_is_p_value_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Tóm tắt nội dung

Trong thí nghiệm phân bón chậu của thực tập sinh Moa, đã có **p = 0,03**.

- **Hồi 1 · Nhóm thực tập** — Thực tập sinh Sia, thực tập sinh Moa và trợ lý Haru đọc kết quả và cả ba đều đọc sai.
- **Hồi 2 · Nhóm X bí mật** — X1~X3 kéo đến đính chính vì "coi chúng tôi là NPC à?", nhưng lại sai một cách thuyết phục hơn.
- **Hồi 3 · Hạ nhiệt** — Khi hai bên cãi nhau, AbaBot (tính toán), Nhà nghiên cứu Ruồi giấm (tái lập) và Tiến sĩ (tổng kết) can ngăn, rồi bảy bước thí nghiệm kiểm chứng từng điểm.

| Ai | Hiểu lầm | Bước đính chính |
|---|---|---|
| Thực tập sinh Sia | p là xác suất giả thuyết vô hiệu đúng | ① Thế giới của giả thuyết vô hiệu |
| Trợ lý Haru | α 5% là xác suất kết luận sai | ② Báo động 5% · ③ 1.000 nghiên cứu |
| Thực tập sinh Moa | Không có ý nghĩa thì không có hiệu ứng | ④ Hiệu ứng bị bỏsót |
| X1 chưa công bố | p càng nhỏ thì hiệu ứng càng lớn | ⑤ Kích thước hiệu ứng và cỡ mẫu |
| X2 chưa công bố | 1 − p là xác suất tái lập | ⑥ Nút tái lập |
| X3 chưa công bố | 0.049 là đậu, đo hai mươi cái thì sẽ vướng một cái | ⑤ Ngưỡng · ⑥ Hai mươi lần ném phi tiêu |
| Tất cả | Kiểm chứng huấn luyện–kiểm tra của AI và kiểm định tổng thể–mẫu của thống kê | ⑦ Đối thoại đặc biệt |

## Mô hình để tự thao tác

| Bước | Mô hình | Thứ hiển thị |
|---|---|---|
| ① | Bộ mô phỏng thế giới giả thuyết vô hiệu | Thí nghiệm 1.000 lần trong thế giới hiệu ứng 0 → \|t\| ≥ 2.28 비율이 p(0.029)로 수렴 |
| ② | Mô hình phân bố p-value | Khi hiệu ứng là 0, p phân tán đều và 5% báo động sai (α) |
| ③ | Lưới 1.000 nghiên cứu | Tỉ lệ nền 10%, power 80% thì 36% kết quả "có ý nghĩa" là giả |
| ④ | Mô hình power | Dù hiệu ứng thật tồn tại, với 10 chậu mỗi nhóm thì bỏ sót khoảng 81% |
| ⑤ | Mô hình tách hiệu ứng và cỡ mẫu | Với 10.000 chậu, chênh lệch 1.25 mm cũng cho p = 0.0004 / so sánh 0.049 và 0.051 |
| ⑥ | Nút tái lập · hai mươi lần ném phi tiêu | Xác suất tái lập của p = 0,03 khoảng 58% / có ít nhất một kết quả có ý nghĩa trong 20 phép đo là 64% |
| ⑦ | Mô hình tái dùng đề thi | Hạng nhất trong 20 mô hình có năng lực 70% hiện 76%, rồi trên đề mới còn 70% |
| Đối đầu | Trong 100 kết quả "có ý nghĩa", bao nhiêu là thật? | Tỉ lệ nền 10% thì 64% (Ruồi giấm), 50% thì 94% (AbaBot) → **C có điều kiện** |

Cuối cùng có **Sổ tay diễn giải** (10 câu Đúng/Sai), 16 câu quiz kiểm tra, chỉ mục tri thức (71 điểm, 73 quan hệ) và gói bản thể học–thư mục (ZIP).

## Quy tắc đọc số liệu

- Mọi số liệu mô phỏng trên màn hình đều là **mô hình minh họa với hạt giống cố định**, không phải số đo thực. Mỗi khung hình có dấu xác nhận.
- Chênh lệch trung bình, độ lệch chuẩn và số chậu của thí nghiệm chậu cây A·B là giá trị ví dụ, còn t·p·khoảng được tính từ các giá trị đó (t = 2.277, p = 0.0285 / t = 1.252, p = 0.227).
- Số liệu văn liệu (tái lập 97% → 36%, ImageNet giảm 11~14%p trên đề mới, v.v.) có số chú thích và nguồn ở chân trang.
- Tài liệu trong kho này chỉ dành cho mục đích giáo dục.

## Tệp

| Tệp | Nội dung |
|---|---|
| `index.html` | Nội dung (kết quả build, một HTML đơn, chỉ một yêu cầu ngoài là phông chữ) |
| `src/parts/` | Các đoạn nội dung (đầu trang, Hồi 1–3, bước ①~⑦, đối đầu, tổng kết, dữ liệu, mô-đun dùng chung, bảng điều khiển) |
| `src/gen_data.py` | Tạo chỉ mục tri thức·JSON-LD·tài liệu tham khảo (CSL)·siêu dữ liệu trang |
| `src/build.py` | Lắp ráp — chỉ cần `python3 src/build.py` một lần là `index.html` được tạo lại |
| `src/sprites/pack96.js` | 51 biểu cảm lấy từ bộ nhân vật (96px, 204,5 KB) |
| `COVER_pv.md` | Chỉ dẫn ảnh bìa bài viết (chỉ dẫn tiếng Hàn + prompt tiếng Anh + quy trình phản hồi) |
| `IMG_pv.md` | Bản đặc tả sản xuất hình ảnh (bìa, phần kết, thumbnail) |
| `assets/img/` | Hình bìa, kết, thumbnail, ảnh xem trước chia sẻ |
| `cover_manifest.json` | Hình bìa và hình cảnh, bản thể học, tình trạng ngôn ngữ dịch |
| `docs/REVIEW_pv.md` | Ghi chép kiểm tra và tự chấm phương pháp giảng dạy |

## Hình

| Tệp | Kích thước | Lưới gốc → phóng to |
|---|---|---|
| `assets/img/cover_pv.webp` | 1920×1080 | 480×270 → ×4 (NEAREST, WebP không mất dữ liệu) |
| `assets/img/sc_pv_outro.webp` | 1200×800 | 300×200 → ×4 |
| `assets/img/cover_pv_thumb.webp` | 810×540 | Giữa ảnh bìa 405×270 → ×2 |
| `assets/img/cover_pv_og.webp` | 960×504 | Ảnh bìa 480×252 → ×2 (xem trước chia sẻ) |

Pixel art RPG 16-bit, sản xuất bằng Genspark. Prompt nằm trong `COVER_pv.md`, `IMG_pv.md`.

## Giấy phép

Vui lòng liên hệ tác giả về tài liệu và mã nguồn. **Tên, thiết lập và hình vẽ của nhân vật (Tiến sĩ, trợ lý Haru, Nhà nghiên cứu Ruồi giấm, AbaBot, thực tập sinh Sia, thực tập sinh Moa, X1~X3 bí mật) thuộc về tác giả Ahn Sangsun và không được sử dụng khi chưa được phép.**

Thời điểm tham chiếu 2026-11-24
