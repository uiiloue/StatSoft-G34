# 超商與速食午餐組合的營養達標分析
115-1 程式設計與統計軟體期末專題｜G34
成員：尹家琳、盧以芹、歐宥宜
成果首頁：../index.htm

## 專題問題與範圍
在 7-11 與麥當勞各挑 1 份主食加 1 份副餐，能否同時符合熱量、蛋白質、澱粉、脂肪四項門檻？跨通路混搭是否比同通路搭配更容易達標？基準為同通路搭配。
範圍：兩家通路共 152 種組合 × 4 個族群 = 608 筆。不含兩份以上副餐、其他通路。結果僅供選擇參考，不是醫療建議。

## 分工
- 尹家琳：資料整理、Python（src/analyze_meals.py）
- 盧以芹：統計、R 繪圖與測試（analysis/analysis_and_plots.R）
- 歐宥宜：AI 協作、網站、報告、簡報與影片
- 交叉審查：尹家琳審查盧以芹；盧以芹審查歐宥宜；歐宥宜審查尹家琳（見 docs/review.md）

## 資料夾
| 位置 | 內容 |
|---|---|
| G34/ | 成果網站、報告、簡報、影片說明、文件 |
| src/ | Python 程式（組合列舉、重算核對、敏感度分析） |
| analysis/ | R 分析與繪圖 |
| tests/ | 測試 |
| data/ | 三份原始資料、處理後資料、合併表 |
| results/ | 圖表與執行結果 |
| docs/ | 提案、資料字典、測試、AI 揭露、除錯、會議紀錄 |
| app.py | 餐點查詢小工具（Streamlit） |

## 資料來源（存取日期待確認）
- 麥當勞營養資訊：https://www.mcdonalds.com/tw/zh-tw/sustainability/good-food/nutrition-calculator.html
- 7-ELEVEN 鮮食：https://www.7-11.com.tw/freshfoods/4_snacks/index.aspx
- 衛生福利部國民健康署《每日飲食指南手冊》：https://www.hpa.gov.tw/Pages/EBook.aspx?nodeid=1208
- 一餐門檻為本組設定的假設值，非官方建議。
- 授權：未取得明確再利用授權，僅供課程分析，故儲存庫維持私人。

## 環境
- Python 3.11 以上。已測試：Python 3.12.3（Linux）、Python 3.15.2（macOS，歐宥宜）。
- R 4.3 以上。已測試：R 4.3.3；套件版本見 renv.lock。
- R 需在 UTF-8 語系執行（Linux/Mac 可設 LANG=C.UTF-8）。
- 不需網路（安裝套件除外），沒有使用外部 API，沒有費用。

## 執行步驟（在專案根目錄）
1. pip install -r requirements.txt
2. python src/analyze_meals.py
3. python src/check.py
4. python tests/test_check.py
5. python src/sensitivity.py
6. Rscript analysis/analysis_and_plots.R
7. （可選）streamlit run app.py

R 套件還原：Rscript -e 'renv::restore(lockfile="renv.lock")'

## 預期輸出（最小檢查）
- analyze_meals.py：608 筆明細、16 筆彙總。
- check.py：「列數 608，不符 0，全達標 16」。
- test_check.py：「通過」。check.py 對原始檔會顯示「停止：592 個通路欄位值異常」，這是測試的預期結果。
- R：彙總表與主資料重算相符；全達標 16/608；Fisher p = 0.204。
- 各程式約 1 分鐘內完成。

## 測試方法
正常、異常與邊界案例見 docs/tests.md；除錯紀錄見 docs/debug_log.md；非作者重跑（歐宥宜，macOS）見 docs/tests.md。

## 已知問題與限制
- 四組門檻為假設值，原始換算方式已無紀錄；已做 ±10% 敏感度分析。
- 菜單數值未逐項對照官網。
- 資料非隨機樣本，同一組合重複用於 4 個族群，p 值與區間僅供描述參考。
- 合併表曾因 Excel 將「7-11」轉成日期而出錯，已改為文字，原檔保留於 data/original。

## 授權
尚未決定。第三方資料依原來源規定。
