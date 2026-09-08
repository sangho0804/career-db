# Runner: Revise After Review

지원 대상 폴더, 기준 Draft, Review, 그리고 사용자가 반영하기로 선택한 항목을 입력으로 받는다.

1. 현재 작업 루트의 `AGENTS.md`를 읽는다.
2. 기준 Draft와 Review를 확인한다.
3. 사용자가 선택한 피드백과 별도 수정 지시를 확인한다.
4. `prompts/03_application_draft.md`의 Iterative Draft 모드를 실행한다.

사용자가 선택하지 않은 Review 제안을 자동 적용하지 않는다. 다음 Draft 버전만 생성하며 판단과 버전 규칙은 원본 Draft Prompt를 따른다.
