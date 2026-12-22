"""啟動: streamlit run app.py"""
from pathlib import Path
import pandas as pd, streamlit as st
d = pd.read_excel(Path(__file__).parent/'data'/'combo_evaluation_all.xlsx')
st.title('超商與速食午餐組合查詢')
role = st.selectbox('族群角色', d['族群角色'].unique())
budget = st.slider('預算（元）', 50, int(d['總價格'].max()), 120)
r = d[(d['族群角色'] == role) & (d['總價格'] <= budget) & d['營養全達標']]
if r.empty:
    st.warning('此條件下沒有全達標組合')
else:
    st.dataframe(r.sort_values('總價格')[['組合名稱','總價格','總熱量','總蛋白質','總澱粉','總脂肪']], hide_index=True)
st.caption('僅供選擇輔助，非醫療建議。')
