"""URL configuration for the Ireme Design website."""
from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path

from portfolio import views

admin.site.site_header = "Ireme Design admin"
admin.site.site_title = "Ireme Design admin"
admin.site.index_title = "Manage your website"

urlpatterns = [
    path("", views.home, name="home"),
    path("services/", views.services, name="services"),
    path("our-work/", views.our_work, name="our_work"),
    path("contact/", views.contact, name="contact"),
    path("admin/", admin.site.urls),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
