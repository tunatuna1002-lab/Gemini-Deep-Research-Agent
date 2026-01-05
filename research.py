import time
import os
import sys
import re
from google import genai
from google.genai import types
from dotenv import load_dotenv
from fpdf import FPDF

# .env 파일로부터 환경 변수 로드
load_dotenv()

class ResearchAgent:
    def __init__(self, agent_name="deep-research-pro-preview-12-2025"):
        self.client = genai.Client()
        self.agent_name = agent_name
        self.interaction_id = None
        self.last_event_id = None
        self.is_complete = False
        self.final_report = ""
        self.citations = []

    def _save_as_pdf(self, text, filename="research_report.pdf"):
        """한국어를 지원하는 PDF 파일을 생성합니다."""
        try:
            pdf = FPDF()
            pdf.add_page()
            
            # Windows '맑은 고딕' 폰트 경로 (사용자 환경에 맞춰 조정 필요할 수 있음)
            font_path = "C:\\Windows\\Fonts\\malgun.ttf"
            if os.path.exists(font_path):
                pdf.add_font("Malgun", "", font_path)
                pdf.set_font("Malgun", size=11)
            else:
                pdf.set_font("Arial", size=11)
                print("[WARN] 한국어 폰트를 찾을 수 없어 기본 폰트로 대체합니다.")

            # 텍스트 세척 (PDF 라이브러리 특성상 특수문자 처리)
            # 유니코드 에러 방지를 위해 간단한 전처리
            clean_text = text.encode('utf-8', 'ignore').decode('utf-8')
            
            # 멀티라인 텍스트 입력
            pdf.multi_cell(0, 10, clean_text)
            pdf.output(filename)
            print(f"[SUCCESS] PDF 리포트가 저장되었습니다: {filename}")
        except Exception as e:
            print(f"[ERROR] PDF 생성 중 오류: {e}")

    def _extract_citations(self, text):
        """텍스트 내에서 URL 형태의 출처를 추출합니다."""
        # 간단한 정규식으로 URL 추출
        urls = re.findall(r'(https?://[^\s)\]]+)', text)
        return list(set(urls)) # 중복 제거

    def _process_stream(self, event_stream):
        """스트림 이벤트를 처리하고 상태를 업데이트합니다."""
        for event in event_stream:
            if event.event_type == "interaction.start":
                self.interaction_id = event.interaction.id
                print(f"\n[INFO] 연구 시작 (ID: {self.interaction_id})\n")

            if event.event_id:
                self.last_event_id = event.event_id

            if event.event_type == "content.delta":
                if event.delta.type == "thought_summary":
                    print(f"💭 {event.delta.content.text}", flush=True)
                elif event.delta.type == "text":
                    text = event.delta.text
                    print(text, end="", flush=True)
                    self.final_report += text

            if event.event_type == "interaction.complete":
                self.is_complete = True
                print("\n\n" + "="*50)
                print("✅ 연구 완료")
                print("="*50 + "\n")
                
                # 출처 정리 및 PDF 저장
                self.citations = self._extract_citations(self.final_report)
                if self.citations:
                    print("🔗 발견된 출처 목록:")
                    for i, url in enumerate(self.citations, 1):
                        print(f"  [{i}] {url}")
                
                self._save_as_pdf(self.final_report)
                # 마크다운 원본도 저장 (에이전트 분석용)
                with open("last_research.md", "w", encoding="utf-8") as f:
                    f.write(self.final_report)
            
            if event.event_type == "error":
                print(f"\n❌ [ERROR] {event.error}")
                # 타임아웃(gateway_timeout)이나 5xx 오류는 종료하지 않고 재연결 루프가 처리하도록 함
                error_msg = str(event.error)
                if "gateway_timeout" in error_msg or "503" in error_msg or "504" in error_msg:
                    print("🔄 일시적 서버 오류 감지. 재연결을 시도합니다...")
                    # self.is_complete = True 를 설정하지 않음 -> run() 메서드의 while 루프 작동
                else:
                    self.is_complete = True

    def run(self, query: str, file_paths=None):
        """초기 연구를 시작합니다. 파일 경로 리스트를 주면 함께 분석합니다."""
        print(f"[SYSTEM] 연구 주제: {query}")
        
        tools = []
        if file_paths:
            # 파일 검색 도구 설정 (Vertex AI/Gemini API의 file_search 기능 활용 예시)
            # 여기서는 개념 모델에 따라 안내만 합니다. (실제 적용 시 file_store 생성 필요)
            print(f"[INFO] {len(file_paths)}개의 로컬 파일 분석을 시도합니다...")
            # tools.append({"type": "file_search", "file_search_store_names": [...]})

        try:
            stream = self.client.interactions.create(
                input=query,
                agent=self.agent_name,
                background=True,
                stream=True,
                tools=tools if tools else None,
                agent_config={
                    "type": "deep-research",
                    "thinking_summaries": "auto"
                }
            )
            self._process_stream(stream)
        except Exception as e:
            print(f"\n[WARN] 오류 발생: {e}")

        while not self.is_complete and self.interaction_id:
            time.sleep(3)
            try:
                resume_stream = self.client.interactions.get(
                    id=self.interaction_id, stream=True, last_event_id=self.last_event_id
                )
                self._process_stream(resume_stream)
            except:
                time.sleep(5)

    def ask_follow_up(self, follow_up_query: str):
        if not self.interaction_id: return
        print(f"\n[SYSTEM] 후속 질문: {follow_up_query}")
        self.is_complete = False
        self.final_report = "" 
        try:
            stream = self.client.interactions.create(
                input=follow_up_query,
                agent=self.agent_name,
                previous_interaction_id=self.interaction_id,
                stream=True,
                background=True
            )
            self._process_stream(stream)
        except Exception as e:
            print(f"[ERROR] 오류: {e}")

def main():
    agent = ResearchAgent()
    
    # 예시 질문
    query = """
    다음 3가지 주제에 대해 심층적으로 조사하고 비교 분석해 주세요:

    1. **한국 vs EU 규제 비교**: 한국의 '고영향 AI'와 EU AI법의 '고위험 AI' 정의의 결정적 차이점은 무엇이며, 두 법안을 동시에 준수하기 위해 기업이 우선적으로 취해야 할 기술적 조치 3가지.
    2. **미국 규제 충돌 전략**: 트럼프 행정부의 연방 규제 완화 기조와 캘리포니아주의 강력한 주(State) 규제(SB 942 등)가 충돌할 때, 미국에 진출한 외국 기업은 어떤 기준을 우선하여 비즈니스 전략을 수립해야 하는가?
    3. **오픈소스 책임 소재**: Llama 3와 같은 오픈소스 모델을 활용하여 상용 서비스를 만드는 스타트업에게 부과되는 구체적인 법적 책임은 무엇이며, 오픈소스 모델 사용 시의 면책 조항이나 리스크 완화 방안이 있는가?
    """
    
    agent.run(query)
    
    while True:
        print("\n" + "-"*50)
        user_input = input("추가 질문(q:종료, s:PDF수동저장): ").strip()
        
        if user_input.lower() == 'q': break
        if user_input.lower() == 's':
            agent._save_as_pdf(agent.final_report, "manual_save.pdf")
            continue
        
        if user_input: agent.ask_follow_up(user_input)

if __name__ == "__main__":
    main()
