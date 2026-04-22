import streamlit as st
import pandas as pd
from visualization.histogram import render_histogram

df = pd.read_parquet()

st.set_page_config(page_title="Phân tích điểm thi", layout="wide")

# Giả sử bạn đã load dữ liệu vào biến df
# df = pd.read_parquet('path_to_data.parquet')

st.title("Phân tích Phổ điểm Thi Quốc gia")

# Sidebar tùy chỉnh
subject = st.selectbox("Chọn môn thi", ["Toan", "NguVan", "NgoaiNgu", "VatLy", "HoaHoc", "SinhHoc"])
bins_count = st.slider("Số lượng bins", 10, 100, 50)
kde_option = st.checkbox("Hiển thị đường KDE (đường cong tự nhiên)", value=True)

if 'df' in locals() or 'df' in globals():
    render_histogram(
        df, 
        column_name=subject, 
        title=subject, 
        bins=bins_count, 
        show_kde=kde_option
    )
else:
    st.info("Vui lòng tải dữ liệu lên để bắt đầu phân tích.")