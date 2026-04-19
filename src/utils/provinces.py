def get_province_to_region_map(regions_dict: dict) -> dict:
    """
    Tạo mảng ánh xạ ngược từ Mã Tỉnh sang Tên Vùng Kinh Tế dựa trên từ điển REGIONS cung cấp.
    
    Args:
        regions_dict (dict): Dictionary có key là tên vùng và value là List các mã tỉnh.
        
    Returns:
        dict: Ánh xạ ngược ví dụ {"01": "Đồng bằng Bắc Bộ", ...}
    """
    province_to_region = {}
    for region, codes in regions_dict.items():
        for code in codes:
            province_to_region[code] = region
    return province_to_region
