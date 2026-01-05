import os
from fpdf import FPDF

class ConversationBook(FPDF):
    def header(self):
        if self.page_no() > 1:
            self.set_font("Malgun", "", 8)
            self.cell(0, 10, "Gemini Deep Research Agent 구축 및 고도화 백서", 0, 1, "C")
            self.line(10, 18, 200, 18)

    def footer(self):
        self.set_y(-15)
        self.set_font("Malgun", "", 8)
        self.cell(0, 10, f"Page {self.page_no()}", 0, 0, "C")

def create_pdf_book():
    pdf = ConversationBook()
    
    # 한국어 폰트 추가
    font_path = "C:\\Windows\\Fonts\\malgun.ttf"
    if not os.path.exists(font_path):
        font_path = "C:\\Windows\\Fonts\\malgunsl.ttf" # 맑은 고딕 Slim 등 대안
        
    pdf.add_font("Malgun", "", font_path)
    pdf.add_font("MalgunBD", "", "C:\\Windows\\Fonts\\malgunbd.ttf") # 맑은 고딕 Bold
    
    # 1. 표지
    pdf.add_page()
    pdf.set_font("MalgunBD", size=24)
    pdf.ln(60)
    pdf.cell(0, 20, "Gemini Deep Research Agent", 0, 1, "C")
    pdf.cell(0, 20, "구축 및 고도화 백서", 0, 1, "C")
    pdf.ln(20)
    pdf.set_font("Malgun", size=14)
    pdf.cell(0, 10, "로컬 환경 구축부터 상용 수준의 고도화까지", 0, 1, "C")
    pdf.ln(100)
    pdf.set_font("Malgun", size=10)
    pdf.cell(0, 10, "2026. 01. 05", 0, 1, "C")
    pdf.cell(0, 10, "작성자: Antigravity AI Assistant", 0, 1, "C")

    # 2. 목차
    pdf.add_page()
    pdf.set_font("MalgunBD", size=18)
    pdf.cell(0, 15, "목차", 0, 1, "L")
    pdf.ln(5)
    pdf.set_font("Malgun", size=12)
    contents = [
        "1. 서론: Deep Research Agent의 이해",
        "2. Phase 1: 로컬 실행 환경 구축 및 기본 통신",
        "3. Phase 2: 보안성 강화를 위한 .env 도입",
        "4. Phase 3: 실시간 사고과정(Thought) 시각화",
        "5. Phase 4: 안정적인 재연결 및 클래스 리팩토링",
        "6. Phase 5: 인터랙티브 후속 질문(Follow-up) 모드",
        "7. Phase 6: PDF 리포트 자동 생성 및 출처 정리",
        "8. 결론: 마크다운과 PDF의 효율적인 활용"
    ]
    for item in contents:
        pdf.cell(0, 10, item, 0, 1, "L")

    # 3. 본문 내용 구성
    sections = [
        ("1. 서론: Deep Research Agent의 이해", 
         "Gemini Deep Research Agent는 웹 검색과 데이터 분석을 통해 복잡한 주제에 대해 깊이 있는 리서치를 수행하는 자율형 AI 에이전트입니다. 본 프로젝트는 이 강력한 도구를 로컬 환경에서 직접 다루고, 업무에 활용할 수 있도록 고도화하는 과정을 담고 있습니다."),
        
        ("2. Phase 1: 로컬 실행 환경 구축", 
         "가장 먼저 google-genai SDK를 설치하고 Python 기반의 실행 환경을 구축했습니다. 터미널에서 간편하게 실행할 수 있도록 .bat 배치 파일을 생성하여 접근성을 높였습니다."),
        
        ("3. Phase 2: 보안성 강화 (.env)", 
         "API 키와 같은 민감한 정보를 코드에 직접 노출하지 않기 위해 python-dotenv 라이브러리를 도입했습니다. 이를 통해 .env 파일 하나로 키를 관리할 수 있는 보안 토대를 마련했습니다."),
        
        ("4. Phase 3: 실시간 사고과정 시각화", 
         "리서치는 수 분이 소요되는 장기 작업입니다. 사용자가 지루하지 않게, 그리고 에이전트가 어떤 조사를 하고 있는지 실시간으로 알 수 있도록 'Thought' 메시지를 스트리밍 방식으로 출력하도록 업그레이드했습니다."),
        
        ("5. Phase 4: 안정적인 재연결 시스템", 
         "긴 연구 시간 동안 인터넷이 끊기는 상황에 대비하여, 마지막으로 수신한 이벤트 ID를 기억하고 자동으로 끊긴 지점부터 다시 시작하는 재연결 로직을 ResearchAgent 클래스에 통합했습니다."),
        
        ("6. Phase 5: 인터랙티브 후속 질문 모드", 
         "연구가 끝난 뒤 " + "추가 질문" + "을 던질 수 있는 인터랙티브 모드를 추가했습니다. 에이전트는 이전 맥락을 기억하며 사용자의 심층적인 질문에 답변할 수 있게 되었습니다."),
        
        ("7. Phase 6: PDF 리포트 및 출처 정리", 
         "연구 결과물을 fpdf2 라이브러리를 사용하여 공식적인 PDF 형식으로 자동 저장하는 기능을 구현했습니다. 또한 본문의 URL들을 수집하여 하단에 리스트로 보여주는 출처 정리 기능도 포함했습니다."),
        
        ("8. 결론: MD와 PDF의 협업", 
         "분석 업무의 효율을 위해 AI 분석용인 마크다운(.md)과 인간 가독성용인 .pdf 파일을 동시에 생성하도록 최적화했습니다. 이제 본 프로젝트는 리서치 전 과정을 아우르는 완성도 높은 도구가 되었습니다.")
    ]

    for title, body in sections:
        pdf.add_page()
        pdf.set_font("MalgunBD", size=16)
        pdf.cell(0, 15, title, 0, 1, "L")
        pdf.ln(5)
        pdf.set_font("Malgun", size=12)
        pdf.multi_cell(0, 10, body)
        pdf.ln(10)

    # 저장
    filename = "Deep_Research_Agent_Whitepaper.pdf"
    pdf.output(filename)
    return filename

if __name__ == "__main__":
    try:
        fname = create_pdf_book()
        print(f"[SUCCESS] '{fname}' 파일이 생성되었습니다.")
    except Exception as e:
        print(f"[ERROR] PDF 생성 중 오류: {e}")
