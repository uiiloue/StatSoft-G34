"""用法: python check.py [合併結果.xlsx]  由原始菜單獨立重算並核對；不符即以代碼 1 結束"""
import sys,pandas as pd
from pathlib import Path
D=Path(__file__).parent.parent/'data'
d=pd.read_excel(sys.argv[1] if len(sys.argv)>1 else D/'combo_evaluation_all.xlsx')
rd=lambda f:pd.read_csv(D/f,encoding='utf-8-sig')
menu=pd.concat([rd('menu_711.csv').assign(s='7-11'),rd('menu_mcd.csv').assign(s='麥當勞')])
if menu.duplicated(['s','餐點名稱']).any(): sys.exit('停止：菜單有重複鍵')
bad_store=sum((~d[c].isin(['7-11','麥當勞'])).sum() for c in ['主食通路','副餐通路'])
if bad_store: sys.exit(f'停止：{bad_store} 個通路欄位值異常（可能被 Excel 轉成日期）')
k=menu.set_index(['s','餐點名稱']); g=rd('guideline.csv').set_index('族群角色'); err=0
for r in d.itertuples():
    t=k.loc[(r.主食通路,r.主食)]; u=k.loc[(r.副餐通路,r.副餐)]
    v={c:t[c]+u[c] for c in ['價格','熱量','蛋白質','澱粉','脂肪']}; L=g.loc[r.族群角色].values
    ok=v['熱量']<=L[0] and v['蛋白質']>=L[1] and v['澱粉']<=L[2] and v['脂肪']<=L[3]
    err+=any(v[a]!=getattr(r,'總'+a) for a in v) or ok!=r.營養全達標
print(f'列數 {len(d)}，不符 {err}，全達標 {d.營養全達標.sum()}'); sys.exit(int(err>0))
