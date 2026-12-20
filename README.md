# Educrest / Edunova

Bản lưu giao diện công khai từ https://educrest.framer.website/ gồm 37 trang trong sitemap. Nội dung hiển thị dùng tên Edunova.

Chạy bằng Python 3.10 trở lên với lệnh `python3 server.py` rồi mở http://localhost:8731/ . Có thể đổi cổng qua biến môi trường PORT. Máy chủ này dùng để xem thử. Khi triển khai, đặt public ở gốc tên miền và ánh xạ đường dẫn không có dấu / cuối tới index.html trong thư mục tương ứng.

HTML và CSS nằm trong public, JavaScript Framer đã biên dịch, ảnh và phông chữ nằm trong public/static. Khi chỉnh nội dung cần đồng bộ dữ liệu JavaScript vì Framer có thể dựng lại trang sau khi mở.

Bản lưu không bao gồm dự án Framer, CMS quản trị hoặc máy chủ nhận biểu mẫu. Chính sách CSP chặn gửi biểu mẫu và kết nối tới API ngoài. Liên kết ngoài và nội dung nhúng có thể cần mạng. Xác minh quyền phân phối mẫu, ảnh và phông chữ trước khi công bố.
