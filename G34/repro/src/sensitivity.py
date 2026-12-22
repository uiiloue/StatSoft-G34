"""在專案根目錄執行: python src/sensitivity.py  門檻放寬/收緊 10% 的敏感度分析"""
import pandas as pd
from pathlib import Path
from scipy.stats import fisher_exact
d = pd.read_excel('data/combo_evaluation_all.xlsx')
g = pd.read_csv('data/guideline.csv', encoding='utf-8-sig').set_index('族群角色')
L = g.loc[d['族群角色']].values
rows = []
for name, up, low in [('收緊10%', .9, 1.1), ('原門檻', 1, 1), ('放寬10%', 1.1, .9)]:
    e = 1e-9
    ok = ((d['總熱量'] <= L[:,0]*up+e) & (d['總蛋白質'] >= L[:,1]*low-e)
          & (d['總澱粉'] <= L[:,2]*up+e) & (d['總脂肪'] <= L[:,3]*up+e))
    s = d['方案類型'] == '同通路基準'
    a, b, n, m = ok[s].sum(), ok[~s].sum(), s.sum(), (~s).sum()
    rows.append([name, f'{ok.sum()}/{len(d)}', f'{a}/{n}', f'{b}/{m}', f'{fisher_exact([[a,n-a],[b,m-b]])[1]:.3f}'])
r = pd.DataFrame(rows, columns=['情境','全部達標','同通路','跨通路','Fisher p'])
Path('results').mkdir(exist_ok=True)
r.to_csv('results/sensitivity.csv', index=False, encoding='utf-8-sig')
print(r.to_string(index=False))
