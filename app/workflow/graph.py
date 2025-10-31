"""LangGraph 워크플로우 정의"""

import logging
from typing import Dict
from langgraph.graph import StateGraph, END
from app.state import GraphState
from app.agents.personas import ALL_AGENTS

logger = logging.getLogger(__name__)


def photographer_node(state: GraphState) -> Dict:
    topic = state["topic"]
    prompt = ALL_AGENTS[0].generate_prompt(topic)
    return {"photographer_prompt": prompt}


def digital_artist_node(state: GraphState) -> Dict:
    topic = state["topic"]
    prompt = ALL_AGENTS[1].generate_prompt(topic)
    return {"digital_artist_prompt": prompt}


def ui_ux_designer_node(state: GraphState) -> Dict:
    topic = state["topic"]
    prompt = ALL_AGENTS[2].generate_prompt(topic)
    return {"ui_ux_designer_prompt": prompt}


def illustrator_node(state: GraphState) -> Dict:
    topic = state["topic"]
    prompt = ALL_AGENTS[3].generate_prompt(topic)
    return {"illustrator_prompt": prompt}


def film_director_node(state: GraphState) -> Dict:
    topic = state["topic"]
    prompt = ALL_AGENTS[4].generate_prompt(topic)
    return {"film_director_prompt": prompt}


def format_output_node(state: GraphState) -> Dict:
    lines = [
        "=" * 80,
        "🎨 이미지 생성 프롬프트 - 5가지 관점",
        "=" * 80,
        "",
        f"1. 📸 사진작가 (조명, 구도, 카메라 앵글)",
        "-" * 80,
        state.get("photographer_prompt", ""),
        "",
        f"2. 🎨 디지털 아티스트 (색감, 스타일, 분위기)",
        "-" * 80,
        state.get("digital_artist_prompt", ""),
        "",
        f"3. 💻 UI/UX 디자이너 (레이아웃, 가독성, 사용성)",
        "-" * 80,
        state.get("ui_ux_designer_prompt", ""),
        "",
        f"4. ✏️ 일러스트레이터 (표현 기법, 디테일, 텍스처)",
        "-" * 80,
        state.get("illustrator_prompt", ""),
        "",
        f"5. 🎬 영화 감독 (스토리텔링, 감성, 장면 연출)",
        "-" * 80,
        state.get("film_director_prompt", ""),
        "",
        "=" * 80,
    ]
    return {"final_output": "\n".join(lines)}


def create_workflow() -> StateGraph:
    workflow = StateGraph(GraphState)
    
    # 노드 추가
    workflow.add_node("photographer", photographer_node)
    workflow.add_node("digital_artist", digital_artist_node)
    workflow.add_node("ui_ux_designer", ui_ux_designer_node)
    workflow.add_node("illustrator", illustrator_node)
    workflow.add_node("film_director", film_director_node)
    workflow.add_node("format_output", format_output_node)
    
    # 엣지 추가 (병렬 실행)
    workflow.set_entry_point("photographer")
    workflow.add_edge("photographer", "digital_artist")
    workflow.add_edge("digital_artist", "ui_ux_designer")
    workflow.add_edge("ui_ux_designer", "illustrator")
    workflow.add_edge("illustrator", "film_director")
    workflow.add_edge("film_director", "format_output")
    workflow.add_edge("format_output", END)
    
    return workflow.compile()
