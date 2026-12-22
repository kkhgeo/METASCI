# 그림/표 해석 가이드

## 그림(Figure) 해석

사용자가 그림을 제공하고 해석 또는 기술을 요청한 경우, 3단계로 처리한다.

**1단계: 그림 읽기 (My Data)**
```
- 그림 유형 식별 (산점도, 막대그래프, 지도, 시계열 등)
- 축 라벨과 단위 파악
- 데이터 포인트 분포와 패턴 식별
- 정량적 정보 추출 (범위, 그룹, 추세)
```

**1.5단계: 파생 분석** — writing_template §3-2와 `../data_analysis.md`. 그림이 보여 주는 패턴을
두고 어떤 설명들이 경쟁하는지 적고, 그림·표에서 계산할 수 있는 파생량으로 가른다.
이미지에서 읽은 값으로 만든 파생량은 근사값(~)이다.

**2단계: Knowledge와 비교**
```
- Knowledge에서 동일/유사 유형의 데이터 검색
- 수치 범위 비교 쌍 생성
- 유사점과 차이점 정리
```

**3단계: 학술 문장 생성**
```
Results용: 패턴 기술 + 선택한 형식에 맞는 비교·해석 (`../claude_writing_manual/04_results.md` 기준)
Discussion용: 앞서 설명한 결과를 바탕으로 종합·확장·함의 전개
통합 Results and Discussion용: 결과별 근거·해석·논의를 연결
```

## 그림 유형별 기술 패턴

**산점도 (Scatter plot):**
```
"Figure N shows the relationship between X and Y.
The values ranged from A to B for X and C to D for Y.
[N개의 그룹/추세/패턴] were identified."
```

**공간 분포도 (Spatial map):**
```
"The spatial distribution of X is presented in Figure N.
Higher values were observed in [지역], while lower values
were concentrated in [지역]."
```

**시계열 (Time series):**
```
"Temporal variations of X are shown in Figure N.
[증가/감소/변동] trends were observed during [기간],
with [최대/최소] values occurring in [시점]."
```

**박스 플롯 (Box plot):**
```
"Figure N compares the distribution of X across [그룹].
The median values ranged from A ([그룹1]) to B ([그룹2]),
with [그룹N] showing the largest variability."
```

## 표(Table) 해석

**1단계: 표 읽기 (My Data)**
```
- 열(Column) 구조와 변수 파악
- 행(Row) = 시료/지점/시기 확인
- 기초 통계: 범위, 평균, 표준편차
- 이상값 또는 특이 패턴
```

**2단계: Knowledge와 비교**
```
- Knowledge에서 동일 변수의 데이터 검색
- 비교 표 생성:

| 변수 | 본 연구 | Author1 (Year) | Author2 (Year) |
|------|---------|----------------|----------------|
| [변수1] | [범위] | [범위] | [범위] |
| [변수2] | [범위] | [범위] | [범위] |
```

**3단계: 비교 문장 생성**

```
"The [variable] values in this study ([range]) are comparable
to those reported for [context/domain]. [Author1] et al.
([Year]) documented a range of [range] in similar
settings, while [Author2] et al. ([Year]) reported [different
values] in [different context]."
```

## 복합 해석 (그림 + 표 + Knowledge)

사용자가 여러 My Data 자료를 함께 제공한 경우:

```
1. 각 자료를 개별 분석 (위 절차)
2. 자료 간 관계 파악:
   - Figure 1의 그룹이 Table 1의 어떤 시료에 해당하는가?
   - 공간 분포(Figure 2)와 데이터(Table 1)의 관계
3. 통합 해석 문장 생성
4. Knowledge와 비교하여 의미 부여
```
