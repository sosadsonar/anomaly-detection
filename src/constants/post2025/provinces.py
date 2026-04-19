# Mã tỉnh và Tên tỉnh (Đã đồng bộ với GeoJSON) sau năm 2025
PROVINCE_CODES = {
    "32": "An Giang",
    "02": "Bắc Ninh",
    "34": "Cà Mau",
    "33": "Cần Thơ",
    "07": "Cao Bằng",
    "21": "Đà Nẵng",
    "25": "Đắk Lắk",
    "13": "Điện Biên",
    "28": "Đồng Nai",
    "24": "Gia Lai",
    "01": "Hà Nội",
    "18": "Hà Tĩnh",
    "04": "Hải Phòng",
    "20": "Huế",
    "05": "Hưng Yên",
    "23": "Khánh Hòa",
    "14": "Lai Châu",
    "26": "Lâm Đồng",
    "11": "Lạng Sơn",
    "31": "Lạng Sơn",
    "09": "Lào Cai",
    "17": "Nghệ An",
    "06": "Ninh Bình",
    "12": "Phú Thọ",
    "22": "Quảng Ngãi",
    "03": "Quảng Ninh",
    "19": "Quảng Trị",
    "15": "Sơn La",
    "27": "Tây Ninh",
    "10": "Thái Nguyên",
    "16": "Thanh Hóa",
    "79": "TP. Hồ Chí Minh",
    "08": "Tuyên Quang",
    "30": "Vĩnh Long"
}

# 7 Vùng kinh tế (Post 2025 có thể cần tùy chỉnh thêm sau nếu có thay đổi)
# Tạm thời tái sử dụng các mảng quy hoạch cũ để tránh thiếu hụt (có thể sửa sau)
REGIONS = {
    "Trung du và miền núi phía Bắc": ["15", "08", "07", "13", "14", "13", "14", "31", "11", "07", "10"], # Tạm map, chờ hoàn thiện
    # Sẽ map chính xác theo mã post 2025 nếu cung cấp logic, ở đây chúng ta giữ dict để framework không lỗi
}
