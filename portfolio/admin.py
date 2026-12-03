from django.contrib import admin
from django.utils.html import format_html

from .models import BusinessInfo, Project, QuoteRequest, Testimonial


def thumbnail(image, size=64):
    if not image:
        return "—"
    return format_html(
        '<img src="{}" alt="" style="width:{}px;height:{}px;object-fit:cover;border-radius:4px">',
        image.url, size, size,
    )


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("preview", "title", "has_before_photo", "published")
    list_display_links = ("preview", "title")
    list_editable = ("published",)
    list_filter = ("published",)
    search_fields = ("title",)
    readonly_fields = ("before_preview", "after_preview")
    fields = ("title", "before_photo", "before_preview", "after_photo", "after_preview", "published")

    @admin.display(description="Photo")
    def preview(self, obj):
        return thumbnail(obj.after_photo)

    @admin.display(description="Before photo", boolean=True)
    def has_before_photo(self, obj):
        return bool(obj.before_photo)

    @admin.display(description="Current before photo")
    def before_preview(self, obj):
        return thumbnail(obj.before_photo, 160)

    @admin.display(description="Current after photo")
    def after_preview(self, obj):
        return thumbnail(obj.after_photo, 160)


@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ("customer_name", "short_message", "published")
    list_editable = ("published",)
    list_filter = ("published",)
    search_fields = ("customer_name", "message")

    @admin.display(description="Message")
    def short_message(self, obj):
        return obj.message if len(obj.message) <= 80 else obj.message[:77] + "…"


@admin.register(QuoteRequest)
class QuoteRequestAdmin(admin.ModelAdmin):
    list_display = ("name", "service", "phone", "needed_by", "created_at", "handled")
    list_editable = ("handled",)
    list_filter = ("handled", "service", "created_at")
    search_fields = ("name", "phone", "email", "details")
    readonly_fields = ("created_at",)
    date_hierarchy = "created_at"


@admin.register(BusinessInfo)
class BusinessInfoAdmin(admin.ModelAdmin):
    fieldsets = (
        ("Contact", {"fields": ("phone", "whatsapp", "email", "location", "opening_hours")}),
        ("Social media", {"fields": ("instagram", "facebook", "tiktok", "x_twitter")}),
    )

    def has_add_permission(self, request):
        # Only one set of business details is used by the website.
        return not BusinessInfo.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False
