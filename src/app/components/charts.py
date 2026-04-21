import streamlit as st
import numpy as np
import pandas as pd
import altair as alt

def render_core_charts(filter_state):
    col1, col2 = st.columns([2, 1])

    with col1:
        st.markdown("**📈 Phổ điểm toàn cảnh (KDE & Histogram)**")
        # Dummy chart utilizing altair just to have a visual
        data = pd.DataFrame({
            "Điểm số": np.random.normal(6.5, 1.5, 1000)
        })
        # Giới hạn min 0, max 10
        data["Điểm số"] = data["Điểm số"].clip(0, 10)
        
        hist = alt.Chart(data).mark_bar(opacity=0.6, color="#4c7bfb").encode(
            x=alt.X('Điểm số:Q', bin=alt.Bin(maxbins=40), title="Điểm"),
            y=alt.Y('count()', title="Số thí sinh")
        ).properties(
            height=350
        )
        
        st.altair_chart(hist, use_container_width=True)
        st.caption("Biểu đồ phổ điểm mô phỏng dựa trên cấu hình bộ lọc. Sẽ được thay thế bằng module KDE thực tế ở thư mục `src/visualization`.")

    with col2:
        st.markdown("**Boxplot & Thống kê Tứ phân vị**")
        
        box_data = pd.DataFrame({
            "Khu vực": ["Khu vực A", "Khu vực B", "Khu vực C"] * 100,
            "Điểm": np.concatenate([
                np.random.normal(5, 1.5, 100),
                np.random.normal(7, 1.0, 100),
                np.random.normal(6, 1.8, 100)
            ])
        })
        
        box = alt.Chart(box_data).mark_boxplot(extent='min-max', color="#e94e4e").encode(
            x='Khu vực:N',
            y='Điểm:Q'
        ).properties(
            height=350
        )
        
        st.altair_chart(box, use_container_width=True)
        st.caption("Biểu đồ râu (Boxplot) thể hiện giá trị ngoại biên (outliers) giữa các khu vực.")
