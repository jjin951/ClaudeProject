<!-- 작성: 2026-12-13 19:52 -->

# 작업 기록 (progress)

> 한 일을 아래에 계속 덧붙입니다. 기존 내용은 지우거나 고치지 않습니다.

## 2026-12-13

- 작업 환경 구축
  1. `CLAUDE.md` 생성 — `CLAUDE_템플릿.md`를 기반으로 경로를 `~/ClaudeProject`로 변경 (템플릿 원본은 그대로 보존)
  2. `tasks/todo.md`, `tasks/progress.md` 생성
  3. `.env` 생성 — 변수 이름만 있고 값은 비어 있음
  4. `.gitignore` 생성 — `.env`, 키 파일 등이 Git에 올라가지 않도록 차단
  5. `SECURITY.md` 생성 — 키 노출 시 비상 매뉴얼
- 하지 않은 것: SSH 키·서버 별칭 설정(`~/.ssh` 폴더 없음), `git init`
- `README.md` 생성 — 폴더 구조, 파일별 설명, 작업 흐름 정리
- `자기소개서_초안.md` 생성 — `resume_sample.pdf` 기반 IT 마케팅 자기소개서 초안
- `sample_sales.csv` 분석 (원본 수정 없음) — 확인 필요: ORD-2026-0059 매출 금액 불일치, ORD-2026-0054 주문번호 누락
- `weather.py` 생성 — 화명동 날씨·미세먼지를 `weather.txt`에 덧붙여 저장 (Open-Meteo, API 키 없음). 정상 실행과 연결 실패 상황 확인. 스케줄러 등록은 요청 시 진행
- `portfolio.html` 생성 — 포트폴리오 페이지 초안. PC·모바일 화면 확인은 중단된 상태
- GitHub CLI(gh) 2.106.1 설치 — winget 사용. GitHub 로그인은 아직 안 함
- GitHub에 올림 — private 레포 `ahndojin/ClaudeProject`
  1. `.gitignore` 보강 — `.playwright-mcp/`, `__pycache__/`, 추가 키 파일 형식, 운영체제 파일
  2. `README.md` 폴더 구조를 종류별로 정리, 빠져 있던 파일 4개 추가
  3. `git init` 후 "Initial setup" 커밋 — 작성자 이메일은 GitHub 비공개용 주소 (이 폴더에만 설정)
