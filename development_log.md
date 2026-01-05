# Gemini Deep Research Agent 개발 로그

본 문서는 Gemini Deep Research Agent의 로컬 환경 구축 및 고도화 과정을 기록한 문서입니다.

## 📅 프로젝트 타임라인

### Phase 1: 기반 구축 (완료)
- **최소 실행 예제 작성**: `google-genai` SDK를 활용한 기본 폴링 방식의 `research.py` 생성.
- **의존성 관리**: `requirements.txt`를 통해 필요한 패키지 정의.
- **편의 기능**: Windows 사용자를 위한 `run_research.bat` 배치 파일 생성.
- **환경 변수 보안**: `.env` 파일 지원 추가 (`python-dotenv` 활용).

### Phase 2: 사용자 경험 개선 (완료)
- **실시간 스트리밍**: `stream=True` 옵션을 적용하여 에이전트의 사고 과정(Thought)을 실시간으로 출력하도록 개선.
- **한국어 가이드**: 모든 출력 메시지 및 안내 문서를 한국어로 전환.

### Phase 3: 안정성 및 기능 고도화 (진행 중)
- **객체 지향 리팩토링**: `ResearchAgent` 클래스를 도입하여 상태 관리 및 가독성 향상.
- **자동 재연결 (Auto-Reconnection)**: 네트워크 불안정 시 `last_event_id`를 활용하여 끊긴 지점부터 연구를 재개하는 안정화 로직 구현.
- **인터랙티브 대화 (Follow-up)**: 연구 완료 후 `previous_interaction_id`를 사용하여 결과에 대해 추가 질문을 던질 수 있는 기능 추가.

---

## 🛠️ 주요 변경 사항 상세

### 1. `research.py` 리팩토링 (예정)
- **기존**: 단일 함수 형태의 절차 지향적 코드.
- **변경**: `ResearchAgent` 클래스로 캡슐화. `_process_stream`, `start_research`, `ask_follow_up` 등의 메서드로 분리.

### 2. 안정성 강화 (예정)
- `interactions.get()` 호출 시 `stream=True`와 `last_event_id`를 조합하여 안정적인 데이터 수신 보장.

### 3. 사용자 인터페이스 (예정)
- 연구 완료 후 `while True` 루프를 통해 사용자의 추가 입력을 대기하고, 연속적인 대화를 이어나가는 CLI 인터페이스 구축.

---

## 📝 향후 계획
- [ ] 여러 개의 연구 결과를 하나의 프로젝트 폴더로 관리하는 관리 기능.
- [ ] 이미지 및 도표를 포함한 리포트 시각화 강화.
- [ ] 다국어 번역 기능을 통한 해외 자료 통합 연구 강화.

---

## ⚠️ 문제 해결 (Troubleshooting)

### 1. Error 429: Quota Exceeded (할당량 부족)
- **증상**: `[WARN] 오류 발생: Error code: 429 - You do not have enough quota...`
- **해결 과정**: 
    - 1차 실행 시 프리뷰 할당량 초과로 실패 확인. 
    - 약 2분간 대기 후 다시 시도하여 서버 자원 확보.
    - 사용자 확인을 통해 API 키 및 결제 설정 상태 점검 후 재실행 성공.

## 🧠 딥리서치 에이전트의 작동 프로세스

에이전트가 연구를 수행할 때 내부적으로 거치는 단계는 다음과 같습니다:

1. **계획 수립 (Planning)**: 입력된 쿼리를 분석하고, 조사를 위해 필요한 세부 질문과 검색 키워드를 생성합니다.
2. **정보 검색 (Searching)**: 구글 검색을 통해 실시간 웹 데이터를 수집합니다.
3. **콘텐츠 독해 (Reading)**: 검색 결과로 나온 웹페이지들에 접속하여 내용을 읽고 필요한 정보를 추출합니다.
4. **반복 및 심화 (Iteration)**: 읽은 내용 중 부족한 부분이 있다면 다시 검색 키워드를 수정하여 심층 조사를 반복합니다. (최대 60분간 지속 가능)
5. **종합 및 작성 (Synthesis)**: 수집된 모든 정보를 논리적인 구조로 정리하여 최종 리포트를 작성합니다.

---

## 📈 리서치 성공 사례 (Case Study: 2024~2025 AI 규제)
- **대상**: 2024~2025 AI 규제 동향
- **상태**: **성공 (완료)**
- **연구 성과**: 
    - EU AI Act의 단계적 시행 일정(2025년 2월 금지 시스템 등) 확인.
    - 한국 'AI 기본법' 논의 현황 및 '고위험 AI' 정의 로직 분석.
    - 미국 행정명령 변화 가능성 및 주요 주(California)의 법안 가이드라인 요약.
    - ISO 42001, NIST RMF 등 기업이 즉시 도입 가능한 거버넌스 프레임워크 제언.

## 📁 생성된 결과물
- **연구 리포트 (PDF)**: [research_report.pdf](file:///c:/Users/이동원/Desktop/research%20agent/research_report.pdf)
- **연구 리포트 (MD)**: [last_research.md](file:///c:/Users/이동원/Desktop/research%20agent/last_research.md)
- **개발 백서 (PDF)**: [Deep_Research_Agent_Whitepaper.pdf](file:///c:/Users/이동원/Desktop/research%20agent/Deep_Research_Agent_Whitepaper.pdf)
