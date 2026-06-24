# 📚 CrewAI 기반 맞춤형 학습 에이전트 (Streamlit)

이 프로젝트는 **CrewAI**와 **Streamlit**을 활용하여 사용자가 입력한 특정 주제에 대해 실시간으로 정보를 검색하고, 교육 전문가 에이전트들의 협업을 통해 체계적인 **학습 노트**와 **실력 점검 퀴즈**를 자동 생성하는 웹 어플리케이션입니다.

현재 Streamlit을 통해 배포 가능한 형태로 최적화되어 있습니다.

---

## 🌟 주요 기능
- **계층적 에이전트 협업 시스템 (Hierarchical Process)**:
  - **교육 교육과정 설계자 (Curriculum Designer - Manager)**: 학습 흐름 설계, 검수 및 에이전트 간 조율 총괄
  - **학습 노트 작성 전문가 (Learning Note Writer)**: 핵심 개념 정리, 상세 설명 및 실용적인 코드 예제 작성
  - **학습 평가 및 퀴즈 출제자 (Quiz Creator)**: 작성된 노트를 바탕으로 퀴즈(객관식/주관식 혼합 및 정답/해설) 출제
- **실시간 웹 검색**: `SerperDevTool`을 이용하여 최신 정보를 실시간 검색하고 학습 노트에 반영
- **인터랙티브 UI/UX (Streamlit)**: 
  - 세련된 커스텀 CSS 스타일링 적용 (타이틀 그라데이션, 카드 레이아웃, 버튼 마이크로 애니메이션 등)
  - 학습 완료 후 퀴즈 보기/숨기기 토글 기능으로 깔끔한 학습 환경 제공
  - 사이드바를 통한 LLM 모델 선택 기능 (`gpt-4o-mini` / `gpt-4o`) 및 API 키 연동 상태 시각화

---

## 🛠 기술 스택
- **Language**: Python 3.10+
- **Web Framework**: Streamlit
- **Agent Framework**: CrewAI & CrewAI Tools
- **LLM**: OpenAI (GPT-4o / GPT-4o-mini)
- **Search API**: Serper API

---

## 🚀 시작하기

### 1. 사전 요구사항 (Prerequisites)
이 프로젝트를 실행하고 에이전트를 작동시키기 위해 다음 API 키가 필요합니다.
- [OpenAI API Key](https://platform.openai.com/)
- [Serper API Key](https://serper.dev/) (구글 검색 결과 수집용)

### 2. 설치 및 환경 구성
저장소를 로컬에 복제한 후 필요한 패키지를 설치합니다.

```bash
# 저장소 클론
git clone <your-github-repository-url>
cd <repository-name>

# 의존성 패키지 설치
pip install -r requirements.txt
```

### 3. API 키 설정 (Streamlit Secrets)
Streamlit은 보안 자격 증명을 안전하게 관리하기 위해 `secrets.toml`을 지원합니다.

#### 방법 A: 로컬 환경 실행 시
프로젝트 루트 디렉토리에 `.streamlit/secrets.toml` 파일을 생성하고 아래와 같이 키를 입력합니다.
```toml
# .streamlit/secrets.toml
OPENAI_API_KEY = "your-openai-api-key"
SERPER_API_KEY = "your-serper-api-key"
```

#### 방법 B: Streamlit Cloud 배포 시
Streamlit Cloud Dashboard에서 배포된 앱의 **Settings -> Secrets** 탭으로 이동하여 비밀 값을 입력해 줍니다.
```toml
OPENAI_API_KEY = "your-openai-api-key"
SERPER_API_KEY = "your-serper-api-key"
```

### 4. 로컬 실행
```bash
streamlit run crewai/05_05_myagent.py
```
브라우저에서 `http://localhost:8501` 주소로 자동 연결됩니다.

---

## 📂 프로젝트 구조
```text
├── crewai
│   └── 05_05_myagent.py   # 메인 Streamlit 및 CrewAI 실행 파일
├── requirements.txt       # 의존성 패키지 목록 (streamlit, crewai, crewai-tools 등)
└── README.md              # 프로젝트 설명 파일
```
