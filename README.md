# ITC SmartApp

Dự án thực hành môn Django Nâng Cao.

## Thiết lập môi trường

```bash
source .venv/bin/activate
pip install -r requirements/base.txt
cp .env.example .env
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Tạo database và user trong PostgreSQL (thay mật khẩu mẫu bằng mật khẩu riêng):

```sql
CREATE DATABASE itc_smartapp;
CREATE USER itc_user WITH PASSWORD 'your-local-password';
ALTER DATABASE itc_smartapp OWNER TO itc_user;
GRANT ALL PRIVILEGES ON DATABASE itc_smartapp TO itc_user;
```

Sửa các biến `DB_*` trong `.env` cho đúng host và cổng PostgreSQL trên máy. Mặc định `manage.py` dùng `config.settings.dev`; WSGI và ASGI dùng `config.settings.prod`.
