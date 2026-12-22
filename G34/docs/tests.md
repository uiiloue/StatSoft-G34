# 測試紀錄（2026-12-17，AI 執行，組員需重跑確認）

## T01 正常：修正版資料，預期不符 0
```
列數 608，不符 0，全達標 16
exit 0
```

## T02 異常：原始檔含日期值，預期停止
```
停止：592 個通路欄位值異常（可能被 Excel 轉成日期）
exit 1
```

## T03 R 極端值（AI 執行）
預期 3 列合成異常資料皆標記。修改前第 3 列 FALSE；修改後 3 列皆 TRUE。見 results/r_output.txt。
## T04 查詢工具啟動與邊界（AI 執行，Streamlit 測試介面）
預設預算 120 元與最低 50 元皆無例外；50 元時顯示「沒有全達標組合」。見 results/test_app.txt。尚未用瀏覽器人工試用。

## 非作者重跑（歐宥宜）
- 日期：2026-12-17
- 電腦：MacBook Air（macOS）；Python 3.15.2；R 已安裝（RStudio）
- 來源：由 GitHub 下載 ZIP
- 指令：pip install -r requirements.txt；python src/analyze_meals.py；python src/check.py；python tests/test_check.py；Rscript analysis/analysis_and_plots.R
- 結果：Python 輸出 608 筆明細、16 筆彙總；check.py 為「列數 608，不符 0，全達標 16」；測試通過；R 執行完成，測試案例 3 三列皆為 TRUE
- 問題：無錯誤訊息
