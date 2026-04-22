import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import streamlit as st

def render_histogram(df, column_name, title="Môn học", bins=50, show_kde=True):
    """
    Vẽ biểu đồ histogram phổ điểm phù hợp với giao diện Streamlit.
    
    Args:
        df (pd.DataFrame): DataFrame chứa dữ liệu điểm thi.
        column_name (str): Tên cột điểm cần vẽ (ví dụ: 'Toan', 'NguVan').
        title (str): Tiêu đề hiển thị trên biểu đồ.
        bins (int): Số lượng cột trong histogram.
        show_kde (bool): Có hiển thị đường cong ước lượng mật độ (KDE) hay không.
    """
    
    # Loại bỏ giá trị NaN để tính toán chính xác
    data = df[column_name].dropna()
    
    if data.empty:
        st.warning(f"Không có dữ liệu cho cột {column_name}")
        return

    # 1. Tính toán các thông số thống kê mô tả (dựa trên logic notebook)
    total_students = len(data)
    # Điểm liệt thường là <= 1.0 theo quy chế thi tại VN
    failing_students = len(data[data <= 1.0])
    mean_val = data.mean()
    std_val = data.std()
    var_val = data.var()
    skew_val = data.skew()
    kurt_val = data.kurt()

    # 2. Tạo Figure Matplotlib
    fig, ax = plt.subplots(figsize=(10, 6))
    
    sns.histplot(
        data, 
        bins=bins, 
        kde=show_kde, 
        color='skyblue', 
        edgecolor='black',
        ax=ax
    )
    
    ax.set_title(f'Phổ điểm {title}', fontsize=16)
    ax.set_xlabel('Mức điểm', fontsize=12)
    ax.set_ylabel('Số lượng thí sinh', fontsize=12)
    ax.grid(axis='y', alpha=0.3, linestyle='--')
    
    # 3. Hiển thị biểu đồ lên Streamlit
    st.pyplot(fig)

    # 4. Hiển thị bảng thống kê mô tả (Description)
    st.markdown(f"#### Thống kê mô tả: {title.upper()}")
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Tổng số thí sinh", f"{total_students:,}")
        st.metric("Điểm Trung bình", f"{mean_val:.3f}")
    with col2:
        st.metric("Số thí sinh điểm liệt (≤1.0)", f"{failing_students:,}")
        st.metric("Độ lệch chuẩn", f"{std_val:.3f}")
    with col3:
        st.metric("Độ xiên (Skewness)", f"{skew_val:.3f}")
        st.metric("Độ nhọn (Kurtosis)", f"{kurt_val:.3f}")

    with st.expander("Xem chi tiết các chỉ số khác"):
        st.write({
            "Phương sai (Variance)": round(var_val, 3),
            "Điểm cao nhất": data.max(),
            "Điểm thấp nhất": data.min(),
            "Trung vị (Median)": data.median()
        })