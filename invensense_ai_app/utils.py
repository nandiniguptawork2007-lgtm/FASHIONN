import streamlit as st
DEMO_EMAIL='demo@invensense.ai'; DEMO_PASSWORD='demo123'
st.set_page_config(page_title='InvenSense AI',layout='wide')
def inject_css():
    st.markdown("""<style>.stApp{background:#000;color:#F3F4F6}.metric-value{white-space:nowrap;overflow:visible;font-size:2rem;font-weight:800}.kpi-card{background:#111;border:1px solid #007BA7;border-radius:20px;padding:16px}[data-testid='stSidebar']{background:#000}</style>""",unsafe_allow_html=True)
def require_login(): pass
def sidebar():
    with st.sidebar: st.markdown('## InvenSense AI\nAI Powered Fashion Inventory Intelligence')
from data import load_inventory
def get_df(): return load_inventory()
def money(x): return f'₹{x:,.0f}'
def kpi(a,b,*args): st.markdown(f"<div class='kpi-card'><div>{a}</div><div class='metric-value'>{b}</div></div>",unsafe_allow_html=True)
def page_header(t,s,tag=''): st.title(t); st.caption(s)
def style_plot(fig,height=400): fig.update_layout(template='plotly_dark',height=height); return fig
