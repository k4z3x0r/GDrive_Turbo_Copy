# Đo chi phí tiếp tục sao chép

Ngày 17/12/2026, Windows, Python 3.13.17, mã `afd3488`. Dùng `FakeDriveClient` trong bộ kiểm thử, không dùng tài khoản hay mạng Google Drive. Một luồng xử lý 20 thư mục con, mỗi thư mục 10 tệp mẫu. Lần đầu có một tệp bị từ chối quyền. Sau khi bỏ lỗi mô phỏng, cả hai cách đều sao chép đúng một tệp còn thiếu.

| Cách tiếp tục | Lần gọi liệt kê | Thư mục bỏ qua | Trung vị 9 lần |
| --- | ---: | ---: | ---: |
| Quét lại | 44 | 0 | 3,2 ms |
| Bỏ qua thư mục đã xong | 6 | 19 | 0,8 ms |

Thời gian chỉ tính phần tiếp tục trong bộ nhớ. Không dùng kết quả này để suy ra tốc độ truyền dữ liệu qua mạng. Nếu nguồn có thể có tệp mới, hãy quét lại để tránh bỏ sót.

Chạy `python docs/benchmark_resume.py` từ thư mục dự án sau khi cài các phụ thuộc kiểm thử. Thông báo lỗi quyền được tạo có chủ đích khi chuẩn bị mỗi lượt đo.
