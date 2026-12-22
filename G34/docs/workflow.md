# AI agent workflow（2026-12-17 實際過程）
```mermaid
flowchart LR
A[組員提供指引與資料] --> B[AI 規劃結構] --> C[實作與重算] --> D[執行測試] --> E{發現問題} --> F[組員決定] --> G[修正並重跑]
```
人工決策點：同意修改異常值規則；回覆門檻依據找不到；提供來源、日期與分工。
證據：debug_log.md、tests.md、results/。組員各自的審查結果【待填】。
