<!-- 작성: 2026-12-13 19:52 -->

# 오늘 할 일 (todo)

> 3단계 이상 걸리는 작업은 여기에 계획을 먼저 적고, OK를 받은 뒤 실행합니다.

## 작업 환경 구축 (2026-12-13)

- [x] `CLAUDE.md` 생성 (템플릿 기반, 경로를 `~/ClaudeProject`로 맞춤)
- [x] `tasks/todo.md`, `tasks/progress.md` 생성
- [x] `.env` 생성 (값은 비어 있음)
- [x] `.gitignore` 생성 (키·비밀 파일 차단)
- [x] `SECURITY.md` 비상 매뉴얼 생성
- [x] `README.md` 생성 (폴더 구조 안내)

## 직접 해야 하는 일 (jjin)

- [ ] `.env`에 실제 키 값 채우기 (필요해질 때)
- [ ] 오라클 서버를 쓸 경우: SSH 키를 `~/.ssh/oracle-server.key`에 두고 `~/.ssh/config`에 `oracle-server` 별칭 등록
- [x] Git으로 버전 관리를 할지 결정 (`git init`)

## 화명동 날씨 자동 저장 (2026-12-13)

- [x] API 키 없이 날씨·미세먼지를 받을 수 있는지 확인 (Open-Meteo, 가능)
- [x] 1단계: `weather.py` 작성 (날씨 + 미세먼지 → `weather.txt`에 날짜별로 덧붙임)
- [x] 2단계: 직접 실행해 `weather.txt` 내용 확인, 인터넷이 끊긴 경우도 시험
- [ ] 3단계: Windows 작업 스케줄러에 매일 09:00 실행 등록 후 시험 실행 — **보류: jjin이 요청하면 진행**
- [x] 4단계: `README.md`, `tasks/progress.md`에 기록

## GitHub에 올리기 (2026-12-13)

- [x] 사전 확인: GitHub 로그인(`ahndojin`), 레포 이름 사용 가능, 올릴 파일에 실제 키 없음
- [x] 1단계: `.gitignore` 보강 (`.playwright-mcp/`, `__pycache__/`, 추가 키 파일 형식)
- [x] 2단계: `README.md` 폴더 구조 정리 (빠진 파일 추가, Git 관련 안내 갱신)
- [x] 3단계: `git init` 후 올라갈 파일 목록에 `.env`가 없는지 확인
- [x] 4단계: "Initial setup" 커밋 (작성자 이메일은 GitHub 비공개용 주소 사용)
- [x] 5단계: private 레포 `ClaudeProject` 생성 후 push, 비공개 여부와 파일 목록 확인
