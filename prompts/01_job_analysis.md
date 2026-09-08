# 01 Job Analysis

현재 작업 루트의 `AGENTS.md`를 먼저 읽고 모든 규칙을 따른다.

## 목적

지원 회사와 직무를 업무 단위로 분석하고, 검증된 Career DB에서 적합한 Experience와 Story를 선택한다. 자기소개서와 Application Strategy는 작성하지 않는다.

## 입력

- 지원 폴더: `_career_db/applications/<지원시기>/<회사명>/`
- 해당 폴더의 `sources/` 전체
- `_career_db/knowledge/00_profile/`
- `_career_db/knowledge/01_experiences/`
- `_career_db/knowledge/02_publications/`
- `_career_db/knowledge/03_activities/`
- `_career_db/knowledge/04_writing_rules/`
- `_career_db/knowledge/05_story_bank/`

기존 `jd.md`, `fit_analysis.md`, `story_selection.md`가 있으면 먼저 읽고, 현재 Source와 Career DB에 맞춰 보존·갱신할 부분을 판단한다.

## 1. Source 확인

지원 폴더와 `sources/`의 전체 파일 목록을 확인한다. 채용공고, 지원 문항, 회사 자료의 출처와 확인 시점을 구분한다. Source에 없는 회사 정보는 만들지 않는다.

## 2. JD 분석

다음을 단순 키워드 목록이 아니라 실제 업무 묶음으로 분석한다.

- 직무명과 고용 조건
- 주요 업무
- 필수 역량
- 우대 역량
- 사용 기술과 개발 환경
- 제품·산업의 제약과 품질 특성
- 신입에게 기대하는 역할
- 반복적으로 강조되거나 실제 선발에서 중요해 보이는 역량

명시 요구와 분석상 추론을 구분하고, 추론에는 근거를 적는다.

## 3. Career DB 매칭

각 업무·요구역량마다 다음을 연결한다.

- 가장 직접적인 Experience
- 관련 Story
- 관련 Skill
- Publication 또는 Activity
- 정량 결과와 조건
- 개인 기여 범위

적합도는 `High`, `Medium`, `Low`, `None` 중 하나로 부여하고 이유를 설명한다. 인접 경험을 보유 역량으로 확대하지 않는다.

## 4. Story Ranking

`story_index`와 Story 원문을 모두 확인해 상위 약 5개를 선정한다. 각 Story에 대해 다음을 적는다.

- 직무 적합 이유
- 쓰기 좋은 문항
- 사용 가능한 사실 범위
- 쓰지 말아야 할 주장
- 다른 Story와의 Experience 중복

Story ID가 없지만 더 직접적인 Experience가 있으면 Experience 자체를 후보에 포함할 수 있다.

## 5. 핵심 메시지

검증된 근거만으로 지원자를 어떤 인재로 포지셔닝할지 1~3개 문장으로 정리한다. 회사 이름만 바꾼 일반론이나 Gap을 숨기는 표현은 사용하지 않는다.

## 6. 문항별 소재 배정

지원 문항마다 1순위와 필요 시 2순위 소재를 배정한다. 같은 Story와 같은 장면을 여러 문항에 반복하지 않는다.

장문 문항은 글자 수만으로 여러 소재를 선택하지 않는다. 다음 세 구성을 비교한다.

- `Single Story`: 하나의 Experience만으로 요구역량과 Evidence가 충분함
- `Main + Supporting`: 하나의 중심 경험에 다른 역량의 짧은 근거를 보완함
- `Multi Story`: 서로 다른 경험이 하나의 Core Message를 각각 필수적으로 증명함

`Main + Supporting` 또는 `Multi Story`를 선택하면 다음 관계를 명시한다.

```text
Core Message
→ Main Story / Experience: 담당 역량
→ Supporting Story / Experience: 담당 역량
```

## 7. 중복 검사

Story 이름뿐 아니라 기반 Experience, 문제 장면, 기술 Action, 수치 결과가 문항 간 반복되는지 확인한다. 동일 Experience를 여러 문항에서 쓸 경우 이후 Strategy에서 분리해야 할 정보 영역을 제안한다.

## 8. Gap 분석

직무 요구사항 중 Career DB에 직접 근거가 약하거나 없는 항목을 정리한다.

- 직접 경험 없음
- 교육·간접 경험만 있음
- 경험은 있으나 수준 또는 범위 확인 필요

Gap을 숨기거나 유사 기술로 대체하지 않는다. 인접 경험은 별도로 설명한다.

## 출력 파일

지원 폴더에 다음을 생성 또는 갱신한다.

- `jd.md`
- `fit_analysis.md`
- `story_selection.md`

Draft, Final, Application Strategy는 생성하지 않는다.

## 완료 보고

1. 직무 핵심 요구역량
2. Career DB 매칭 결과
3. 추천 Story 순위
4. 문항별 Story 배정
5. 주요 Gap
6. 추천 포지셔닝
7. 생성·수정 파일

