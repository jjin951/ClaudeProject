<!-- 작성: 2026-12-13 19:53 -->

# ClaudeProject

Claude Code와 함께 일하는 작업 폴더입니다.
위치: `C:\Users\sky\ClaudeProject` (= `~/ClaudeProject`)

---

## 📁 폴더 구조

```
ClaudeProject/
│
├── 📘 안내·규칙
│   ├── README.md            ← 지금 보고 있는 안내서
│   ├── CLAUDE.md            ← Claude Code가 따르는 지침서 (자동으로 읽힘)
│   ├── CLAUDE_템플릿.md      ← CLAUDE.md의 원본 템플릿 (보관용)
│   └── SECURITY.md          ← 키 노출 시 비상 매뉴얼
│
├── 🌤️ 날씨 자동 저장
│   ├── weather.py           ← 화명동 날씨·미세먼지를 가져오는 스크립트
│   └── weather.txt          ← 날씨 기록 (실행할 때마다 덧붙음)
│
├── 💼 이력서·포트폴리오
│   ├── resume_sample.pdf    ← 이력서 샘플
│   ├── 자기소개서_초안.md     ← 이력서 샘플로 쓴 자기소개서 초안
│   └── portfolio.html       ← 포트폴리오 페이지 초안
│
├── 📊 데이터
│   └── sample_sales.csv     ← 매출 샘플 데이터
│
├── ✅ tasks/                 ← 작업 기록 폴더
│   ├── todo.md              ← 오늘 할 일 (체크리스트)
│   └── progress.md          ← 한 일 기록 (계속 덧붙임)
│
└── ⚙️ 설정
    ├── .gitignore           ← Git에 올리면 안 되는 파일 목록
    └── .env                 ← API 키·비밀번호 보관 (내 PC에만 있음, GitHub에는 없음)
```

> 보기 쉽게 종류별로 묶은 그림입니다. 실제 하위 폴더는 `tasks/` 하나이고, 나머지 파일은 모두 맨 위 폴더에 있습니다.

---

## 📄 파일별 설명

| 파일 | 무엇인가요 | 언제 보나요 | 누가 고치나요 |
|---|---|---|---|
| `README.md` | 이 폴더의 안내서 | 구조가 헷갈릴 때 | 구조가 바뀔 때 Claude |
| `CLAUDE.md` | Claude Code에게 주는 규칙 (보안, 소통 방식, 작업 원칙) | Claude의 행동을 바꾸고 싶을 때 | 나 |
| `CLAUDE_템플릿.md` | 지침서 원본 | 지침서를 처음 상태와 비교할 때 | 고치지 않음 |
| `SECURITY.md` | 키 폐기 → 재발급 → 교체 순서 | 🚨 키가 새어 나간 것 같을 때 | 쓰는 서비스가 바뀔 때 |
| `weather.py` | 날씨·미세먼지를 가져오는 스크립트 | `python weather.py`로 실행할 때 | Claude |
| `weather.txt` | 날씨 기록 | 날씨를 확인할 때 | 자동 저장 |
| `resume_sample.pdf` | 이력서 샘플 | 자기소개서·포트폴리오의 원본 내용을 볼 때 | 고치지 않음 |
| `자기소개서_초안.md` | IT 마케팅 자기소개서 초안 | 지원서를 다듬을 때 | 나 + Claude |
| `portfolio.html` | 포트폴리오 페이지 초안 | 더블클릭해서 브라우저로 볼 때 | Claude |
| `sample_sales.csv` | 매출 샘플 데이터 | 데이터 분석을 연습할 때 | 고치지 않음 |
| `.env` | 실제 키 값이 들어가는 곳 | 키를 넣거나 바꿀 때 | 나 (직접 입력) |
| `.gitignore` | `.env`, `*.key`, `*.pem` 등을 Git에서 제외 | 거의 볼 일 없음 | Claude |
| `tasks/todo.md` | 할 일과 작업 계획 | 작업을 시작할 때 | 나 + Claude |
| `tasks/progress.md` | 날짜별 작업 기록 | 지난 작업을 돌아볼 때 | Claude (작업 종료 시) |

> `.env`와 `.gitignore`는 이름이 점(`.`)으로 시작해서 탐색기에서 낯설게 보일 수 있지만 정상 파일입니다.

---

## 🔄 작업 흐름

1. **시작** — `tasks/todo.md`에서 할 일을 확인합니다.
2. **계획** — 3단계 이상 걸리는 작업은 `todo.md`에 계획을 먼저 적고, OK 후 실행합니다.
3. **실행** — 한 단계씩 바꾸고 확인합니다.
4. **종료** — 한 일을 `tasks/progress.md`에 덧붙입니다.

---

## 🔒 꼭 지킬 것

- `.env` 파일과 그 안의 키는 **누구에게도 공유하지 않습니다.** (채팅, 메일, 스크린샷 포함)
- 키는 `.env`에만 두고, 코드나 문서에 직접 적지 않습니다.
- `.env`는 `.gitignore`로 막혀 있어 GitHub에 올라가지 않습니다. 다른 PC에서 내려받으면 `.env`를 새로 만들어야 합니다.
- 키가 노출된 것 같으면 바로 [`SECURITY.md`](SECURITY.md)를 엽니다.

---

## ⏳ 아직 안 된 것

- `.env`의 값은 비어 있습니다. 필요해질 때 직접 채웁니다.
- 오라클 서버 SSH 키(`~/.ssh/oracle-server.key`)와 `oracle-server` 별칭은 아직 없습니다.
