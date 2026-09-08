# Runner: New Application

지원 대상 폴더를 사용자가 지정해야 한다.

1. 현재 작업 루트의 `AGENTS.md`를 읽는다.
2. 지원 폴더의 `sources/`에 채용공고와 지원 문항이 있는지 확인한다.
3. `prompts/01_job_analysis.md`를 실행한다.
4. Job Analysis가 완료되고 사용자 결정이 반영된 뒤 `prompts/02_application_strategy.md`를 실행한다.
5. Strategy가 확정된 뒤에만 `prompts/03_application_draft.md`의 First Draft 모드를 실행한다.

각 단계의 판단과 파일 출력 규칙은 해당 원본 Prompt를 따른다. Source 또는 사용자 결정이 없어 다음 단계가 달라질 경우 그 지점에서 멈추고 확인한다.

