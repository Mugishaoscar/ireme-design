from django.shortcuts import render

from .models import Project


def our_work(request):
    projects = Project.objects.filter(published=True).order_by("-id")
    return render(request, "portfolio/our_work.html", {"projects": projects})