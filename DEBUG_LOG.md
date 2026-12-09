# Lab 7: Bug hunt

Ghi nhận sáu lỗi thường gặp trong luồng Django và cách kiểm tra project hiện tại. Không để lại lỗi cố ý trong nhánh nộp bài.

| Triệu chứng | Nguyên nhân thường gặp | Cách sửa và trạng thái trong project |
| --- | --- | --- |
| `TemplateDoesNotExist` | Sai tên hoặc vị trí template trong `render()` | Dùng `core/home.html`, `notices/notice_list.html` và `notices/notice_detail.html`; các trang đã được kiểm tra bằng URL. |
| `NoReverseMatch` khi dựng menu | Thiếu `app_name` hoặc dùng sai tên URL | `apps.core.urls` và `apps.notices.urls` khai báo namespace; template gọi `{% url %}` theo namespace. |
| `No installed app with label 'notices'` | Thiếu app trong `INSTALLED_APPS` | `apps.core` và `apps.notices` được đăng ký trong `config/settings/base.py`. |
| `password authentication failed for user itc_user` | `DB_PASSWORD` trong `.env` khác với mật khẩu role PostgreSQL | Cập nhật `.env` với thông tin đúng; xác nhận bằng `migrate` và truy vấn PostgreSQL. `.env` bị Git bỏ qua. |
| `relation does not exist` | Chưa áp dụng migration | Chạy `python manage.py migrate`; migration Django và `notices_notice` đã được áp dụng. |
| Trang chi tiết trả 500 khi `pk` không tồn tại | Dùng `.get()` trực tiếp gây `DoesNotExist` | `notice_detail` dùng `get_object_or_404`; `/notices/999/` phải trả 404. |

Các lỗi được ghi dưới dạng tình huống bug-hunt và cách xử lý; mã nguồn hiện tại không giữ lại lỗi cố ý.
