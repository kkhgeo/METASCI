# 분리형 Results에서의 해석 — SCI_high 사례

Results의 해석 배치를 설명할 실제 사례가 필요할 때만 읽는다. 운영 기준은
`section-checklists.md`에 있다. 이 문서는 그 기준의 관찰 근거이며 작성 템플릿이 아니다.

## 확인 범위

2026-12-12에 SCI_high의 17편 구성 정보를 확인하고, 아래 다섯 논문의 Results
추출 본문을 중심으로 읽었다. Getirana와 Bhattarai는 Discussion 본문도 대조했다.
논문의 인용 문헌을 다시 추적하거나 분석의 과학적 타당성을 독립 검증하지는 않았다.
따라서 확인한 것은 해석의 위치와 기능이지 각 해석이 옳다는 사실이나 학계의 합의가 아니다.

로컬 코퍼스 루트:
`\\raidrive-kei\Synology\KKH_Research\META_SCI\Knowledge_style_protoypes\SCI_high\style_corpus`

아래 경로는 이 루트 기준이다. `sections/R.txt`는 추출된 본문이며 그림 캡션과
도표 내부 글자가 섞여 있으므로 문단 문맥을 읽는다. 필요하면 같은 논문 폴더의
`source.pdf`로 확인한다. 경로가 없어도 기본 매핑은 수행하며 코퍼스를 재생성하지 않는다.

## 분리형 논문의 사례

| 논문과 파일 | 찾을 소절 또는 구절 | Results 안에서 하는 일 |
|---|---|---|
| Getirana et al. (2026), Science Advances; `papers/getirana-2026-brazil-groundwater-storage/sections/R.txt` | Groundwater variability across Brazilian aquifers; `This reduced variability` | 작은 저장량 변동을 깊은 지하수위의 완충 능력과 연결하고 문헌을 인용한다. 관측된 차이에 가능한 물리적 설명을 붙인다. |
| Bhattarai et al. (2023), Science Advances; `papers/bhattarai-2023-warming-groundwater-depletion-india/sections/R.txt` | Warming temperatures and falling groundwater tables increase crop water stress; `The small effect` | 지하수위 저하가 작물 수분 스트레스에 미치는 효과가 작다는 결과에서 농민의 단기적인 관개 유지 능력을 추론한다. 다음 소절에서는 추정 고갈률을 문헌과 비교해 크기의 개연성과 중요성을 평가한다. |
| Seltzer et al. (2021), Science Advances; `papers/seltzer-2021-groundwater-age-carbonate/sections/R.txt` | Systematic controls on radiocarbon activity | 관측된 동위원소·DIC·pH 관계와 기존 탄산염 용해 설명의 예측을 대조하고, 그 설명으로는 관측 경향을 설명할 수 없다고 논증한다. |
| Seltzer et al. (2025), Science Advances; `papers/seltzer-2025-fossil-groundwater-aquifer-climate/sections/R.txt` | Gravitational isotope signals of past WTD; `potential limitations` | 동위원소 지표의 교란 가능성, 교란 시 예상되는 패턴, 실제 자료와 이론의 일치를 연결한다. 해석의 타당성을 평가하는 가정과 한계를 Results에서 다룬다. |
| Wu et al. (2020), Nature Communications; `papers/wu-2020-climate-groundwater-midlatitude-aquifers/sections/R.txt` | Climate-driven GWS changes in key aquifers; `several competing effects` | Central Valley의 뚜렷하지 않은 장기 추세를 강우·융설·증발산의 경쟁 효과로 설명한다. 계절 변화의 관리상 함의도 짧게 제시한다. |

Getirana와 Bhattarai의 `sections/D.txt`에서는 개별 결과를 다시 종합하여 연구 전체의
의미, 관리·정책 대응, 전체적인 한계로 확장한다. 모든 논문이 이 분업을 똑같이 따르는
것은 아니다. Getirana는 Results에서 원인에 관한 표현을 적극적으로 사용하지만
Discussion에서는 취수율과 고갈 사이의 인과를 확립한 연구는 아니라고 한정한다.
출판된 원문의 주장 강도를 그대로 모방할 근거로 삼지 않는다.

## 혼동하지 않을 것

- McDonough (2020)의 실제 소제목은 `Results and discussion`이다.
- Jasechko (2021)는 본문 소제목 없는 Science Report이며 코퍼스가 `R`로 나눈 부분에
  결과·논의·마무리가 함께 있다. 이 분할은 코퍼스의 분석상 구분이다.
- 따라서 `R.txt`에서 발견했다는 사실만으로 분리형 Results의 사례라고 판단하지 않는다.
- 위 사례는 필요한 해석을 허용할 이유다. 해석의 의무 개수, 기작 설명의 자동 추가,
  특정 학문 분야 전체에 대한 금지·허용 규칙을 만들 근거는 아니다.
