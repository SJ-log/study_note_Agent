import os
import streamlit as st 


# 1. Streamlit Secrets 및 환경 변수 설정
openai_api_key = st.secrets.get("OPENAI_API_KEY") or st.secrets.get("openai_api_key")
serper_api_key = st.secrets.get("SERPER_API_KEY") or st.secrets.get("serper_api_key")

if openai_api_key:
    os.environ["OPENAI_API_KEY"] = openai_api_key
if serper_api_key:
    os.environ["SERPER_API_KEY"] = serper_api_key

# Streamlit 페이지 설정
st.set_page_config(
    page_title="학습 도우미",
    page_icon="🥸",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
    /* 전체 메인 배경 및 폰트 스타일 */
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;800&family=Noto+Sans+KR:wght@300;400;700&display=swap');
    
    html, body, [class*="css"] {
        font-family: 'Outfit', 'Noto Sans KR', sans-serif;
    }
    
    /* 타이틀 그라데이션 */
    .main-title {
        background: linear-gradient(135deg, #1e3c72 0%, #2a5298 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-size: 3rem;
        font-weight: 800;
        margin-bottom: 0.5rem;
        text-align: center;
    }
    
    .subtitle {
        color: #555;
        font-size: 1.2rem;
        text-align: center;
        margin-bottom: 2.5rem;
        font-weight: 300;
    }
    
    /* 카드 레이아웃 스타일 */
    .card {
        background-color: #ffffff;
        padding: 24px;
        border-radius: 16px;
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.05);
        border: 1px solid #eef2f5;
        margin-bottom: 20px;
        transition: transform 0.3s ease, box-shadow 0.3s ease;
    }
    
    .card:hover {
        transform: translateY(-5px);
        box-shadow: 0 15px 35px rgba(0, 0, 0, 0.1);
    }
    
    /* 버튼 호버 애니메이션 */
    div.stButton > button {
        background: linear-gradient(135deg, #2a5298 0%, #1e3c72 100%);
        color: white;
        border: none;
        border-radius: 12px;
        padding: 12px 28px;
        font-size: 1.1rem;
        font-weight: 600;
        box-shadow: 0 4px 15px rgba(42, 82, 152, 0.3);
        transition: all 0.3s ease;
        width: 100%;
    }
    
    div.stButton > button:hover {
        transform: scale(1.02);
        box-shadow: 0 6px 20px rgba(42, 82, 152, 0.4);
        background: linear-gradient(135deg, #1e3c72 0%, #2a5298 100%);
        color: white;
    }
    
    /* 사이드바 스타일링 */
    section[data-testid="stSidebar"] {
        background-color: #f7f9fc;
        border-right: 1px solid #eef2f5;
    }
</style>
""", unsafe_allow_html=True)

# 3. 사이드바 구성 및 설정 정보 제공
st.sidebar.image("https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcSeY7B9c9GmR3USGO4Bi-t4M0CicQgXEaUBbS84Ap7WSg&s", width=120)
st.sidebar.title("설정")

# LLM 모델 선택
selected_model = st.sidebar.selectbox(
    "LLM 모델 선택",
    options = ["gpt-4o-mini", "gpt-4o"],
    index = 0,
    help = "에이전트가 실행할 언어모델입니다. (gpt-4o-mini를 권장합니다)"
)

st.sidebar.markdown("---")

# API 키 로드 상태 정보 표시
openai_loaded = bool(os.getenv("OPENAI_API_KEY"))
serper_loaded = bool(os.getenv("SERPER_API_KEY"))

if openai_loaded and serper_loaded:
    st.sidebar.success("🔑 API 키 로드 완료\n")
else:
    if not openai_loaded:
        st.sidebar.error("❌ OpenAI API Key 누락")
    if not serper_loaded:
        st.sidebar.error("❌ Serper API Key 누락")
    st.sidebar.info("💡 **안내**: `.streamlit/secrets.toml` 파일에 키를 설정해 주세요.")


# 세션 상태 초기화
if "note" not in st.session_state:
    st.session_state.note = None
if "quiz" not in st.session_state:
    st.session_state.quiz = None
if "show_quiz" not in st.session_state:
    st.session_state.show_quiz = False

# 4. 메인 콘텐츠 영역
st.markdown('<div class="main-title">📚학습 에이전트🤖</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">계층적 에이전트 협업 시스템(CrewAI)을 통한 나만의 학습 노트와 퀴즈를 만들어보세요.</div>', unsafe_allow_html=True)

# 입력 폼 컬럼 분할
st.markdown('<div class="card">', unsafe_allow_html=True)
subject = st.text_input("학습하고 싶은 주제 (기본값: Agent)", value="Agent", help="원하시는 특정 학습 주제를 정하시면 더욱 자세히 결과가 나옵니다.")
st.markdown('</div>', unsafe_allow_html=True)


if st.button("학습 노트 & 퀴즈 생성하기"):
    # API 키 체크
    if not os.getenv("OPENAI_API_KEY") or not os.getenv("SERPER_API_KEY"):
        st.sidebar.warning("🔑 OpenAI API Key와 Serper API Key가 필요합니다. 사이드바에 입력해 주세요.")
        st.error("🔑 API 키 설정이 누락되었습니다. 왼쪽 사이드바에서 API 키를 입력해 주세요.")
    else:
        st.markdown("### 🤖 에이전트 협업 실행 과정")
        
        # 에이전트 실행 상태 표시
        with st.status("🕵️ 에이전트 협업 시스템 초기화 및 분석 중...", expanded=True) as status:
            try:
                from crewai_tools import SerperDevTool
                from crewai import Agent, Task, Crew, Process
                
                status.update(label="🔍 교육 전문가들이 자료를 조사하고 노트를 기획하는 중...", state="running")
                
                search_tool = SerperDevTool()
                
                # 1. 총괄 플래너 에이전트
                planner_agent = Agent(
                    role="교육 교육과정 설계자 (Curriculum Designer)",
                    goal=f"주제 '{subject}'에 대한 전체적인 학습 흐름을 설계하고, 학습 노트와 퀴즈가 체계적으로 결합되도록 조율 및 검수합니다.",
                    backstory="당신은 복잡한 개념을 초보자도 이해하기 쉽게 단계별로 구성하는 교육 설계 전문가입니다. 하위 에이전트들이 작성한 이론 설명과 퀴즈를 검수하여 완벽한 하나의 학습 패키지를 만듭니다.",
                    allow_delegation=True,
                    llm=selected_model,
                    verbose=True
                )
                
                # 2. 학습 노트 작성 에이전트
                educator_agent = Agent(
                    role="학습 노트 작성 전문가 (Learning Note Writer)",
                    goal=f"주제 '{subject}'에 대해 핵심 개념, 상세 설명, 실용적인 예제가 포함된 체계적인 학습 노트를 작성합니다.",
                    backstory="당신은 기술 및 학술 주제를 명쾌하게 서술하는 전문 집필가입니다. 가독성을 높이기 위해 마크다운 구조(헤더, 목록, 굵은 글씨 등)를 적극적으로 활용하며, 초보자가 어려워할 만한 문법이나 개념은 주석이나 추가 설명을 덧붙여 친절하게 작성합니다.",
                    tools=[search_tool],
                    llm=selected_model,
                    verbose=True
                )
                
                # 3. 퀴즈 출제 에이전트
                quiz_agent = Agent(
                    role="학습 평가 및 퀴즈 출제자 (Quiz Creator)",
                    goal=f"주제 '{subject}'의 학습 노트를 바탕으로, 학습자의 이해도를 점검할 수 있는 양질의 퀴즈(해설 포함)를 출제합니다.",
                    backstory="당신은 학습 효과를 극대화할 수 있는 문제 출제 전문가입니다. 객관식과 주관식을 골고루 섞어 퀴즈를 만들고, 문제마다 왜 그것이 정답인지 상세하고 친절한 해설을 제공합니다.",
                    tools=[search_tool],
                    llm=selected_model,
                    verbose=True
                )
                
                status.update(label="📝 에이전트들이 학습 노트를 작성하고 퀴즈를 출제하는 중...", state="running")
                
                # 플래너 작업 정의
                planner_task = Task(
                    description=(
                        f"1. {subject}에 대한 심층적이고 체계적인 학습 노트를 작성하도록 학습 노트 작성 전문가에게 지시하십시오.\n"
                        f"2. 작성된 학습 노트를 기반으로 학습자의 이해도를 평가할 수 있는 3개 이상의 퀴즈(객관식 및 주관식 혼합, 정답 및 해설 포함)를 출제하도록 퀴즈 출제자에게 지시하십시오.\n"
                        f"3. 최종 결과물은 학습 노트를 먼저 배치하고, 퀴즈 영역은 반드시 맨 뒤에 구분선 `---QUIZ_START---`로 분리하여 배치하십시오. (모든 결과는 한국어로 나와야합니다)\n"
                        f"예시 구조:\n"
                        f"[학습 노트 내용]\n"
                        f"---QUIZ_START---\n"
                        f"[퀴즈 내용]\n"
                    ),
                    expected_output=(
                        f"주제 '{subject}'에 대한 마크다운 포맷의 상세 학습 노트와, "
                        f"`---QUIZ_START---` 구분선으로 완벽히 분리된 퀴즈 및 상세 해설 텍스트"
                    ),
                    agent=planner_agent
                )
                
                # 크루 구성 및 실행 (계층적 프로세스)
                crew = Crew(
                    agents=[educator_agent, quiz_agent],
                    tasks=[planner_task],
                    process=Process.hierarchical,
                    manager_agent=planner_agent,
                    verbose=True
                )
                
                result = crew.kickoff()
                
                status.update(label="✨ 노트와 퀴즈가 완성되었습니다!", state="complete")
                
                # 결과를 세션 상태에 저장 및 파싱
                raw_result = result.raw
                if "---QUIZ_START---" in raw_result:
                    parts = raw_result.split("---QUIZ_START---")
                    st.session_state.note = parts[0].strip()
                    st.session_state.quiz = parts[1].strip()
                else:
                    st.session_state.note = raw_result.strip()
                    st.session_state.quiz = "퀴즈 생성 또는 구분선이 누락되었습니다."
                st.session_state.show_quiz = False
                
                st.success("🎉 학습 콘텐츠 생성이 완료되었습니다!")
                
            except Exception as e:
                status.update(label="❌ 오류가 발생했습니다.", state="error")
                st.error(f"실행 중 오류 발생: {e}")

# 5. 결과 화면 출력 (세션 상태 기반으로 버튼 외부에 배치하여 상태 유지)
if st.session_state.note:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown("### 📚 맞춤형 학습 노트")
    st.markdown(st.session_state.note)
    st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown('<div class="card">', unsafe_allow_html=True)
    # 퀴즈 보기/숨기기 토글 버튼
    if st.button("📝 퀴즈 보기 / 숨기기"):
        st.session_state.show_quiz = not st.session_state.show_quiz
        st.rerun()
        
    if st.session_state.show_quiz:
        st.markdown("### ✍️ 실력 점검 퀴즈")
        st.markdown(st.session_state.quiz)
    st.markdown('</div>', unsafe_allow_html=True)
