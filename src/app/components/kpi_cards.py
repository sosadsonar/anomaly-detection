import streamlit as st
import random

def render_kpi_cards(filter_state):
    # Dummy logic to display different metrics based on inputs 
    # (replace with real metrics from metrics module)
    
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            label="👥 Tổng số thí sinh",
            value="1,012,345",
            delta="+5.2% so với năm trước"
        )
    
    with col2:
        # Anomaly score logic mock
        score = random.uniform(2.5, 12.0)
        st.metric(
            label="⚠️ Chỉ số Bất thường Toàn cục (AI Max)",
            value=f"{score:.1f}%",
            delta="Mức độ rủi ro: Cao" if score > 8 else "Rủi ro: Vừa",
            delta_color="inverse"
        )
    
    with col3:
        st.metric(
            label="🔥 Tỉnh/Vùng có Delta-Z cao nhất",
            value="Hà Giang",
            delta="Hệ số Z: +4.2 (Lệch cực phải)",
            delta_color="inverse"
        )
        
    with col4:
        st.metric(
            label="📉 Môn/Khối dị biệt nhất",
            value="Tổ hợp A01",
            delta="Lệch trái 1.5 điểm",
            delta_color="inverse"
        )
