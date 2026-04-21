import streamlit as st
import pandas as pd
import numpy as np

def render_anomaly_lists(filter_state):
    col1, col2 = st.columns([1, 1.2])

    with col1:
        st.markdown("**1️⃣ Xếp hạng Khu vực Bất thường (Top 10)**")
        
        # MOCK Data for visualization purposes
        regions_data = pd.DataFrame({
            "Tỉnh/Khu vực": ["Hà Giang", "Sơn La", "Hòa Bình", "Lạng Sơn", "Nghệ An", "Thanh Hóa", "Hải Phòng", "Nam Định", "Hà Tĩnh", "Quảng Bình"],
            "Z-Score": [4.2, 3.8, 3.5, 2.9, 2.1, 1.8, 1.5, 1.2, 1.1, 1.0]
        })
        
        st.dataframe(
            regions_data,
            column_config={
                "Tỉnh/Khu vực": st.column_config.TextColumn("Tỉnh/Khu vực", width="medium"),
                "Z-Score": st.column_config.ProgressColumn(
                    "Độ lệch chuẩn (Z-Score)",
                    help="Độ lệch so với phần bộ chuẩn",
                    format="%.1f",
                    min_value=0,
                    max_value=5,
                ),
            },
            hide_index=True,
            use_container_width=True
        )

    with col2:
        st.markdown("**2️⃣ Hồ sơ thí sinh Cá biệt (Blacklist)**")
        
        # Determine current selected subject to show for mock display
        current_subject = "Toán"
        if filter_state and 'subjects' in filter_state and filter_state['subjects']:
            current_subject = filter_state['subjects'][0]
            
        candidate_data = pd.DataFrame({
            "Hạng Cảnh Báo": ["🔴 High", "🔴 High", "🟠 Medium", "🟠 Medium", "🟡 Low"],
            "SBD": ["05001234", "05009876", "12005432", "01004567", "03001122"],
            "Điểm cá biệt": [9.8, 9.5, 8.75, 9.2, 8.5],
            "Lý do dị biệt": [
                f"{current_subject} 9.8, KHTN 2.5",
                f"{current_subject} 9.5, Ngoại ngữ 1.2",
                "Điểm liệt văn, Toán cao",
                "Lệch pha phổ điểm trường",
                "Điểm khối A đột biến"
            ]
        })

        # Styling dataframe
        def color_alert(val):
            color = ''
            if 'High' in val: color = 'red'
            elif 'Medium' in val: color = 'orange'
            elif 'Low' in val: color = 'gold'
            return f'color: {color}; font-weight: bold'

        styled_candidates = candidate_data.style.map(color_alert, subset=['Hạng Cảnh Báo'])
        
        st.dataframe(
            styled_candidates,
            column_config={
                "Điểm cá biệt": st.column_config.NumberColumn(
                    f"Điểm {current_subject}",
                    format="%.2f"
                ),
                "Hạng Cảnh Báo": st.column_config.TextColumn("Cảnh báo")
            },
            hide_index=True,
            use_container_width=True
        )
