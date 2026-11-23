#!/usr/bin/env python3
"""지식 색인(kg-raw)·JSON-LD·참고문헌(CSL)·페이지 메타 블록을 만든다 → parts/p6_data.html"""
import json, os
ROOT = os.path.dirname(os.path.abspath(__file__))
PAGE = "what_is_p_value"

N = []
def node(id, type, ko, en, anchor, definition=None, **kw):
    d = {"id": id, "type": type, "label": {"ko": ko, "en": en}, "page": PAGE, "anchor": anchor,
         "domain": kw.pop("domain", ["stats"]), "status": kw.pop("status", "known"),
         "confidence": kw.pop("confidence", "high")}
    if definition: d["definition"] = {"ko": definition}
    d.update(kw)
    N.append(d)

# 질문
node("lab:question/what-p-means", "Question", "p-value는 맞다는 건가 틀리다는 건가", "what does a p-value say", "#first")
node("lab:question/how-often-real", "Question", "‘유의’한 결과 가운데 진짜는 얼마나 되나", "how many significant results are real", "#lv3")
node("lab:question/will-it-replicate", "Question", "같은 실험을 다시 하면 또 유의할까", "will a significant result replicate", "#lv6")
node("lab:question/ml-and-stats", "Question", "AI 모델 평가에 통계의 구간과 보정을 어떻게 함께 쓸까", "combining ML evaluation with statistical inference", "#lv7", domain=["stats", "ai"], status="open")
# 핵심 개념
node("lab:concept/null-hypothesis", "Concept", "귀무가설", "null hypothesis", "#lv1",
     "‘효과가 없다’는 기본 가정. 검정은 이 가정을 먼저 사실로 놓고 시작한다.", level=2, family="testing", anchorType="B")
node("lab:metric/p-value", "Metric", "p값 (유의확률)", "p-value", "#lv1",
     "귀무가설이 참이라고 할 때, 같은 실험을 되풀이하면 관측된 결과만큼 또는 더 극단적인 결과가 나올 확률.", level=2, family="testing",
     altLabel={"ko": ["유의확률", "p-value"], "en": ["significance probability"]})
node("lab:metric/t-statistic", "Metric", "t 검정통계량", "t statistic", "#lv1",
     "평균 차이를 표준오차로 나눈 값. 차이가 우연한 흔들림의 몇 배인지를 나타낸다.", level=2, family="testing")
node("lab:concept/standard-error", "Concept", "표준오차", "standard error", "#lv1",
     "효과가 없어도 표본 평균 차이가 표본마다 흔들리는 폭.", level=2, family="estimation")
node("lab:method/two-sample-t-test", "Method", "두 집단 t 검정", "two-sample t test", "#lv1",
     "두 집단 평균 차이를 표준오차로 나눈 t로 귀무가설을 검정하는 방법.", level=2, family="testing")
node("lab:concept/significance-level", "Concept", "유의수준 α", "significance level", "#lv2",
     "귀무가설이 참일 때 잘못 ‘유의’로 판정하는 비율의 상한. 실험 전에 정한다.", level=2, family="testing")
node("lab:concept/type1-error", "Concept", "제1종 오류", "type I error", "#lv2",
     "효과가 없는데 있다고 판정하는 잘못. 그 확률을 α로 묶는다.", level=2, family="testing")
node("lab:concept/p-uniform-under-null", "Concept", "귀무가설 아래 p값의 고른 분포", "uniform p-values under the null", "#lv2",
     "효과가 없는 세계에서 연속형 검정의 p값은 0과 1 사이에 고르게 흩어진다.", level=3, family="testing")
node("lab:concept/base-rate", "Concept", "기저율", "base rate", "#lv3",
     "시험하는 가설들 가운데 실제로 효과가 있는 것의 비율.", level=2, family="bayes", altLabel={"ko": ["사전 비율"], "en": ["prior probability"]})
node("lab:metric/false-discovery-rate", "Metric", "거짓 발견 비율", "false discovery rate", "#lv3",
     "‘유의’로 나온 결과 가운데 실제로는 효과가 없던 것의 비율. 기저율·검정력·α로 정해진다.", level=3, family="testing")
node("lab:concept/type2-error", "Concept", "제2종 오류", "type II error", "#lv4",
     "효과가 있는데 없다고 판정하는 잘못. 확률은 β.", level=2, family="testing")
node("lab:metric/power", "Metric", "검정력", "statistical power", "#lv4",
     "효과가 실제로 있을 때 그것을 유의하다고 잡아낼 확률. 1 − β.", level=2, family="testing")
node("lab:concept/confidence-interval", "Concept", "신뢰구간", "confidence interval", "#lv4",
     "같은 방법을 반복하면 정해진 비율로 참값을 포함하도록 만든 범위. 차이의 크기와 불확실성을 함께 보여 준다.", level=2, family="estimation")
node("lab:metric/effect-size", "Metric", "효과 크기", "effect size", "#lv5",
     "평균 차이를 표준편차로 나눈 값(Cohen's d). p와 달리 표본 크기에 따라 커지지 않는다.", level=2, family="testing")
node("lab:concept/sample-size", "Concept", "표본 크기", "sample size", "#lv5",
     "집단별 관측 수. 같은 효과라도 표본이 크면 t가 √n에 비례해 커진다.", level=2, family="sampling")
node("lab:concept/threshold-dichotomy", "Concept", "0.05 문턱 이분법", "dichotomization at 0.05", "#lv5",
     "p가 0.05 아래면 성공, 위면 실패로 나누는 습관. 0.049와 0.051은 거의 같은 증거다.", level=2, family="testing")
node("lab:concept/replication", "Concept", "재현", "replication", "#lv6",
     "같은 방법으로 새 표본을 모아 다시 했을 때 같은 결론이 나오는지 보는 일.", level=2, family="design")
node("lab:concept/dance-of-p", "Concept", "p값의 춤", "dance of the p-values", "#lv6",
     "같은 실험을 되풀이할 때 p값이 크게 흔들리는 현상.", level=3, family="testing")
node("lab:concept/multiple-comparisons", "Concept", "다중 비교", "multiple comparisons", "#lv6",
     "여러 개를 검정하면 효과가 없어도 적어도 하나가 ‘유의’할 확률이 커지는 문제.", level=2, family="testing")
node("lab:method/bonferroni", "Method", "본페로니 보정", "Bonferroni correction", "#lv6",
     "검정 개수 k로 α를 나눠 기준을 좁히는 가장 단순한 보정.", level=3, family="testing")
node("lab:method/preregistration", "Method", "사전 등록", "preregistration", "#lv6",
     "실험 전에 주 평가 지표와 분석 방법을 적어 두어, 나중에 좋은 결과만 고르는 일을 막는 방법.", level=3, family="design")
node("lab:method/null-world-simulation", "Method", "귀무가설 세계 모의실험", "simulation under the null", "#lv1",
     "효과가 0인 세계에서 실험을 수없이 되풀이해 검정통계량의 분포를 직접 만드는 방법.", level=2, family="resampling")
node("lab:method/train-val-test", "Method", "훈련·검증·테스트 분할", "train/validation/test split", "#lv7",
     "모델을 배우는 데이터, 고르는 데이터, 마지막에 한 번 채점하는 데이터를 나누는 방법.", level=2, family="resampling", domain=["ai", "stats"])
node("lab:concept/test-set-reuse", "Concept", "테스트 세트 재사용", "test set reuse", "#lv7",
     "같은 테스트 세트로 여러 모델을 고르면 고른 모델의 점수가 실제 실력보다 부풀려지는 문제.", level=3, family="resampling", domain=["ai", "stats"])
node("lab:concept/overfitting", "Concept", "과적합", "overfitting", "#lv7",
     "데이터의 우연한 무늬까지 배워 새 데이터에서 성능이 떨어지는 현상.", level=2, family="resampling", domain=["ai"])
node("lab:concept/distribution-shift", "Concept", "분포 이동", "distribution shift", "#lv7",
     "모델을 평가한 데이터와 실제로 쓰는 데이터의 출처·성질이 달라지는 일.", level=3, family="resampling", domain=["ai"])
node("lab:concept/sampling-bias", "Concept", "표본 편향", "sampling bias", "#lv7",
     "표본이 모집단을 대표하지 못해 생기는 치우침. 표본을 키워도 줄지 않는다.", level=2, family="survey")
node("lab:concept/population-sample", "Concept", "모집단과 표본", "population and sample", "#lv7",
     "알고 싶은 전체(모집단)와 실제로 관측한 일부(표본). 통계적 추론은 표본에서 모집단으로 건너간다.", level=1, family="sampling")
# 오해 (주장, 반박됨)
for i, (who, ko, en, anc) in enumerate([
    ("시아", "오해: p는 귀무가설이 참일 확률", "misreading: p is the probability the null is true", "#lv1"),
    ("하루", "오해: α 5%는 결론이 틀릴 확률", "misreading: alpha is the chance the conclusion is wrong", "#lv3"),
    ("모아", "오해: 유의하지 않으면 효과가 없다", "misreading: non-significant means no effect", "#lv4"),
    ("X1", "오해: p가 작을수록 효과가 크다", "misreading: smaller p means larger effect", "#lv5"),
    ("X2", "오해: 1 − p는 재현 확률", "misreading: 1 minus p is the replication probability", "#lv6"),
    ("X3", "오해: 0.05 문턱과 여러 번 재기", "misreading: bright-line 0.05 and testing many", "#lv6")], 1):
    node(f"lab:claim/misreading-{i}", "Claim", ko, en, anc, f"{who}가 한 해석. 페이지에서 모의실험으로 반박했다.",
         status="refuted", family="testing")
# 주장(수치)
node("lab:claim/moa-fertilizer", "Claim", "화분 실험 A: t = 2.28, p = 0.029", "worked example t = 2.28, p = 0.029", "#lv1",
     "평균 차 1.8cm, 표준편차 2.5cm, 집단별 20개에서 계산한 값.", source=[{"cite": "저자 계산", "loc": "①단계 손계산"}])
node("lab:claim/fdr-36", "Claim", "기저율 10%·검정력 80%면 ‘유의’의 36%가 가짜", "36% false discoveries at 10% base rate and 80% power", "#lv3",
     "45 ÷ (45 + 80) = 0.36.", source=[{"cite": "저자 계산", "loc": "③단계 손계산"}])
node("lab:claim/replicate-58", "Claim", "p = 0.03 결과의 재현 확률은 가장 좋게 봐도 약 58%", "replication probability about 58% for p = 0.03", "#lv6",
     "Φ(2.17 − 1.96) ≈ 0.58.", source=[{"cite": "저자 계산", "loc": "⑥단계 손계산"}])
node("lab:claim/twenty-64", "Claim", "효과 없는 측정 20개 중 적어도 하나가 유의할 확률 0.64", "0.64 chance of at least one false positive in 20 tests", "#lv6",
     "1 − 0.95²⁰ = 0.64.", source=[{"cite": "저자 계산", "loc": "⑥단계 손계산"}])
node("lab:claim/osc-36", "Claim", "원 연구 97%가 유의했으나 재현에서는 36%만 유의", "97% original vs 36% replications significant", "#lv6",
     evidence=["R1"], source=[{"cite": "osc2015", "loc": "Abstract"}])
node("lab:claim/imagenet-drop", "Claim", "새 시험지에서 이미지 분류 정확도가 11~14%p 하락", "accuracy drops of 11-14% on a new ImageNet test set", "#lv7",
     domain=["ai"], evidence=["R7"], source=[{"cite": "recht2019", "loc": "Abstract"}])
node("lab:claim/test-reuse-6pt", "Claim", "실력 70%인 모델 20개 중 1등은 평균 약 76%로 보인다", "best of 20 equal models looks about 76%", "#lv7",
     domain=["ai", "stats"], source=[{"cite": "저자 계산", "loc": "⑦단계 모의실험"}])
# 비유
node("lab:analogy/courtroom", "Analogy", "재판정 ↔ 귀무가설", "courtroom ↔ null hypothesis", "#lv1")
node("lab:analogy/fire-alarm", "Analogy", "화재경보기 ↔ 유의수준", "fire alarm ↔ significance level", "#lv2")
node("lab:analogy/flashlight", "Analogy", "손전등 ↔ 검정력", "flashlight ↔ power", "#lv4")
node("lab:analogy/scale", "Analogy", "정밀 저울 ↔ 표본 크기", "precision scale ↔ sample size", "#lv5")
node("lab:analogy/darts", "Analogy", "다트 스무 개 ↔ 다중 비교", "darts ↔ multiple comparisons", "#lv6")
node("lab:analogy/sealed-exam", "Analogy", "봉인된 시험지 ↔ 테스트 세트", "sealed exam ↔ test set", "#lv7", domain=["ai", "stats"])
# 모형
for sid, ko, en, anc in [("null-world", "귀무가설 세계 시뮬레이터", "null world simulator", "#lv1"),
                         ("p-histogram", "p값 분포 모형", "p-value histogram", "#lv2"),
                         ("grid-1000", "연구 1,000개 격자", "1,000 studies grid", "#lv3"),
                         ("power-ci", "검정력 모형", "power and intervals", "#lv4"),
                         ("effect-vs-n", "효과·표본 분리 모형", "effect vs sample size", "#lv5"),
                         ("replicate", "재현 버튼", "replication button", "#lv6"),
                         ("darts", "다트 스무 개", "twenty darts", "#lv6"),
                         ("test-reuse", "시험지 재사용 모형", "test reuse model", "#lv7")]:
    node(f"lab:simulation/{sid}", "Simulation", ko, en, anc)
# 한계
node("lab:limitation/p-not-h0-prob", "Limitation", "p는 가설이 맞을 확률을 말하지 못한다", "p is not the probability of the hypothesis", "#sum")
node("lab:limitation/p-not-size", "Limitation", "p는 효과의 크기를 말하지 못한다", "p does not measure effect size", "#sum")
node("lab:limitation/representativeness", "Limitation", "표본이 대표하지 못하면 어떤 검증도 현실을 보장하지 못한다", "no validation without representativeness", "#lv7", domain=["ai", "stats"])
# 문헌
WORKS = [("osc2015", "재현 사업: 심리학 연구 100편 (2015)", "Estimating the reproducibility of psychological science"),
         ("asa2016", "미국통계학회 p-value 성명 (2016)", "The ASA statement on p-values"),
         ("greenland2016", "p값·신뢰구간 오해 25가지 (2016)", "Statistical tests, P values, confidence intervals, and power"),
         ("ioannidis2005", "대부분의 연구 결과가 틀린 이유 (2005)", "Why most published research findings are false"),
         ("gelman2006", "유의와 유의 아님의 차이 (2006)", "The difference between significant and not significant"),
         ("cumming2008", "재현과 p 구간 (2008)", "Replication and p intervals"),
         ("recht2019", "ImageNet 분류기의 일반화 (2019)", "Do ImageNet classifiers generalize to ImageNet?"),
         ("breiman2001", "통계 모델링의 두 문화 (2001)", "Statistical modeling: the two cultures"),
         ("dwork2015", "다시 쓸 수 있는 홀드아웃 (2015)", "The reusable holdout")]
for wid, ko, en in WORKS:
    node(f"lab:work/{wid}", "Work", ko, en, "#export")

E = []
def edge(s, p, o, anchor, conf="high"):
    E.append({"s": s, "p": "lab:" + p, "o": o, "anchor": anchor, "confidence": conf})

# 개념이 이어지는 경로 (prerequisiteOf 한 줄)
chain = ["lab:concept/null-hypothesis", "lab:metric/p-value", "lab:concept/significance-level",
         "lab:metric/false-discovery-rate", "lab:metric/power", "lab:metric/effect-size",
         "lab:concept/replication", "lab:concept/multiple-comparisons", "lab:concept/test-set-reuse"]
anchors = ["#lv1", "#lv2", "#lv3", "#lv4", "#lv5", "#lv6", "#lv6", "#lv7"]
for a, b, an in zip(chain, chain[1:], anchors):
    edge(a, "prerequisiteOf", b, an)
edge("lab:question/what-p-means", "raises", "lab:metric/p-value", "#first")
edge("lab:metric/p-value", "derivedFrom", "lab:metric/t-statistic", "#lv1")
edge("lab:metric/t-statistic", "derivedFrom", "lab:concept/standard-error", "#lv1")
edge("lab:method/two-sample-t-test", "assumes", "lab:concept/null-hypothesis", "#lv1")
edge("lab:method/two-sample-t-test", "partOf", "lab:metric/t-statistic", "#lv1", "mid")
edge("lab:metric/p-value", "demonstratedBy", "lab:simulation/null-world", "#lv1")
edge("lab:method/null-world-simulation", "demonstratedBy", "lab:simulation/null-world", "#lv1")
edge("lab:claim/moa-fertilizer", "supports", "lab:metric/p-value", "#lv1")
edge("lab:concept/significance-level", "relatedTo", "lab:concept/type1-error", "#lv2")
edge("lab:concept/p-uniform-under-null", "explainedIn", "lab:simulation/p-histogram", "#lv2")
edge("lab:concept/p-uniform-under-null", "supports", "lab:concept/significance-level", "#lv2")
edge("lab:metric/false-discovery-rate", "derivedFrom", "lab:concept/base-rate", "#lv3")
edge("lab:metric/false-discovery-rate", "demonstratedBy", "lab:simulation/grid-1000", "#lv3")
edge("lab:claim/fdr-36", "supports", "lab:metric/false-discovery-rate", "#lv3")
edge("lab:metric/false-discovery-rate", "contrastsWith", "lab:concept/significance-level", "#lv3")
edge("lab:question/how-often-real", "addressedBy", "lab:metric/false-discovery-rate", "#lv3")
edge("lab:metric/power", "relatedTo", "lab:concept/type2-error", "#lv4")
edge("lab:metric/power", "demonstratedBy", "lab:simulation/power-ci", "#lv4")
edge("lab:concept/confidence-interval", "explainedIn", "lab:simulation/power-ci", "#lv4")
edge("lab:metric/effect-size", "contrastsWith", "lab:metric/p-value", "#lv5")
edge("lab:concept/sample-size", "relatedTo", "lab:metric/power", "#lv5")
edge("lab:metric/effect-size", "demonstratedBy", "lab:simulation/effect-vs-n", "#lv5")
edge("lab:concept/threshold-dichotomy", "explainedIn", "lab:simulation/effect-vs-n", "#lv5")
edge("lab:concept/replication", "demonstratedBy", "lab:simulation/replicate", "#lv6")
edge("lab:concept/dance-of-p", "explainedIn", "lab:simulation/replicate", "#lv6")
edge("lab:concept/multiple-comparisons", "demonstratedBy", "lab:simulation/darts", "#lv6")
edge("lab:concept/multiple-comparisons", "addressedBy", "lab:method/bonferroni", "#lv6")
edge("lab:concept/multiple-comparisons", "addressedBy", "lab:method/preregistration", "#lv6")
edge("lab:claim/replicate-58", "supports", "lab:concept/dance-of-p", "#lv6")
edge("lab:claim/twenty-64", "supports", "lab:concept/multiple-comparisons", "#lv6")
edge("lab:claim/osc-36", "supports", "lab:concept/replication", "#lv6")
edge("lab:question/will-it-replicate", "addressedBy", "lab:concept/replication", "#lv6")
edge("lab:concept/test-set-reuse", "contrastsWith", "lab:concept/multiple-comparisons", "#lv7")
edge("lab:concept/test-set-reuse", "demonstratedBy", "lab:simulation/test-reuse", "#lv7")
edge("lab:concept/test-set-reuse", "addressedBy", "lab:method/train-val-test", "#lv7")
edge("lab:concept/overfitting", "relatedTo", "lab:concept/test-set-reuse", "#lv7")
edge("lab:concept/distribution-shift", "contrastsWith", "lab:concept/sampling-bias", "#lv7")
edge("lab:concept/population-sample", "hasLimitation", "lab:limitation/representativeness", "#lv7")
edge("lab:method/train-val-test", "hasLimitation", "lab:limitation/representativeness", "#lv7")
edge("lab:claim/imagenet-drop", "supports", "lab:concept/distribution-shift", "#lv7")
edge("lab:claim/test-reuse-6pt", "supports", "lab:concept/test-set-reuse", "#lv7")
edge("lab:limitation/representativeness", "raises", "lab:question/ml-and-stats", "#lv7")
edge("lab:metric/p-value", "hasLimitation", "lab:limitation/p-not-h0-prob", "#sum")
edge("lab:metric/p-value", "hasLimitation", "lab:limitation/p-not-size", "#sum")
for i, tgt in enumerate(["lab:metric/p-value", "lab:concept/significance-level", "lab:metric/power",
                         "lab:metric/effect-size", "lab:concept/replication", "lab:concept/multiple-comparisons"], 1):
    edge(f"lab:claim/misreading-{i}", "contrastsWith", tgt, N[[n["id"] for n in N].index(f"lab:claim/misreading-{i}")]["anchor"])
edge("lab:analogy/courtroom", "analogyOf", "lab:concept/null-hypothesis", "#lv1")
edge("lab:analogy/fire-alarm", "analogyOf", "lab:concept/significance-level", "#lv2")
edge("lab:analogy/flashlight", "analogyOf", "lab:metric/power", "#lv4")
edge("lab:analogy/scale", "analogyOf", "lab:concept/sample-size", "#lv5")
edge("lab:analogy/darts", "analogyOf", "lab:concept/multiple-comparisons", "#lv6")
edge("lab:analogy/sealed-exam", "analogyOf", "lab:method/train-val-test", "#lv7")
edge("lab:claim/osc-36", "assertedIn", "lab:work/osc2015", "#export")
edge("lab:limitation/p-not-h0-prob", "assertedIn", "lab:work/asa2016", "#export")
edge("lab:claim/misreading-1", "assertedIn", "lab:work/greenland2016", "#export")
edge("lab:metric/false-discovery-rate", "assertedIn", "lab:work/ioannidis2005", "#export")
edge("lab:concept/threshold-dichotomy", "assertedIn", "lab:work/gelman2006", "#export")
edge("lab:concept/dance-of-p", "assertedIn", "lab:work/cumming2008", "#export")
edge("lab:claim/imagenet-drop", "assertedIn", "lab:work/recht2019", "#export")
edge("lab:concept/population-sample", "assertedIn", "lab:work/breiman2001", "#export", "mid")
edge("lab:concept/test-set-reuse", "assertedIn", "lab:work/dwork2015", "#export")

KG = {"version": "1.1", "page": PAGE, "domain": ["stats", "ai"], "nodes": N, "edges": E}

def A(fam, giv=None):
    return {"family": fam, "given": giv} if giv else {"literal": fam}
REFS = [
 {"id": "osc2015", "type": "article-journal", "title": "Estimating the reproducibility of psychological science",
  "author": [{"literal": "Open Science Collaboration"}], "issued": {"date-parts": [[2015, 8, 28]]},
  "container-title": "Science", "volume": "349", "issue": "6251", "page": "aac4716", "DOI": "10.1126/science.aac4716",
  "URL": "https://doi.org/10.1126/science.aac4716",
  "lab": {"work": "lab:work/osc2015", "role": "주 자료", "supports": ["lab:claim/osc-36"],
          "locs": [{"claim": "lab:claim/osc-36", "loc": "Abstract — 97% vs 36%"}],
          "verified": {"title": True, "authors": True, "year": True, "venue": True, "doi": True, "pages": True}, "checkedBy": "웹 검색 2026-11-24"}},
 {"id": "asa2016", "type": "article-journal", "title": "The ASA's statement on p-values: context, process, and purpose",
  "author": [A("Wasserstein", "Ronald L."), A("Lazar", "Nicole A.")], "issued": {"date-parts": [[2016]]},
  "container-title": "The American Statistician", "volume": "70", "issue": "2", "page": "129-133",
  "DOI": "10.1080/00031305.2016.1154108", "URL": "https://doi.org/10.1080/00031305.2016.1154108",
  "lab": {"work": "lab:work/asa2016", "role": "주 자료", "supports": ["lab:limitation/p-not-h0-prob", "lab:limitation/p-not-size"],
          "verified": {"title": True, "authors": True, "year": True, "venue": True, "doi": True, "pages": True}, "checkedBy": "웹 검색 2026-11-24"}},
 {"id": "greenland2016", "type": "article-journal",
  "title": "Statistical tests, P values, confidence intervals, and power: a guide to misinterpretations",
  "author": [A("Greenland", "Sander"), A("Senn", "Stephen J."), A("Rothman", "Kenneth J."), A("Carlin", "John B."),
             A("Poole", "Charles"), A("Goodman", "Steven N."), A("Altman", "Douglas G.")],
  "issued": {"date-parts": [[2016]]}, "container-title": "European Journal of Epidemiology", "volume": "31", "page": "337-350",
  "DOI": "10.1007/s10654-016-0149-3", "URL": "https://doi.org/10.1007/s10654-016-0149-3",
  "lab": {"work": "lab:work/greenland2016", "role": "주 자료", "supports": ["lab:claim/misreading-1", "lab:claim/misreading-2", "lab:claim/misreading-3", "lab:claim/misreading-4"],
          "verified": {"title": True, "authors": True, "year": True, "venue": True, "doi": True, "pages": True}, "checkedBy": "저자 확인 2026-11-24", "note": "오해 목록 번호는 원문에서 확인 필요"}},
 {"id": "ioannidis2005", "type": "article-journal", "title": "Why most published research findings are false",
  "author": [A("Ioannidis", "John P. A.")], "issued": {"date-parts": [[2005]]}, "container-title": "PLoS Medicine",
  "volume": "2", "issue": "8", "page": "e124", "DOI": "10.1371/journal.pmed.0020124", "URL": "https://doi.org/10.1371/journal.pmed.0020124",
  "lab": {"work": "lab:work/ioannidis2005", "role": "계산 틀", "supports": ["lab:metric/false-discovery-rate", "lab:claim/fdr-36"],
          "verified": {"title": True, "authors": True, "year": True, "venue": True, "doi": True, "pages": True}, "checkedBy": "저자 확인 2026-11-24"}},
 {"id": "gelman2006", "type": "article-journal",
  "title": "The difference between “significant” and “not significant” is not itself statistically significant",
  "author": [A("Gelman", "Andrew"), A("Stern", "Hal")], "issued": {"date-parts": [[2006]]}, "container-title": "The American Statistician",
  "volume": "60", "issue": "4", "page": "328-331", "DOI": "10.1198/000313006X152649", "URL": "https://doi.org/10.1198/000313006X152649",
  "lab": {"work": "lab:work/gelman2006", "role": "배경", "supports": ["lab:concept/threshold-dichotomy"],
          "verified": {"title": True, "authors": True, "year": True, "venue": True, "doi": True, "pages": True}, "checkedBy": "저자 확인 2026-11-24"}},
 {"id": "cumming2008", "type": "article-journal", "title": "Replication and p intervals: p values predict the future only vaguely, but confidence intervals do much better",
  "author": [A("Cumming", "Geoff")], "issued": {"date-parts": [[2008]]}, "container-title": "Perspectives on Psychological Science",
  "volume": "3", "issue": "4", "page": "286-300", "DOI": "10.1111/j.1745-6924.2008.00079.x", "URL": "https://doi.org/10.1111/j.1745-6924.2008.00079.x",
  "lab": {"work": "lab:work/cumming2008", "role": "배경", "supports": ["lab:concept/dance-of-p", "lab:claim/replicate-58"],
          "verified": {"title": True, "authors": True, "year": True, "venue": True, "doi": True, "pages": True}, "checkedBy": "저자 확인 2026-11-24"}},
 {"id": "recht2019", "type": "paper-conference", "title": "Do ImageNet classifiers generalize to ImageNet?",
  "author": [A("Recht", "Benjamin"), A("Roelofs", "Rebecca"), A("Schmidt", "Ludwig"), A("Shankar", "Vaishaal")],
  "issued": {"date-parts": [[2019]]}, "container-title": "Proceedings of the 36th International Conference on Machine Learning (PMLR 97)",
  "page": "5389-5400", "URL": "https://proceedings.mlr.press/v97/recht19a.html",
  "lab": {"work": "lab:work/recht2019", "role": "수치", "supports": ["lab:claim/imagenet-drop", "lab:concept/distribution-shift"],
          "locs": [{"claim": "lab:claim/imagenet-drop", "loc": "Abstract — 11%–14% on ImageNet"}],
          "verified": {"title": True, "authors": True, "year": True, "venue": True, "doi": False, "pages": True}, "checkedBy": "웹 검색 2026-11-24", "note": "학회 논문집, DOI 없음"}},
 {"id": "breiman2001", "type": "article-journal", "title": "Statistical modeling: the two cultures",
  "author": [A("Breiman", "Leo")], "issued": {"date-parts": [[2001]]}, "container-title": "Statistical Science",
  "volume": "16", "issue": "3", "page": "199-231", "DOI": "10.1214/ss/1009213726", "URL": "https://doi.org/10.1214/ss/1009213726",
  "lab": {"work": "lab:work/breiman2001", "role": "배경", "supports": ["lab:concept/population-sample", "lab:method/train-val-test"],
          "verified": {"title": True, "authors": True, "year": True, "venue": True, "doi": True, "pages": True}, "checkedBy": "저자 확인 2026-11-24"}},
 {"id": "dwork2015", "type": "article-journal", "title": "The reusable holdout: preserving validity in adaptive data analysis",
  "author": [A("Dwork", "Cynthia"), {"literal": "et al."}], "issued": {"date-parts": [[2015]]}, "container-title": "Science",
  "volume": "349", "issue": "6248", "page": "636-638", "DOI": "10.1126/science.aaa9375", "URL": "https://doi.org/10.1126/science.aaa9375",
  "lab": {"work": "lab:work/dwork2015", "role": "배경", "supports": ["lab:concept/test-set-reuse"],
          "verified": {"title": True, "authors": False, "year": True, "venue": True, "doi": True, "pages": True}, "checkedBy": "저자 확인 2026-11-24", "note": "공동 저자 전체 미기재"}},
]
for r in REFS:
    r["accessed"] = {"date-parts": [[2026, 11, 24]]}

META = {
 "title": "맞다는 건가, 틀리다는 건가? — 매번 헷갈리는 p-value, 한 번에 이해하기",
 "series": "연구실 해설 대시보드 · 특별편", "number": "p-value",
 "creator": [{"name": "안상선", "role": "author"}], "contributor": [{"name": "AI 보조 제작", "role": "assistant"}],
 "date": "2026-11-24", "version": "1.0", "language": ["ko"], "license": "",
 "url": "https://adminmrobo.github.io/what_is_p_value_lab/",
 "about": ["lab:metric/p-value", "lab:concept/null-hypothesis", "lab:metric/false-discovery-rate", "lab:metric/power",
           "lab:concept/multiple-comparisons", "lab:concept/test-set-reuse"],
 "educationalLevel": "입문~중급", "learningResourceType": "interactive explainer",
 "basedOn": [r["id"] for r in REFS],
 "suggestedCitation": "안상선 (2026). 맞다는 건가, 틀리다는 건가? — 매번 헷갈리는 p-value, 한 번에 이해하기. 연구실 해설 대시보드 · 특별편, v1.0."
}

LD_IDS = ["lab:metric/p-value", "lab:concept/null-hypothesis", "lab:concept/significance-level", "lab:metric/power",
          "lab:metric/false-discovery-rate", "lab:metric/effect-size", "lab:concept/multiple-comparisons", "lab:concept/test-set-reuse"]
graph = []
for n in N:
    if n["id"] in LD_IDS:
        g = {"@id": "urn:" + n["id"], "@type": ["skos:Concept", "schema:DefinedTerm"],
             "skos:prefLabel": [{"@value": n["label"]["ko"], "@language": "ko"}, {"@value": n["label"]["en"], "@language": "en"}],
             "lab:family": n.get("family", ""), "lab:domain": n["domain"]}
        if "definition" in n: g["skos:definition"] = {"@value": n["definition"]["ko"], "@language": "ko"}
        graph.append(g)
for r in REFS:
    graph.append({"@id": "urn:lab:work/" + r["id"], "@type": "schema:ScholarlyArticle", "schema:name": r["title"],
                  "dct:bibliographicCitation": r.get("container-title", "") + (" " + r["volume"] if r.get("volume") else "") + f" ({r['issued']['date-parts'][0][0]})"})
LD = {"@context": {"skos": "http://www.w3.org/2004/02/skos/core#", "schema": "https://schema.org/", "dct": "http://purl.org/dc/terms/",
                   "prov": "http://www.w3.org/ns/prov#", "lab": "urn:lab:"}, "@graph": graph}

def blk(id, obj, t="application/json"):
    s = json.dumps(obj, ensure_ascii=False, indent=1).replace("</", "<\\/")
    return f'<script type="{t}" id="{id}">\n{s}\n</script>\n'

# 점검
ids = {n["id"] for n in N}
broken = [e for e in E if e["s"] not in ids or e["o"] not in ids]
deg = {i: 0 for i in ids}
for e in E: deg[e["s"]] += 1; deg[e["o"]] += 1
iso = [i for i, d in deg.items() if d == 0]
print("nodes", len(N), "edges", len(E), "broken", len(broken), "isolated", iso)
out = blk("kg-raw", KG) + blk("kg-ld", LD, "application/ld+json") + blk("refs-csl", REFS) + blk("page-meta", META)
open(os.path.join(ROOT, "parts", "p6_data.html"), "w", encoding="utf-8").write(out)
