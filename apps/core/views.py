from django.shortcuts import render

from apps.notices.models import Notice


def home(request):
    notices = Notice.objects.filter(is_published=True)[:5]
    return render(request, "core/home.html", {"notices": notices})
