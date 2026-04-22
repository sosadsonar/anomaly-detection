# Hệ Thống Phát Hiện Bất Thường (Anomaly Detection)

Chào mừng bạn đến với tài liệu chính thức của dự án. Hệ thống này được thiết kế để nhận diện các điểm dữ liệu không bình thường, các hành vi đáng ngờ hoặc các sự cố kỹ thuật dựa trên dữ liệu đầu vào.

## 🚀 Tổng quan dự án
Dự án tập trung vào việc xây dựng các mô hình học máy (Machine Learning) để phân tích dữ liệu và đưa ra cảnh báo sớm. Hệ thống hỗ trợ xử lý cả dữ liệu dạng bảng (Tabular Data) và dữ liệu chuỗi thời gian (Time-series).

## ✨ Tính năng chính
- **Phát hiện thời gian thực:** Xử lý luồng dữ liệu và đưa ra phản hồi ngay lập tức.
- **Đa thuật toán:** Tích hợp các thuật toán như Isolation Forest, Local Outlier Factor (LOF) và Autoencoders.
- **Cảnh báo thông minh:** Tích hợp gửi thông báo qua Email hoặc Telegram khi phát hiện bất thường nghiêm trọng.
- **Báo cáo trực quan:** Xuất biểu đồ phân tích dưới dạng Dashboard.

## 🛠 Cài đặt nhanh
Để bắt đầu sử dụng, hãy cài đặt các thư viện cần thiết:

```bash
pip install -r requirements.txt
python main.py --mode monitor