

## 1. 第三方資料
| 資料 | 提供者與網址 | 取得方式 | 存取日期 | 授權與可否重新散布 | 本專案用途 |
|---|---|---|---|---|---|
| 麥當勞餐點價格與營養 | 麥當勞台灣 https://www.mcdonalds.com/tw/zh-tw/sustainability/good-food/nutrition-calculator.html | 官網查詢後整理 |  12/1 | 未確認，僅供課程分析 | data/menu_mcd.csv |
| 7-11 餐點價格與營養 | 7-ELEVEN https://www.7-11.com.tw/freshfoods/4_snacks/index.aspx | 官網查詢後整理 | 12/1 | 未確認，僅供課程分析 | data/menu_711.csv |
| 一餐營養門檻 | 參考衛生福利部國民健康署《每日飲食指南手冊》 https://www.hpa.gov.tw/Pages/EBook.aspx?nodeid=1208 | 本組整理為假設值 | 12/1 | 數值為本組設定，非官方；原手冊授權未確認 | data/guideline.csv |

## 2. 本組程式與文件
| 項目 | 作者 | 
|---|---|---|
| src/analyze_meals.py | Gemini 初稿，尹佳琳檢查與使用 |
| analysis/analysis_and_plots.R | 盧以芹請 AI 協助產生 | 

| src/check.py、src/sensitivity.py、app.py、tests/ | Claude 撰寫，經組員使用 | 
| 報告、簡報、網頁、docs/ | 本組（含 AI 協助草稿） | 
| 圖表（results/、G34/assets/） | 由本組資料以 R、Python 產生 | 

## 3. 使用的開放原始碼套件（僅使用，未散布其原始碼）
- Python：pandas、scipy、openpyxl、streamlit（各依其開源授權）
- R：readxl、dplyr、tidyr、ggplot2（各依其開源授權）
- 版本見 requirements.txt 與 renv.lock。

## 4. 其他素材
- 本專案未使用受訪者資料或個人資料。
- 未使用他組作品。
