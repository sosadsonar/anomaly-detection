import streamlit as st
import datetime

def render_global_filters():
    # Filter state dictionary to return
    filter_state = {}

    # Define standard filter parameters
    all_years = list(range(2017, 2026)) # 2017 to 2025
    subjects = {
        "Môn Độc lập": ["Toán", "Ngữ Văn", "Vật Lý", "Hóa Học", "Sinh Học", "Lịch Sử", "Địa Lý", "GDCD", "Ngoại Ngữ"],
        "Bài thi Tổ hợp": ["KHTN (Lý, Hóa, Sinh)", "KHXH (Sử, Địa, GDCD)"],
        "Khối Xét Tuyển ĐH": ["A00", "A01", "B00", "C00", "D01"]
    }
    
    locations = {
        "Toàn quốc": ["Toàn quốc"],
        "Vùng kinh tế": ["Đồng bằng sông Hồng", "Trung du và miền núi phía Bắc", "Bắc Trung Bộ và Duyên hải miền Trung", "Tây Nguyên", "Đông Nam Bộ", "Đồng bằng sông Cửu Long"],
        "Tỉnh/Thành phố": ["Hà Nội", "TP HCM", "Hải Phòng", "Đà Nẵng", "Cần Thơ", "Các tỉnh khác..."] # Chỗ này sẽ load từ constants thật
    }

    # Container with custom CSS to look like a control bar
    with st.container(border=True):
        col1, col2, col3 = st.columns(3)

        # 1.1 Time Filter
        with col1:
            st.markdown("**📅 Thời gian (Năm học)**")
            use_range = st.toggle("Chọn theo giai đoạn liên tục", value=False)
            
            if use_range:
                # Range slider
                range_vals = st.slider("Từ năm - Đến năm", min_value=2017, max_value=2025, value=(2017, 2021))
                filter_state['years'] = list(range(range_vals[0], range_vals[1] + 1))
            else:
                # Multiselect for discrete years
                filter_state['years'] = st.multiselect("Chọn năm (Multi-select)", options=all_years, default=[2022], placeholder="Chọn một hoặc nhiều năm")

        # 1.2 Subject Filter
        with col2:
            st.markdown("**📚 Môn / Tổ hợp thi**")
            # Create a flat list with grouped UI logic (using standard multiselect in an easy-to-use way)
            st.write("Chọn nhóm Môn học/Tổ hợp:")
            
            subject_mode = st.selectbox("Phân loại:", options=list(subjects.keys()), label_visibility="collapsed")
            filter_state['subjects'] = st.multiselect(
                "Chọn môn chi tiết:", 
                options=subjects[subject_mode], 
                default=subjects[subject_mode][0],
                placeholder="Chọn môn thi...",
                label_visibility="collapsed"
            )

        # 1.3 Location Filter
        with col3:
            st.markdown("**📍 Khu vực Địa lý**")
            # Similar to Subject, hierarchical selection via standard inputs
            st.write("Cấp độ Khu vực:")
            
            loc_level = st.selectbox("Cấp độ", options=list(locations.keys()), label_visibility="collapsed")
            if loc_level == "Toàn quốc":
                filter_state['locations'] = ["Toàn quốc"]
                st.info("Đang hiển thị dữ liệu toàn quốc.")
            else:
                filter_state['locations'] = st.multiselect(
                    f"Chọn {loc_level}:",
                    options=locations[loc_level],
                    default=[locations[loc_level][0]],
                    placeholder=f"Vui lòng chọn {loc_level.lower()}...",
                    label_visibility="collapsed"
                )
    
    return filter_state
