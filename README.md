# SIRD 設立準備ナレッジベース

このリポジトリは、社会インフラ研究開発合同会社（SIRD）の設立検討に関する情報を集約するナレッジベースです。

設立構想、基本合意、事業計画、ガバナンス、AI研究開発基盤、初期研究テーマ、公開範囲、版管理方針を継続的に整理します。

## 位置付け

- 本リポジトリは、SIRD設立準備のための検討資料を管理する場所です。
- 法務、税務、労務、会計、知的財産に関する確定文書ではありません。
- 実際の契約、定款、就業条件、税務処理、労務手続きは、専門家確認を経て別途確定します。
- 公開範囲は未確定です。公開前には [公開前チェックリスト](PUBLICATION_CHECKLIST.md) と [NOTICE](NOTICE.md) を確認します。

## 文書一覧

- [設立準備委員会向け基本構想書](docs/01_establishment_basic_plan.md)
- [出資・知財・出向に関する基本合意書（案）](docs/02_basic_agreement_draft.md)
- [3年間事業計画書（案）](docs/03_three_year_business_plan.md)
- [創業メンバー ヒアリングシート](docs/04_founding_member_interview_sheet.md)
- [社会インフラ研究開発合同会社 構想Q&A集](docs/05_social_infrastructure_qna.md)
- [HAKOBUNEΘ 戦略構想書](docs/06_hakobune_theta_strategic_vision.md)
- [ガバナンス設計](docs/07_governance_design.md)
- [AI研究開発基盤計画](docs/08_ai_infrastructure_plan.md)
- [初期研究テーマ候補](docs/09_initial_research_themes.md)
- [バージョン管理方針](docs/versioning_policy.md)
- [リポジトリ運用方針](docs/repository_operations.md)

## 運用方針

- 設立検討に関する修正は、原則としてプルリクエスト（PR）で提案し、レビュー後に `main` ブランチへ取り込みます。
- 重要な前提、数値、権利関係、公開範囲に関わる変更は、PR 上で意図と影響範囲を明記します。
- PDF、DOCX、PPTX などの生成物・ローカル作業ファイルは原則として Git では管理しません。
- 公開前には、機密情報、第三者権利、ライセンス方針を確認します。
- `main` ブランチの保護方針は [リポジトリ運用方針](docs/repository_operations.md) に従います。

## 更新フロー

1. Issueで論点、修正内容、確認事項を整理します。
2. 作業ブランチを作成します。
3. 文書を更新し、必要に応じて関連文書とリンクを修正します。
4. PRを作成し、変更の目的と影響範囲を記載します。
5. 1名以上のレビューを受けてから `main` に取り込みます。
6. 必要に応じてPDF等の生成物をローカルで出力します。ただし生成物は原則としてGit管理しません。

## PDF 出力

PDF は次のコマンドで再生成できます。

```bash
python3 scripts/convert_docs_to_md_pdf.py
```

実行には `pandoc` と LibreOffice が必要です。`soffice` に PATH が通っていない場合は、`SOFFICE` を明示します。

```bash
SOFFICE=/path/to/soffice python3 scripts/convert_docs_to_md_pdf.py
```

## ライセンス

本リポジトリ全体は、明示的な許諾がない限り All rights reserved とします。

文書、構想、記述、構成、名称、補助スクリプト、その他の内容について、著作権者がすべての権利を留保します。

詳細は [NOTICE](NOTICE.md) を参照してください。
