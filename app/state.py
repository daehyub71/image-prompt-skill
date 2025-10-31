"""LangGraph State 정의"""

from typing import TypedDict, Dict


class GraphState(TypedDict):
    """LangGraph 워크플로우 상태"""

    # 입력
    topic: str

    # 5개 페르소나의 프롬프트 출력
    photographer_prompt: str
    digital_artist_prompt: str
    ui_ux_designer_prompt: str
    illustrator_prompt: str
    film_director_prompt: str

    # 최종 결과
    final_output: str
