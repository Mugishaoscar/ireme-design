from django.contrib import messages
from django.shortcuts import redirect, render

from .forms import QuoteRequestForm
from .models import Project, QuoteRequest, Testimonial


def home(request):
    testimonials = Testimonial.objects.filter(published=True).order_by("-id")
    recent_projects = Project.objects.filter(published=True).order_by("-id")[:3]
    return render(request, "portfolio/home.html", {
        "testimonials": testimonials,
        "recent_projects": recent_projects,
    })


def services(request):
    return render(request, "portfolio/services.html")


def our_work(request):
    projects = Project.objects.filter(published=True).order_by("-id")
    pairs = []
    portraits = []
    landscapes = []

    for project in projects:
        if project.before_photo:
            pairs.append(project)
        elif project.is_portrait:
            portraits.append(project)
        else:
            landscapes.append(project)

    return render(request, "portfolio/our_work.html", {
        "pairs": pairs,
        "portraits": portraits,
        "landscapes": landscapes,
    })


def contact(request):
    if request.method == "POST":
        form = QuoteRequestForm(request.POST)
        if form.is_valid():
            quote = form.save()
            messages.success(
                request,
                f"Thank you, {quote.name}. We received your request and will contact you soon.",
            )
            return redirect("contact")
    else:
        service = request.GET.get("service", "")
        valid_services = dict(QuoteRequest.SERVICE_CHOICES)
        initial = {"service": service} if service in valid_services else None
        form = QuoteRequestForm(initial=initial)

    return render(request, "portfolio/contact.html", {"form": form})
