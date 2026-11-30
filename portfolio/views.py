from django.shortcuts import render

from .models import Project, Testimonial


def our_work(request):
    projects = Project.objects.filter(published=True).order_by("-id")
    pairs = []
    portraits = []
    landscapes = []

    for project in projects:
        if project.before_photo:
            pairs.append(project)
        elif project.after_photo.height > project.after_photo.width:
            portraits.append(project)
        else:
            landscapes.append(project)

    return render(request, "portfolio/our_work.html", {
        "pairs": pairs,
        "portraits": portraits,
        "landscapes": landscapes,
    })

def home(request):
    testimonials = Testimonial.objects.filter(published=True).order_by("-id")
    return render(request, "portfolio/home.html", {
        "testimonials": testimonials,
    })