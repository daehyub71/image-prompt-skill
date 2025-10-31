# Image Prompt Generator Skill

**LangGraph 기반 이미지 생성 프롬프트 제너레이터**

주제를 입력하면 5명의 전문가 페르소나가 각자의 관점으로 이미지 생성 AI용 프롬프트를 작성합니다.

## 📸 5가지 페르소나

1. **📸 사진작가** - 조명, 구도, 카메라 앵글
2. **🎨 디지털 아티스트** - 색감, 스타일, 분위기
3. **💻 UI/UX 디자이너** - 레이아웃, 가독성, 사용성
4. **✏️ 일러스트레이터** - 표현 기법, 디테일, 텍스처
5. **🎬 영화 감독** - 스토리텔링, 감성, 장면 연출

모든 프롬프트는 **16:9 비율**로 생성됩니다.

## 🚀 빠른 시작

### 1. 설치

```bash
# 저장소 클론
git clone https://github.com/daehyub71/image-prompt-skill.git
cd image-prompt-skill

# 가상환경 생성 및 활성화
python -m venv venv
source venv/bin/activate  # macOS/Linux
# Windows: venv\Scripts\activate

# 의존성 설치
pip install -r requirements.txt
```

### 2. 환경 설정

```.env
# .env 파일 생성
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=llama3.1:8b
TEMPERATURE=0.7
LOG_LEVEL=INFO
```

### 3. Ollama 실행

다른 터미널에서:

```bash
ollama serve
```

### 4. 실행

```bash
# 기본 사용
python main.py --topic "석양이 지는 바다"

# 자세한 로그
python main.py --topic "미래 도시의 야경" --verbose
```

## 🎬 사용 예시

```bash
python main.py --topic "봄날의 벚꽃 정원"
```

**출력:**

```
================================================================================
🎨 이미지 생성 프롬프트 - 5가지 관점
================================================================================

1. 📸 사진작가 (조명, 구도, 카메라 앵글)
--------------------------------------------------------------------------------
Soft morning light filtering through cherry blossom trees, low angle shot 
capturing pink petals falling, shallow depth of field with bokeh effect,
rule of thirds composition, aspect ratio 16:9

2. 🎨 디지털 아티스트 (색감, 스타일, 분위기)
--------------------------------------------------------------------------------
Dreamy pastel color palette with soft pinks and whites, impressionistic style,
ethereal atmosphere, delicate brush strokes, spring mood, aspect ratio 16:9

... (3개 더)
```

## 🏗️ 기술 스택

- **LangGraph** - 멀티 에이전트 워크플로우
- **LangChain** - LLM 오케스트레이션  
- **Ollama** - 로컬 LLM (Llama 3.1)
- **Click** - CLI 인터페이스
- **Rich** - 터미널 출력 포맷팅

## 📁 프로젝트 구조

```
image-prompt-skill/
├── app/
│   ├── agents/
│   │   ├── base_agent.py      # 베이스 에이전트
│   │   └── personas.py         # 5개 페르소나 정의
│   ├── workflow/
│   │   └── graph.py            # LangGraph 워크플로우
│   ├── config.py               # 설정
│   └── state.py                # 상태 정의
├── mcp/
│   └── server.py               # MCP 서버 (Claude Desktop용)
├── main.py                     # CLI 진입점
├── requirements.txt
└── README.md
```

## 🔧 개발

```bash
# 가상환경 활성화
source venv/bin/activate

# 테스트 실행
python main.py --topic "테스트 주제" --verbose
```

## ✨ 특징

- **LLM 기반 창의적 프롬프트**: Ollama + Llama 3.1로 다양한 프롬프트 생성
- **5개 전문가 페르소나**: 각 분야별 전문가 관점 제공
- **LangGraph 워크플로우**: 체계적인 멀티 에이전트 시스템
- **로컬 실행**: 완전 무료, 데이터 프라이버시 보장
- **16:9 비율**: 모든 이미지 생성 AI에 최적화

## 📚 참고 문서

- [LangGraph 공식 문서](https://langchain-ai.github.io/langgraph/)
- [Ollama 공식 사이트](https://ollama.ai/)
- [Llama 3.1 모델](https://ai.meta.com/llama/)

## 🤝 기여

버그 리포트, 기능 제안, Pull Request 환영합니다!

## 📝 라이선스

MIT License

---

**작성자**: @daehyub71
**버전**: 1.0.0
**최종 업데이트**: 2025-10-28
