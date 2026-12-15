# Đóng góp cho GDrive_Turbo_Copy

Tạo nhánh riêng từ nhánh mặc định đã cập nhật. Ghi lại mã commit bằng `git rev-parse HEAD` và phiên bản công cụ để người khác chạy lại. Tách thay đổi theo từng lỗi và kèm ca thử tái hiện.

Dùng môi trường Python riêng. Kiểm thử bằng Drive giả lập. Giữ bản sao nhật ký trước khi thử khôi phục và không đưa thông tin OAuth vào kho.

## Kiểm tra từ thư mục gốc

```sh
python -m pip install -e ".[dev]"
python -m pytest -q
ruff check .
```

Trong đề nghị hợp nhất, ghi kết quả trước và sau, điều chưa kiểm chứng và nguồn của thư viện mới kèm giấy phép tương thích. Giữ nguyên các thông báo bản quyền. Khi cần hoàn tác, dùng `git revert <commit>` trên một nhánh mới và chạy lại các kiểm tra trên.

Đọc [hướng dẫn bảo mật](SECURITY.md) trước khi gửi dữ liệu chẩn đoán.
