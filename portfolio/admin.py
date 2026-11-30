from django.contrib import admin

from .models import Project
from .models import Project, Testimonial

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("title", "published")

@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ("customer_name", "published")
    list_filter = ("published",)