"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path
from django.views.generic import TemplateView

from portfolio.views import our_work

urlpatterns = [
    path("", TemplateView.as_view(template_name="portfolio/home.html"), name="home"),
    path(
        "services/",
        TemplateView.as_view(template_name="portfolio/services.html"),
        name="services",
    ),
    path("our-work/", our_work, name="our_work"),
    path(
        "contact/",
        TemplateView.as_view(template_name="portfolio/contact.html"),
        name="contact",
    ),
    path("admin/", admin.site.urls),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)