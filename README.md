🟢 Mr Hop Thanos – Ứng dụng tìm kiếm từ khóa trong file TXT

Mr Hop Thanos là một ứng dụng desktop viết bằng Python + Tkinter, cho phép tìm kiếm nhanh các dòng chứa từ khóa trong file .txt lớn và xuất kết quả ra file output.txt, kèm theo thanh tiến trình trực quan.

✨ Tính năng chính

📂 Chọn file văn bản .txt đầu vào

🔍 Tìm kiếm từ khóa không phân biệt hoa/thường

📝 Xuất các dòng khớp từ khóa ra file output.txt

📊 Thanh tiến trình hiển thị quá trình xử lý

🚀 Xử lý file lớn bằng đa luồng (threading), không gây treo giao diện

📁 Mở nhanh thư mục chứa kết quả

🖥️ Giao diện

Giao diện dark mode, đơn giản, dễ sử dụng

Các nút chức năng rõ ràng: Browse, Find, Mở thư mục chứa kết quả

🛠️ Yêu cầu hệ thống

Python 3.7+

Hệ điều hành: Windows / macOS / Linux

Thư viện sử dụng (đều có sẵn trong Python):

tkinter

threading

os

sys

👉 Không cần cài thêm thư viện bên ngoài

▶️ Cách chạy chương trình
1. Clone hoặc tải source code
git clone https://github.com/your-username/mr-hop-thanos.git
cd mr-hop-thanos

2. Chạy chương trình
python main.py

📖 Hướng dẫn sử dụng

Nhấn Browse để chọn file .txt

Nhập từ khóa cần tìm

Nhấn Find

Chờ quá trình xử lý hoàn tất

File kết quả sẽ được tạo:

output.txt


Nhấn Mở thư mục chứa kết quả để xem file

📂 Cấu trúc hoạt động

Đọc toàn bộ file để đếm số dòng

Duyệt từng dòng và so khớp từ khóa

Cập nhật tiến trình theo % xử lý

Ghi các dòng khớp vào output.txt

⚠️ Lưu ý

File output.txt sẽ được ghi đè nếu đã tồn tại

Encoding đọc file: utf-8 (bỏ qua lỗi ký tự)

Từ khóa được tìm theo dạng substring

📌 Ý tưởng nâng cấp (gợi ý)

✅ Cho phép chọn thư mục xuất file

✅ Hỗ trợ regex

✅ Đếm số lần xuất hiện từ khóa

✅ Dark/Light mode

✅ Đóng gói .exe bằng PyInstaller
