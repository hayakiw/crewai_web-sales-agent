from crewai import Crew, Process

from src.agents import (
    create_prospect_agent,
    create_research_agent,
    create_diagnosis_agent,
    create_email_agent,
)
from src.tasks import (
    create_prospect_task,
    create_research_task,
    create_diagnosis_task,
    create_email_task,
)


def build_single_crew(company_name: str, area: str) -> Crew:
    """単体モード: 1社を調査 → 診断 → メール作成"""
    research_agent = create_research_agent()
    diagnosis_agent = create_diagnosis_agent()
    email_agent = create_email_agent()

    research_task = create_research_task(research_agent, company_name, area)
    diagnosis_task = create_diagnosis_task(diagnosis_agent)
    email_task = create_email_task(email_agent, area)

    return Crew(
        agents=[research_agent, diagnosis_agent, email_agent],
        tasks=[research_task, diagnosis_task, email_task],
        process=Process.sequential,
        verbose=True,
    )


def build_prospect_crew(area: str, industry: str, max_results: int) -> Crew:
    """探索モード（フェーズ1）: 見込み企業をリストアップ"""
    prospect_agent = create_prospect_agent()
    prospect_task = create_prospect_task(prospect_agent, area, industry, max_results)

    return Crew(
        agents=[prospect_agent],
        tasks=[prospect_task],
        process=Process.sequential,
        verbose=True,
    )
