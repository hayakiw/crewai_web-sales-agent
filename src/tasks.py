from crewai import Task, Agent


def create_prospect_task(agent: Agent, area: str, industry: str, max_results: int) -> Task:
    return Task(
        description=(
            f"{area}で"
            f"{'業種を問わず' if industry == '全業種' else f'{industry}業界で'}"
            f"、ホームページの改善が必要と思われる企業を"
            f"最大{max_results}社探索してください。\n\n"
            "以下の条件に該当する企業を優先的にリストアップしてください:\n"
            "- ホームページが存在しない、またはデザインが明らかに古い\n"
            "- スマートフォン対応（レスポンシブデザイン）がされていない\n"
            "- 情報が長期間更新されていない\n"
            "- Google検索で上位に表示されていない\n"
            "- HTTPSに対応していない\n\n"
            f"検索時は「{area} 企業」「{area} 会社」"
            f"{'「' + area + ' ' + industry + '」' if industry != '全業種' else ''}"
            "などのキーワードで検索し、実際にHPを確認してください。"
        ),
        expected_output=(
            "見込み企業リスト（Markdown形式）。各企業について以下を記載:\n"
            "- 企業名\n"
            "- HPのURL（存在する場合）\n"
            "- 電話番号（判明する場合）\n"
            "- メールアドレス（判明する場合）\n"
            "- SNSアカウント（Facebook/Instagram/X/LINE等、判明する場合はURL付き）\n"
            "- 事業概要\n"
            "- HPの課題所感（なぜ改善が必要か）"
        ),
        agent=agent,
    )


def create_research_task(agent: Agent, company_name: str, area: str) -> Task:
    return Task(
        description=(
            f"{area}の「{company_name}」のホームページについて詳細に調査してください。\n\n"
            "調査項目:\n"
            "1. 企業の基本情報（業種・所在地・事業内容）\n"
            "2. 連絡先情報\n"
            "   - 電話番号\n"
            "   - メールアドレス（問い合わせ先）\n"
            "3. SNSアカウントの有無と各URL\n"
            "   - Facebook\n"
            "   - Instagram\n"
            "   - X（旧Twitter）\n"
            "   - LINE公式アカウント\n"
            "   - YouTube\n"
            "   - その他（TikTok、Threads等）\n"
            "4. 既存HPのURL・主要ページの構成\n"
            "5. デザインの印象（モダン/古い/テンプレート感/独自性）\n"
            "6. モバイル対応状況（レスポンシブかどうか）\n"
            "7. 更新頻度（最終更新日の推定、ニュースやブログの有無）\n"
            "8. HTTPS対応状況\n"
            "9. 同業他社のHP状況との比較\n\n"
            "実際にHPにアクセスして内容を確認してください。\n"
            "SNSアカウントはHP内のリンクやGoogle検索で探してください。"
        ),
        expected_output=(
            "HP現状調査レポート（Markdown形式）。\n"
            "上記の各調査項目について具体的な事実を記載すること。\n"
            "特に連絡先（電話番号・メールアドレス）とSNS情報は、\n"
            "判明したものはURL付きで、不明なものは「不明」と明記すること。"
        ),
        agent=agent,
    )


def create_diagnosis_task(agent: Agent) -> Task:
    return Task(
        description=(
            "リサーチ結果を基に、ホームページを以下の6つの観点で診断してください。\n\n"
            "## 診断観点\n"
            "1. **デザイン・UI/UX**: 見た目の古さ、使いやすさ、ブランドイメージとの整合性\n"
            "2. **SEO**: 検索エンジン最適化の状況、タイトル・メタ情報の適切さ\n"
            "3. **モバイル対応**: レスポンシブデザインの有無、スマホでの使いやすさ\n"
            "4. **コンテンツ**: 情報の充実度、更新頻度、CTA（問い合わせ導線）の有無\n"
            "5. **セキュリティ**: HTTPS対応、SSL証明書の状況\n"
            "6. **集客力**: HPが営業・集客ツールとして機能しているか\n\n"
            "## 評価方法\n"
            "- 各項目をS/A/B/C/Dの5段階で評価\n"
            "- 総合スコアを算出（S=5, A=4, B=3, C=2, D=1の平均）\n"
            "- 改善による期待効果を具体的に提示（集客増・問い合わせ増・信頼性向上等）\n"
            "- 改善の優先順位を提案"
        ),
        expected_output=(
            "HP診断レポート（Markdown形式）。\n"
            "- 6項目の評価（S〜Dランク + 具体的な所見）\n"
            "- 総合スコアと総評\n"
            "- 改善による期待効果\n"
            "- 改善の優先順位"
        ),
        agent=agent,
    )


def create_email_task(agent: Agent, area: str) -> Task:
    return Task(
        description=(
            "診断レポートを基に、HP制作・リニューアルの提案営業メールを作成してください。\n\n"
            "## メール構成\n"
            "1. **件名**: 開封率を意識し、HP・Webに関する具体的なキーワードを含める\n"
            "2. **本文**（300〜500文字）:\n"
            "   - 挨拶 + 自社紹介（1行）\n"
            "   - 相手HPの良い点への言及（共感）\n"
            "   - さりげない課題の指摘（診断結果から1〜2点）\n"
            "   - 改善による具体的メリット\n"
            "   - 次のアクション提案（無料HP診断、事例資料送付、15分のオンライン相談等）\n\n"
            "## トーン\n"
            "- フォーマル過ぎず、かつビジネスに適切\n"
            f"- {area}の地域性に配慮した親しみやすい表現\n"
            "- 押し売り感を出さない\n"
            "- 具体的な数値やメリットで説得力を持たせる"
        ),
        expected_output=(
            "すぐ送信可能な営業メール。\n"
            "- 件名\n"
            "- 本文（300〜500文字）\n"
            "- 追伸（任意）"
        ),
        agent=agent,
    )
