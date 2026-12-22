#!/usr/bin/env python3
"""
115-1 程式設計與統計軟體期末專題
檔案名稱：analyze_meals.py
功能說明：
1. 讀取麥當勞、7-11 餐點資料與衛生署飲食指南（保持原始檔案唯讀）。
2. 執行欄位完整性、缺失值與負數異常值檢查。
3. 建立「主食 1 份 + 非主食 1 份」所有可能組合，區分：
   - 基準方案（同通路）：麥當勞單店（40組）、7-11單店（36組）
   - 延伸方案（跨通路混搭）：麥當勞主食+7-11副餐（36組）、7-11主食+麥當勞副餐（40組）
4. 檢核四項營養門檻（熱量上限、蛋白質下限、碳水上限、脂肪上限）與預算上限（100/120/150元）。
5. 輸出標準化 CSV 結果檔，供 R 語言進行信賴區間估計、統計檢定與視覺化。
"""

import itertools
from pathlib import Path
import pandas as pd


def load_and_validate_data(mcd_path: Path, s711_path: Path, guide_path: Path):
    """讀取原始 CSV 並進行資料驗證。"""
    mcd = pd.read_csv(mcd_path)
    s711 = pd.read_csv(s711_path)
    guide = pd.read_csv(guide_path)

    required_menu_cols = ["餐點名稱", "分類", "價格", "熱量", "蛋白質", "澱粉", "脂肪"]
    required_guide_cols = [
        "族群角色",
        "一餐熱量上限（kcal）",
        "一餐蛋白質下限（g）",
        "一餐碳水上限（g）",
        "一餐脂肪上限（g）",
    ]

    for name, df in [("麥當勞", mcd), ("7-11", s711)]:
        missing = [c for c in required_menu_cols if c not in df.columns]
        if missing:
            raise ValueError(f"{name} 資料缺少必要欄位: {missing}")
        if df[required_menu_cols].isnull().any().any():
            raise ValueError(f"{name} 資料含有缺失值，請先清理。")
        num_cols = ["價格", "熱量", "蛋白質", "澱粉", "脂肪"]
        if (df[num_cols] < 0).any().any():
            raise ValueError(f"{name} 資料含有負數異常值。")

    missing_g = [c for c in required_guide_cols if c not in guide.columns]
    if missing_g:
        raise ValueError(f"飲食指南資料缺少必要欄位: {missing_g}")

    mcd["通路"] = "麥當勞"
    s711["通路"] = "7-11"
    menu = pd.concat([mcd, s711], ignore_index=True)
    return menu, guide


def evaluate_combos(menu: pd.DataFrame, guide: pd.DataFrame) -> pd.DataFrame:
    """窮舉所有「主食 1 份 + 非主食 1 份」組合（含同通路基準與跨通路混搭）。"""
    mains = menu[menu["分類"] == "主食"]
    non_mains = menu[menu["分類"] != "主食"]

    rows = []
    for (_, a), (_, b) in itertools.product(mains.iterrows(), non_mains.iterrows()):
        is_same_store = a["通路"] == b["通路"]
        scheme = "同通路基準" if is_same_store else "跨通路混搭"
        route_label = f"{a['通路']}（同通路）" if is_same_store else f"{a['通路']}主食 + {b['通路']}副餐"

        price = float(a["價格"] + b["價格"])
        cal = float(a["熱量"] + b["熱量"])
        prot = round(float(a["蛋白質"] + b["蛋白質"]), 2)
        carb = round(float(a["澱粉"] + b["澱粉"]), 2)
        fat = round(float(a["脂肪"] + b["脂肪"]), 2)

        for _, g in guide.iterrows():
            ok_cal = cal <= g["一餐熱量上限（kcal）"]
            ok_prot = prot >= g["一餐蛋白質下限（g）"]
            ok_carb = carb <= g["一餐碳水上限（g）"]
            ok_fat = fat <= g["一餐脂肪上限（g）"]
            all_ok = ok_cal and ok_prot and ok_carb and ok_fat

            reasons = []
            if not ok_cal:
                reasons.append("熱量超標")
            if not ok_prot:
                reasons.append("蛋白質不足")
            if not ok_carb:
                reasons.append("碳水超標")
            if not ok_fat:
                reasons.append("脂肪超標")

            rows.append(
                {
                    "方案類型": scheme,
                    "通路組合": route_label,
                    "主食通路": a["通路"],
                    "主食": a["餐點名稱"],
                    "副餐通路": b["通路"],
                    "副餐": b["餐點名稱"],
                    "副餐分類": b["分類"],
                    "組合名稱": f"[{a['通路']}]{a['餐點名稱']} + [{b['通路']}]{b['餐點名稱']}",
                    "總價格": price,
                    "總熱量": cal,
                    "總蛋白質": prot,
                    "總澱粉": carb,
                    "總脂肪": fat,
                    "族群角色": g["族群角色"],
                    "熱量達標": ok_cal,
                    "蛋白質達標": ok_prot,
                    "碳水達標": ok_carb,
                    "脂肪達標": ok_fat,
                    "營養全達標": all_ok,
                    "預算100內全達標": all_ok and (price <= 100),
                    "預算120內全達標": all_ok and (price <= 120),
                    "預算150內全達標": all_ok and (price <= 150),
                    "未達標原因": "全達標" if all_ok else ";".join(reasons),
                }
            )
    return pd.DataFrame(rows)


def summarize_results(combos_df: pd.DataFrame) -> pd.DataFrame:
    """依方案類型、通路組合與族群角色彙整達標率與違規統計。"""
    summary = (
        combos_df.groupby(["方案類型", "通路組合", "族群角色"], as_index=False)
        .agg(
            總組合數=("營養全達標", "count"),
            全達標數=("營養全達標", "sum"),
            全達標率=("營養全達標", "mean"),
            預算100內達標數=("預算100內全達標", "sum"),
            預算120內達標數=("預算120內全達標", "sum"),
            預算150內達標數=("預算150內全達標", "sum"),
            熱量超標數=("熱量達標", lambda s: (~s).sum()),
            蛋白質不足數=("蛋白質達標", lambda s: (~s).sum()),
            碳水超標數=("碳水達標", lambda s: (~s).sum()),
            脂肪超標數=("脂肪達標", lambda s: (~s).sum()),
        )
    )
    summary["全達標率_百分比"] = (summary["全達標率"] * 100).round(2)
    return summary


def main():
    base_dir = Path(".")
    out_dir = base_dir / "data" / "processed"
    out_dir.mkdir(parents=True, exist_ok=True)

    menu, guide = load_and_validate_data(
        base_dir / "data" / "menu_mcd.csv",
        base_dir / "data" / "menu_711.csv",
        base_dir / "data" / "guideline.csv",
    )

    combos_df = evaluate_combos(menu, guide)
    summary_df = summarize_results(combos_df)

    combos_out = out_dir / "combo_evaluation_all.csv"
    summary_out = out_dir / "summary_by_route_role.csv"

    combos_df.to_csv(combos_out, index=False, encoding="utf-8-sig")
    summary_df.to_csv(summary_out, index=False, encoding="utf-8-sig")

    print("資料處理與配餐組合評估完成！")
    print(f"- 組合明細檔：{combos_out}（共 {len(combos_df)} 筆）")
    print(f"- 分組摘要檔：{summary_out}（共 {len(summary_df)} 筆）")


if __name__ == "__main__":
    main()
