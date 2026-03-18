import argparse
import os
import re
from datetime import datetime
from pathlib import Path

from src.crew import build_single_crew, build_prospect_crew


def sanitize_filename(name: str) -> str:
    return re.sub(r'[\\/*?:"<>|]', "_", name).strip()


def save_output(output_dir: Path, filename: str, content: str) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)
    filepath = output_dir / filename
    filepath.write_text(content, encoding="utf-8")
    print(f"  保存: {filepath}")


def run_single(company_name: str, area: str, output_base: Path) -> None:
    """単体モード: 1社を分析"""
    print(f"\n{'='*60}")
    print(f"  企業分析開始: {company_name}（{area}）")
    print(f"{'='*60}\n")

    crew = build_single_crew(company_name, area)
    result = crew.kickoff()

    company_dir = output_base / sanitize_filename(company_name)

    tasks_output = result.tasks_output
    if len(tasks_output) >= 1:
        save_output(company_dir, "research.md", tasks_output[0].raw)
    if len(tasks_output) >= 2:
        save_output(company_dir, "diagnosis.md", tasks_output[1].raw)
    if len(tasks_output) >= 3:
        save_output(company_dir, "email.md", tasks_output[2].raw)

    print(f"\n  {company_name} の分析完了!")


def parse_prospect_list(raw_output: str) -> list[str]:
    """Prospect Agentの出力から企業名を抽出する"""
    # 除外するラベル名（これらは企業名ではない）
    exclude_labels = {
        "企業名", "HPのURL", "電話番号", "メールアドレス", "SNSアカウント",
        "事業概要", "HPの課題所感", "見込み企業リスト",
    }

    def is_valid_company(name: str) -> bool:
        name = name.strip()
        if not name:
            return False
        if name in exclude_labels:
            return False
        if name.startswith("http"):
            return False
        if len(name) > 50:
            return False
        return True

    companies = []
    has_explicit_label = "企業名" in raw_output and ":" in raw_output

    for line in raw_output.split("\n"):
        line = line.strip()
        # "- 企業名: 〇〇" or "- **企業名**: 〇〇" パターン（最優先）
        match = re.match(r"^-\s*\*{0,2}企業名\*{0,2}\s*[:：]\s*(.+)", line)
        if match:
            name = match.group(1).strip()
            if is_valid_company(name) and name not in companies:
                companies.append(name)
            continue

    # 「企業名:」パターンで見つからなかった場合のみ見出しパターンを試行
    if not companies:
        for line in raw_output.split("\n"):
            line = line.strip()
            # "### 1. 企業名（補足）" パターン（見出し + 番号）
            match = re.match(r"^#{1,3}\s+\d+\.\s+(.+)", line)
            if match:
                name = match.group(1).strip()
                if is_valid_company(name) and name not in companies:
                    companies.append(name)
                continue
    return companies


def run_explore(area: str, industry: str, max_results: int, output_base: Path) -> None:
    """探索モード: 見込み企業を探索 → 各社を分析"""
    print(f"\n{'='*60}")
    print(f"  見込み企業探索: {area} / {industry}")
    print(f"{'='*60}\n")

    # フェーズ1: 見込み企業リストアップ
    prospect_crew = build_prospect_crew(area, industry, max_results)
    prospect_result = prospect_crew.kickoff()

    prospect_raw = prospect_result.raw
    save_output(output_base, "prospects.md", prospect_raw)

    # 企業名を抽出
    companies = parse_prospect_list(prospect_raw)
    if not companies:
        print("\n  見込み企業が見つかりませんでした。")
        return

    print(f"\n  {len(companies)}社の見込み企業を発見:")
    for i, name in enumerate(companies, 1):
        print(f"    {i}. {name}")

    # フェーズ2: 各社を分析
    for company_name in companies[:max_results]:
        run_single(company_name, area, output_base)

    # サマリー作成
    summary_lines = [
        f"# 探索結果サマリー\n",
        f"- 対象: {area} / {industry}\n",
        f"- 実行日: {datetime.now().strftime('%Y-%m-%d %H:%M')}\n",
        f"- 分析企業数: {min(len(companies), max_results)}\n\n",
        "## 分析企業一覧\n",
    ]
    for i, name in enumerate(companies[:max_results], 1):
        summary_lines.append(f"{i}. {name}\n")
    save_output(output_base, "summary.md", "".join(summary_lines))


def main() -> None:
    parser = argparse.ArgumentParser(description="CrewAI HP制作営業支援システム")
    parser.add_argument("--company", type=str, help="ターゲット企業名（単体モード）")
    parser.add_argument("--area", type=str, required=True, help="対象地域（例: 鳥取県米子市、福岡県）")
    parser.add_argument("--industry", type=str, help="業種（探索モードで必須）")
    parser.add_argument("--max-results", type=int, default=20, help="探索モードの最大企業数（デフォルト: 20）")
    args = parser.parse_args()

    # 出力ディレクトリ
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    project_root = Path(__file__).resolve().parent.parent

    if args.company:
        # 単体モード
        output_base = project_root / "output" / f"{sanitize_filename(args.company)}_{timestamp}"
        run_single(args.company, args.area, output_base)
    elif args.industry:
        # 探索モード
        output_base = project_root / "output" / f"{sanitize_filename(args.area)}_{sanitize_filename(args.industry)}_{timestamp}"
        run_explore(args.area, args.industry, args.max_results, output_base)
    else:
        parser.error("--company または --industry のいずれかを指定してください")

    print(f"\n{'='*60}")
    print(f"  全処理完了! 結果: {output_base}")
    print(f"{'='*60}\n")


if __name__ == "__main__":
    main()
