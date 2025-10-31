#!/usr/bin/env python
"""CLI 진입점"""

import logging
import click
from rich.console import Console
from rich.panel import Panel
from app.workflow.graph import create_workflow

console = Console()


def setup_logging(verbose: bool):
    level = logging.DEBUG if verbose else logging.INFO
    logging.basicConfig(level=level, format='%(asctime)s - %(levelname)s - %(message)s')


@click.command()
@click.option('--topic', '-t', required=True, help='이미지 주제')
@click.option('--verbose', '-v', is_flag=True, help='자세한 로그')
def main(topic: str, verbose: bool):
    """이미지 생성 프롬프트 제너레이터 (LangGraph)"""
    setup_logging(verbose)
    
    console.print(Panel(f"🎨 주제: {topic}", border_style="magenta"))
    
    with console.status("[bold green]5명의 전문가가 프롬프트를 생성 중..."):
        workflow = create_workflow()
        result = workflow.invoke({"topic": topic})
    
    console.print(result["final_output"])
    console.print("\n✨ Tip: 각 프롬프트를 DALL-E, Midjourney, Stable Diffusion 등에 사용하세요!")


if __name__ == "__main__":
    main()
