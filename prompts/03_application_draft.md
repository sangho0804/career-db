# 03 Application Draft

현재 작업 루트의 `AGENTS.md`를 먼저 읽고 모든 규칙을 따른다.

## 목적

확정된 Application Strategy와 Career DB 사실에 따라 최초 Draft를 만들거나, 사용자가 선택한 수정 사항만 반영해 다음 버전을 만든다.

## 모드

### First Draft

기존 Draft가 없을 때 사용한다. `application_strategy.md`의 소재, Core Message, Main / Supporting, Information Allocation을 그대로 따른다.

### Iterative Draft

기존 Draft가 있을 때 사용한다. 사용자가 지정한 기준 Draft를 읽고, 명시적으로 선택한 피드백과 수정 지시만 반영한 새 버전을 만든다. 새 버전이라는 이유로 전체를 재작성하지 않는다.

## 입력 우선순위

충돌 시 다음 순서로 판단한다.

1. 이번 작업에서 사용자가 명시한 수정 지시
2. 사용자가 직접 편집한 현재 기준 Draft
3. 확정된 `application_strategy.md`
4. Career DB의 검증된 사실
5. Review의 제안

Career DB는 사실의 경계를 정하며, Review는 자동 적용 명령이 아니다. 사용자 지시가 사실과 충돌하면 임의 반영하지 말고 확인을 요청한다.

## 필수 확인 파일

- 지원 폴더의 지원 문항 원문과 글자 수 제한
- `application_strategy.md`
- Strategy가 참조한 Experience, Story, Profile, Publication, Activity, Writing Rules
- Iterative 모드에서는 사용자가 지정한 기준 Draft
- 사용자가 반영을 요청한 Review

## 작성 규칙

- 문항을 직접 답하고 Core Message를 초반에 드러낸다.
- Main은 중심 서사를 담당하고 Supporting은 Strategy에 정한 부족 역량만 보완한다.
- Information Allocation Map의 문항 경계를 지킨다.
- 프로젝트 전체와 개인 역할을 정확한 주어와 동사로 구분한다.
- 기술은 사용 목적과 Action을 보여줄 만큼만 구체화한다.
- 수치는 비교 기준과 조건을 보존한다.
- 회사 Source에 없는 내부 정보나 지원동기를 만들지 않는다.
- Career DB에 없는 경험, 기술, 결과, 계획을 추가하지 않는다.
- `[확인 필요]` 사실을 확정 문장으로 바꾸지 않는다.
- 분량을 채우기 위한 상투적 교훈, 기술 목록, 소재 반복을 피한다.

## Iterative 수정 규칙

- Review 등급과 관계없이 사용자가 선택하지 않은 제안을 기계적으로 모두 반영하지 않는다.
- `[유지]` 구간은 가능한 한 보존한다.
- 한 문장을 고칠 때 인접 문장의 의미와 사실 조건이 달라지지 않는지 확인한다.
- 수정 결과가 기준 Draft보다 명확히 좋아지지 않으면 기존 표현을 유지한다.
- 문장 수정만으로 해결할 수 없는 소재·Core·배분 문제는 Strategy를 바꾸지 말고 `[Strategy 재검토 필요]`로 보고한다.

## 버전 관리

1. `drafts/`의 기존 `application_draft_vN.md`를 확인한다.
2. First Draft는 사용 가능한 첫 버전 번호를 쓴다.
3. Iterative Draft는 기준 파일을 덮어쓰지 않고 다음 사용 가능한 번호로 생성한다.
4. 기존 Draft와 Review를 삭제하거나 이름을 바꾸지 않는다.

## 생성 후 검증

1. 문항 원문과 답변의 직접성
2. Strategy의 소재와 역할 일치
3. Career DB 사실 일치
4. 개인 역할과 팀 역할 경계
5. 수치 조건
6. 문항 간 Experience·장면·표현 중복
7. 실제 제출 본문의 글자 수
8. 개인·회사 기밀, 연락처, 내부 경로, secret 노출
9. 새로운 사실 추가 여부
10. Iterative 모드에서 사용자 편집과 `[유지]` 훼손 여부

## 출력

지원 폴더의 `drafts/application_draft_vN.md` 한 파일만 새로 생성한다. Strategy, Career DB, Source, 기존 Draft와 Review는 수정하지 않는다.

## 완료 보고

1. 실행 모드와 기준 Draft
2. 생성 파일
3. 문항별 실제 글자 수
4. 문항별 Main / Supporting 유지 여부
5. 반영한 사용자 지시와 선택 피드백
6. 반영하지 않은 피드백과 이유
7. Evidence 및 Security 검사 결과
8. Strategy 재검토 필요 여부
9. 사용자 확인 필요 사항

