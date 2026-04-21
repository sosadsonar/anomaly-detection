import streamlit as st

# Set page configuration first
st.set_page_config(
    page_title="Dashboard Phân tích Điểm thi Quốc gia",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="collapsed",
)

from components.filters import render_global_filters
from components.kpi_cards import render_kpi_cards
from components.charts import render_core_charts
from components.anomaly_lists import render_anomaly_lists

def run():
    st.title("🎓 Dashboard Phát hiện Bất thường Điểm thi THPT Quốc gia (2017-2025)")
    st.markdown("---")

    # 1. Global Filters (Top Bar)
    st.subheader("1. Lọc Dữ Liệu")
    filter_state = render_global_filters()
    st.empty() # Spacer

    # 2. KPI Cards (Top Cards)
    st.markdown("### Chỉ số Cảnh báo Toàn cục")
    render_kpi_cards(filter_state)
    st.empty()

    # 3. Core Charts (Center)
    st.markdown("### Phân tích Phổ điểm")
    render_core_charts(filter_state)
    st.empty()

    # 4. Anomaly Lists (Bottom Section)
    st.markdown("### Danh sách Dị biệt chi tiết")
    render_anomaly_lists(filter_state)

if __name__ == "__main__":
    run()
