# Runner: Build Career DB

현재 작업 루트의 `AGENTS.md`와 `prompts/00_build_career_db.md`를 순서대로 읽고 모든 지시를 수행한다.

입력 범위:

- `career_materials/`
- `_career_db/extracted/`
- `_career_db/knowledge/`

기존 실제 Knowledge 파일이 있으면 증분 갱신 모드로, 없으면 최초 구축 모드로 실행한다. 판단과 출력 규칙은 `00_build_career_db.md`를 그대로 따른다.

