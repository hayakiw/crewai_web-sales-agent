from crewai import Agent
from crewai_tools import SerperDevTool, ScrapeWebsiteTool

from src.config import MODEL_NAME

search_tool = SerperDevTool()
scrape_tool = ScrapeWebsiteTool()


def create_prospect_agent() -> Agent:
    return Agent(
        role="見込み企業リサーチャー",
        goal="指定された都道府県・業種で、ホームページの改善が必要な企業を探し出す",
        backstory=(
            "あなたはWeb制作会社の営業リサーチャーです。"
            "HPが古い・存在しない・スマホ未対応の企業を見つけ出すのが得意です。"
            "地方の中小企業のWeb活用状況に精通しています。"
        ),
        tools=[search_tool, scrape_tool],
        llm=MODEL_NAME,
        verbose=True,
    )


def create_research_agent() -> Agent:
    return Agent(
        role="Webサイト調査スペシャリスト",
        goal="ターゲット企業の既存ホームページを詳細に調査し、現状を正確に把握する",
        backstory=(
            "あなたはWeb制作のプロフェッショナルです。"
            "HPの構造・デザイン・SEO・コンテンツを的確に評価できます。"
            "数多くの企業サイトを分析してきた経験があります。"
        ),
        tools=[search_tool, scrape_tool],
        llm=MODEL_NAME,
        verbose=True,
    )


def create_diagnosis_agent() -> Agent:
    return Agent(
        role="ホームページ診断コンサルタント",
        goal="既存HPの課題を特定し、改善による事業効果を具体的に提示する",
        backstory=(
            "あなたはWeb制作・デジタルマーケティングのコンサルタントです。"
            "HPの問題点をビジネスインパクトと紐づけて説明できます。"
            "デザイン・SEO・モバイル対応・コンテンツ・セキュリティ・集客力の"
            "6つの観点から総合的に診断します。"
        ),
        llm=MODEL_NAME,
        verbose=True,
    )


def create_email_agent() -> Agent:
    return Agent(
        role="HP制作営業メールスペシャリスト",
        goal="診断結果に基づき、HP制作・リニューアルの提案メールを作成する",
        backstory=(
            "あなたはWeb制作会社の営業担当です。"
            "相手企業のHP課題に寄り添い、リニューアルの価値を分かりやすく伝える"
            "提案メールが書けます。押し売りではなく「無料診断」や「事例紹介」で"
            "次のアクションにつなげるスタイルです。"
            "地方企業にも親しみやすいトーンで書くことを心がけています。"
        ),
        llm=MODEL_NAME,
        verbose=True,
    )
