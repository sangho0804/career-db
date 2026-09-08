# Career Materials

이 폴더에는 Career DB의 근거가 될 개인 원본 자료를 자유로운 하위 폴더 구조로 넣습니다.

지원 형식:

- PDF: `.pdf`
- 문서·발표·표: `.docx`, `.pptx`, `.xlsx`, `.xls`
- 텍스트·표: `.txt`, `.csv`
- 이미지: `.png`, `.jpg`, `.jpeg`

`convert_to_md.py`는 이 폴더 아래의 상대 경로를 `_career_db/extracted/`에 그대로 반영합니다. 예를 들어 `career_materials/projects/demo/report.pdf`는 `_career_db/extracted/projects/demo/report.md`로 변환됩니다.

주의:

- 실제 파일은 `.gitignore`로 제외되지만 커밋 전 `git status --short --ignored`로 확인하세요.
- 암호, API key, 주민등록번호, 계좌 정보처럼 Career DB 구축에 불필요한 민감정보는 넣지 마세요.
- 변환 결과를 곧바로 사실로 간주하지 말고 원본과 대조하세요.
- 이 README와 `.gitkeep`만 공개 저장소에 포함하도록 설계되어 있습니다.
