from django.db import migrations
from django.utils import timezone


def seed_sample_notices(apps, schema_editor):
    Notice = apps.get_model("notices", "Notice")
    samples = [
        (
            "Chào mừng đến với ITC SmartApp",
            "Đây là thông báo mẫu đầu tiên trên hệ thống.",
        ),
        (
            "Lịch thực hành Django",
            "Vui lòng kiểm tra lịch học và chuẩn bị môi trường lập trình trước buổi thực hành.",
        ),
        (
            "Bảo trì hệ thống",
            "Hệ thống sẽ được bảo trì ngắn vào cuối tuần này.",
        ),
    ]
    now = timezone.now()
    for title, content in samples:
        Notice.objects.get_or_create(
            title=title,
            defaults={"content": content, "is_published": True, "created_at": now},
        )


def remove_sample_notices(apps, schema_editor):
    Notice = apps.get_model("notices", "Notice")
    Notice.objects.filter(
        title__in=[
            "Chào mừng đến với ITC SmartApp",
            "Lịch thực hành Django",
            "Bảo trì hệ thống",
        ]
    ).delete()


class Migration(migrations.Migration):
    dependencies = [("notices", "0001_initial")]
    operations = [migrations.RunPython(seed_sample_notices, remove_sample_notices)]
