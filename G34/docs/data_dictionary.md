# 資料字典
| 欄位 | 型態 | 單位/說明 |
|-|-|-|
|餐點名稱、分類|文字|菜單品項|
|價格|數值|新臺幣元|
|熱量|數值|kcal|
|蛋白質、澱粉、脂肪|數值|g（合併表中澱粉對應碳水門檻，定義需確認）|
|族群角色|類別|4 類|
|*達標|布林|是否符合門檻|

清理：合併表通路欄的日期值改回「7-11」；原檔保存於 data/original。

## 資料來源
麥當勞營養資訊 https://www.mcdonalds.com/tw/zh-tw/sustainability/good-food/nutrition-calculator.html；7-ELEVEN 鮮食 https://www.7-11.com.tw/freshfoods/4_snacks/index.aspx；衛生福利部國民健康署《每日飲食指南手冊》https://www.hpa.gov.tw/Pages/EBook.aspx?nodeid=1208。存取日期均為 2026-11-20。授權：未取得明確再利用授權，僅供課程分析。一餐門檻為本組設定的假設值，非官方建議。
