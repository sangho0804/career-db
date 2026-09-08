# Career DB

Career DB는 이력서, 프로젝트 문서, 논문, 활동 기록 같은 개인 자료를 검증 가능한 지식 데이터베이스로 정리하고, 그 근거를 바탕으로 채용공고 분석부터 자기소개서 검토까지 수행하는 공개 템플릿입니다.

이 저장소에는 가상 예제와 재사용 가능한 Prompt만 포함됩니다. 원본 자료, 변환 결과, 실제 지원서, 로그와 개인 지식 파일은 기본적으로 Git에서 제외됩니다.

## 전체 Workflow

```text
career_materials/의 원본 자료
        ↓ 문서 변환
_career_db/extracted/
        ↓ 00 Build Career DB: 검증·중복 확인·구조화
_career_db/knowledge/
        ↓ 01 Job Analysis
fit_analysis.md + story_selection.md
        ↓ 02 Application Strategy
application_strategy.md
        ↓ 03 Application Draft
drafts/application_draft_vN.md
        ↓ 04 Application Review
reviews/application_review_vN.md
        ↓ 사용자가 선택한 피드백만 반영
다음 Draft 버전
```

## 빠른 시작

### 1. 저장소 준비

```bash
git clone <YOUR_REPOSITORY_URL>
cd career-db
```

Windows PowerShell:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Windows Git Bash:

```bash
py -m venv .venv
source .venv/Scripts/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

`markitdown[all]`은 PDF, Office 문서, 표 형식, 텍스트 및 이미지 등 이 템플릿이 지원하는 입력 형식의 변환 의존성을 함께 설치합니다.

### 2. 개인 자료 넣기

`career_materials/` 아래에 원하는 폴더 구조로 자료를 넣습니다. 예를 들어 `career_materials/projects/example_project/report.pdf`처럼 구성할 수 있습니다. 자세한 규칙은 [career_materials/README.md](career_materials/README.md)를 확인하세요.

이 폴더의 실제 자료는 `.gitignore`로 제외되지만, 커밋 전에는 반드시 `git status`로 재확인하세요.

### 3. Markdown 변환

저장소 루트에서 실행합니다.

```powershell
python _career_db/scripts/convert_to_md.py
python _career_db/scripts/remove_empty_image_md.py
```

변환 결과는 원본의 상대 경로를 유지한 채 `_career_db/extracted/`에 저장되고, 실행 로그는 `_career_db/logs/`에 생성됩니다. 이미 최신인 출력은 건너뜁니다. 두 번째 Script는 이미지 변환 결과 가운데 빈 Markdown만 삭제하며 원본 이미지는 삭제하지 않습니다.

### 4. Career DB 생성 또는 갱신

AI 작업 도구에서 `prompts/00_build_career_db.md`를 읽고 지시에 따라 실행하도록 요청합니다.

- 최초 구축: 프로필, 경험, 논문, 활동을 먼저 검증한 뒤 Story Bank를 만듭니다.
- 증분 갱신: 기존 지식을 보존하면서 새 자료만 비교·병합합니다.
- 변환 문서는 참고 입력일 뿐입니다. 역할, 기간, 수치, 기술, 결과가 충돌하면 원본 근거를 확인하고 해결하지 못한 항목은 `[확인 필요]`로 둡니다.

`_career_db/knowledge/`의 `*.example.md` 파일은 형식 참고용 가상 데이터입니다. 복사해 실제 파일명으로 바꾼 뒤 본인의 검증된 사실만 기록하세요.

### 5. 회사별 지원 준비

예시 구조를 직접 만듭니다.

```text
_career_db/applications/<지원시기>/<회사명>/
├── sources/
│   ├── job_posting.md
│   └── application_questions.md
├── drafts/
└── reviews/
```

그다음 다음 Prompt를 순서대로 실행합니다.

1. `prompts/01_job_analysis.md`: JD 분석, Career DB 매칭, Story 선정
2. `prompts/02_application_strategy.md`: Core Message, 소재 역할, 정보 배분, Gap 처리 설계
3. `prompts/03_application_draft.md`: 확정 Strategy에 따른 초안 또는 다음 버전 작성
4. `prompts/04_application_review.md`: 사실·전략·문항 적합성·중복·보안 검토

반복 작업에는 `prompts/runners/`의 실행 Prompt를 사용할 수 있습니다. Runner는 해당 단계의 원본 Prompt를 호출하는 순서만 안내하며 판단 규칙을 대체하지 않습니다.

## 사용자 수정과 Review 반영

AI가 만든 Draft를 사용자가 직접 고친 경우, 그 Draft가 다음 수정의 기준입니다. Review 결과는 자동 명령이 아니며 다음 등급을 참고해 사용자가 반영 여부를 결정합니다.

- `[유지]`: 현재 표현을 보존
- `[선택 수정]`: 이점과 손실을 비교해 선택
- `[수정 권장]`: 명확한 개선 가능성이 있어 우선 검토
- `[반드시 수정]`: 사실 오류, 요구 불충족, 보안 위험 등 제출 전 해결

수정 우선순위는 사용자 명시 지시, 사용자가 편집한 현재 Draft, 확정 Strategy, Career DB 사실, Review 순입니다. 새 버전을 만든다는 이유로 전체 문장을 다시 쓰지 않습니다.

## 디렉터리 역할

- `career_materials/`: 사용자가 보관하는 원본 자료. Git 제외 대상
- `_career_db/extracted/`: 자동 변환 Markdown. 검증 전 임시 자료이며 Git 제외 대상
- `_career_db/knowledge/`: 확인된 사실 데이터베이스
- `_career_db/applications/`: 회사별 분석, 전략, Draft, Review 작업 공간. Git 제외 대상
- `_career_db/scripts/`: 자료 변환 및 빈 이미지 결과 정리 Script
- `_career_db/logs/`: 변환 로그. Git 제외 대상
- `_career_db/index/`: 필요 시 생성하는 검색·색인 산출물. Git 제외 대상
- `prompts/`: 각 Workflow 단계의 판단 규칙
- `prompts/runners/`: 여러 파일 경로와 실행 단계를 연결하는 얇은 실행 Prompt

## 개인정보 보호

이 템플릿의 ignore 규칙은 안전장치이지 완전한 비밀 관리 수단은 아닙니다.

- 원본 자료, 변환 결과, 실제 지원 자료, 로그, 색인, `.env`, key와 pem 파일을 커밋하지 마세요.
- 실명, 연락처, 이메일, 학교, 회사, 프로젝트, 논문 제목, 내부 URL과 API key를 예제 파일에 복사하지 마세요.
- 가상 예제를 개인 자료를 익명화한 내용으로 교체하지 마세요. 개인 서사의 조합만으로도 식별될 수 있습니다.
- 이미 추적된 파일은 `.gitignore`만 추가해도 기록에서 사라지지 않습니다.
- 원격 저장소에 올리기 전에 아래 명령으로 추적·제외 상태를 확인하세요.

```bash
git status --short
git status --short --ignored
git check-ignore -v career_materials/<PRIVATE_FILE>
```

실제 자료가 보이면 커밋하지 말고 ignore 규칙과 추적 상태를 먼저 고치세요.

## 공개 저장소에 포함되는 것

- 재사용 가능한 Prompt와 Runner
- 범용 변환 Script
- 구조를 설명하기 위한 완전한 가상 예제
- 설치 및 개인정보 보호 안내

실제 개인 Career DB를 공개 저장소로 변환하거나 자동 익명화하는 도구는 아닙니다. 공개본과 개인 작업 공간은 분리해서 운영하세요.
