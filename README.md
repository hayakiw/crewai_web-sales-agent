# CrewAI ホームページ制作 営業支援システム

指定した地域（都道府県・市区町村）内の企業のホームページを自動調査・診断し、HP制作/リニューアル提案の営業メールを生成するツールです。

## 機能

- **単体モード**: 企業名を指定して1社のHPを分析
- **探索モード**: 地域 + 業種を指定し、HP改善が必要な企業を自動探索して分析

### 処理フロー

1. **見込み企業探索**（探索モードのみ）- 対象地域内でHP改善が必要な企業をリストアップ
2. **HP現状調査** - 既存HPのデザイン・構成・更新頻度・連絡先・SNS等を調査
3. **HP診断** - デザイン/SEO/モバイル対応/コンテンツ/セキュリティ/集客力の6軸で評価
4. **営業メール作成** - 診断結果に基づくHP制作提案メールを生成

※ メールは自動送信されません。`output/` に保存されるので、内容を確認してから送信してください。

## セットアップ

### 1. APIキーの取得

以下の2つのAPIキーが必要です。

| キー | 用途 | 取得先 |
|------|------|--------|
| `GEMINI_API_KEY` | LLM（Gemini 2.5 Flash） | https://aistudio.google.com/ |
| `SERPER_API_KEY` | Google検索API（無料枠2,500回） | https://serper.dev/ |

### 2. 環境変数の設定

`.env.example` をコピーして `.env` を作成し、APIキーを記入してください。

```bash
cp .env.example .env
```

```env
GEMINI_API_KEY=your-gemini-api-key
SERPER_API_KEY=your-serper-api-key
MODEL_NAME=gemini/gemini-2.5-flash
```

### 3. Dockerイメージのビルド

```bash
docker compose build
```

## 使い方

### 単体モード（1社を分析）

```bash
docker compose run --rm creaw-ai --company "株式会社〇〇" --area "鳥取県米子市"
```

### 探索モード（地域 + 業種で企業を探索 → 分析）

```bash
docker compose run --rm creaw-ai --area "鳥取県米子市" --industry "飲食業"
```

### 探索数を指定

```bash
docker compose run --rm creaw-ai --area "鳥取県" --industry "飲食業" --max-results 3
```

### オプション一覧

| オプション | 必須 | 説明 |
|------------|------|------|
| `--company` | △ | ターゲット企業名（単体モード時に指定） |
| `--area` | ○ | 対象地域（例: 鳥取県、鳥取県米子市、福岡県福岡市博多区） |
| `--industry` | △ | 業種（探索モード時に指定） |
| `--max-results` | - | 探索モードの最大企業数（デフォルト: 20） |

※ `--company` または `--industry` のいずれかが必須です。

## 出力

結果は `output/` ディレクトリに保存されます（Dockerのボリュームマウントでホスト側に出力）。

```
output/
└── 鳥取県米子市_飲食業_20260318_120000/
    ├── summary.md          # 全体サマリー（探索モード時）
    ├── prospects.md        # 見込み企業リスト（探索モード時）
    ├── 企業A/
    │   ├── research.md     # HP現状調査レポート
    │   ├── diagnosis.md    # HP診断レポート（S〜Dランク評価）
    │   └── email.md        # 営業メール（件名 + 本文）
    └── 企業B/
        ├── research.md
        ├── diagnosis.md
        └── email.md
```
