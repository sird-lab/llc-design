# llc-design

社会インフラ研究開発合同会社（仮称）の設立構想、基本合意、事業計画、ヒアリング項目、Q&A、共通基盤構想を整理するためのドキュメントリポジトリです。

このリポジトリは、将来的に `sird-lab` GitHub organization 配下で公開できる状態を目指して整備しています。

## 文書一覧

- [設立準備委員会向け基本構想書](docs/01_establishment_basic_plan.md)
- [出資・知財・出向に関する基本合意書（案）](docs/02_basic_agreement_draft.md)
- [3年間事業計画書（案）](docs/03_three_year_business_plan.md)
- [創業メンバー ヒアリングシート](docs/04_founding_member_interview_sheet.md)
- [社会インフラ研究開発合同会社 構想Q&A集](docs/05_social_infrastructure_qna.md)
- [社会インフラ共通基盤（仮称）戦略構想書](docs/06_social_infrastructure_strategic_vision.md)

## 運用方針

- 設立検討に関する修正は、原則としてプルリクエスト（PR）で提案し、レビュー後に `main` ブランチへ取り込みます。
- 重要な前提、数値、権利関係、公開範囲に関わる変更は、PR 上で意図と影響範囲を明記します。
- PDF、DOCX、PPTX などの生成物・ローカル作業ファイルは原則として Git では管理しません。
- 公開前には、機密情報、第三者権利、ライセンス方針を確認します。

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

現時点では、公開時のライセンスは未定です。

ライセンスを明示するまでは、著作権者がすべての権利を留保します。
