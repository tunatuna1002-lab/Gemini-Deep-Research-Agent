# Gemini Deep Research Agent (Pro Preview)

**Google Gemini Deep Research** 기능을 활용하여 복잡한 주제를 심층적으로 조사하고, PDF 리포트와 마크다운 분석 결과를 자동으로 생성하는 파이썬 에이전트입니다.

## 🌟 주요 기능 (Key Features)

- **심층 리서치 (Deep Research)**: 사용자의 질문을 분석하여 다단계 검색 및 독해 과정을 거쳐 심도 있는 정보를 수집합니다.
- **실시간 사고 과정 (Live Thought)**: 에이전트가 어떤 고민을 하고 검색하는지 실시간 스트리밍으로 확인할 수 있습니다.
- **자동 재연결 (Auto-Reconnection)**: 긴 연구(최대 60분) 도중 네트워크가 끊기거나 타임아웃이 발생해도 자동으로 재개합니다.
- **인터랙티브 모드 (Interactive Mode)**: 연구 완료 후, 수집된 맥락을 유지한 채로 추가 질문(Follow-up)을 계속 던질 수 있습니다.
- **듀얼 리포트 저장**:
  - **PDF (Human-friendly)**: 맑은 고딕 폰트를 적용하여 가독성 좋은 책 형태의 보고서 생성.
  - **Markdown (AI-friendly)**: AI 분석 및 2차 가공이 용이한 원본 텍스트 파일 저장.
- **출처 자동 정리**: 연구에 인용된 웹 URL들을 자동으로 추출하여 정리해 줍니다.

## 🛠️ 설치 및 설정 (Installation)

1. **클론 (Clone)**
   ```bash
   git clone https://github.com/tunatuna1002-lab/Gemini-Deep-Research-Agent.git
   cd Gemini-Deep-Research-Agent
   ```

2. **의존성 설치 (Dependencies)**
   ```bash
   pip install -r requirements.txt
   ```

3. **API 키 설정**
   - `.env` 파일을 생성하고 Google GenAI API 키를 입력합니다.
   ```text
   GEMINI_API_KEY=your_api_key_here
   ```

## 🚀 사용 방법 (Usage)

### 1. 간편 실행 (Windows)
`run_research.bat` 파일을 더블 클릭하거나 터미널에서 실행합니다.

### 2. 수동 실행
```bash
python research.py
```

### 3. 인터페이스 가이드
- **초기 실행**: 코드 내 `query` 변수에 연구 주제를 입력하거나, 실행 후 로직에 따라 진행됩니다.
- **추가 질문**: 연구 완료 후 프롬프트(`추가 질문(q:종료, s:PDF수동저장):`)가 뜨면 꼬리에 꼬리를 무는 질문이 가능합니다.
- **수동 저장**: `s`를 입력하면 현재까지의 대화 내용을 PDF로 즉시 저장합니다.

## ⚠️ 트러블슈팅 (Troubleshooting)

### Error 429: Quota Exceeded (할당량 부족)
- **증상**: `[WARN] 오류 발생: Error code: 429...`
- **원인**: Gemini 프리뷰 버전의 사용량 제한 초과.
- **해결**:
  1. 잠시(2~5분) 대기 후 재시도.
  2. Google Cloud Console에서 결제 계정을 연결하여 할당량 증설. (권장)

## 📁 결과물 예시
- `research_report.pdf`: 최종 정리된 연구 보고서.
- `last_research.md`: 연구 내용 마크다운 원본.
- `Deep_Research_Agent_Whitepaper_Final.pdf`: 이 프로젝트의 개발 과정을 담은 백서.

---
**License**: MIT
**Author**: Antigravity AI & User
