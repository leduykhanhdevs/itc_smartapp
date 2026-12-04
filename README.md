# ITC SmartApp

Dự án thực hành môn Django Nâng Cao.

## Thiết lập môi trường

```bash
source .venv/bin/activate
pip install -r requirements/base.txt
cp .env.example .env
python manage.py runserver
```

Mặc định `manage.py` dùng `config.settings.dev`. WSGI và ASGI dùng `config.settings.prod`.
