from django.db import models


class Project(models.Model):
    title = models.CharField(max_length=100)
    before_photo = models.ImageField(upload_to="portfolio/before/", blank=True)
    after_photo = models.ImageField(
        "After or main photo",
        upload_to="portfolio/after/",
    )
    published = models.BooleanField(default=False)

    def __str__(self):
        return self.title

    @property
    def is_portrait(self):
        """True when the main photo is taller than it is wide."""
        try:
            return self.after_photo.height > self.after_photo.width
        except (FileNotFoundError, ValueError, OSError):
            return False


class Testimonial(models.Model):
    customer_name = models.CharField(max_length=100)
    message = models.TextField(max_length=500)
    published = models.BooleanField(default=False)

    def __str__(self):
        return self.customer_name


class BusinessInfo(models.Model):
    """Contact details shown in the footer and on the Contact page.

    Only one row is used. Empty fields are hidden on the website.
    """

    phone = models.CharField(max_length=30, blank=True, help_text="e.g. +250 788 000 000")
    whatsapp = models.CharField(
        "WhatsApp number",
        max_length=30,
        blank=True,
        help_text="International format, e.g. 250788000000",
    )
    email = models.EmailField(blank=True)
    location = models.CharField(max_length=150, blank=True, help_text="e.g. Kigali, Nyarugenge")
    opening_hours = models.CharField(max_length=150, blank=True, help_text="e.g. Mon–Sat, 8:00–18:00")
    instagram = models.URLField(blank=True)
    facebook = models.URLField(blank=True)
    tiktok = models.URLField("TikTok", blank=True)
    x_twitter = models.URLField("X (Twitter)", blank=True)

    class Meta:
        verbose_name = "business info"
        verbose_name_plural = "business info"

    def __str__(self):
        return "Business info"

    @classmethod
    def load(cls):
        return cls.objects.first() or cls()

    @property
    def whatsapp_digits(self):
        return "".join(ch for ch in self.whatsapp if ch.isdigit())

    @property
    def phone_digits(self):
        return "".join(ch for ch in self.phone if ch.isdigit() or ch == "+")

    @property
    def social_links(self):
        links = [
            ("Instagram", self.instagram),
            ("Facebook", self.facebook),
            ("TikTok", self.tiktok),
            ("X", self.x_twitter),
        ]
        return [(name, url) for name, url in links if url]


class QuoteRequest(models.Model):
    SERVICE_CHOICES = [
        ("editing", "Photo editing"),
        ("printing", "Photo printing"),
        ("banner", "Custom banner"),
        ("other", "Something else"),
    ]

    name = models.CharField(max_length=100)
    phone = models.CharField("Phone or WhatsApp", max_length=30)
    email = models.EmailField(blank=True)
    service = models.CharField(max_length=20, choices=SERVICE_CHOICES)
    details = models.TextField(max_length=1500)
    needed_by = models.DateField("Needed by", null=True, blank=True)
    created_at = models.DateTimeField("Received", auto_now_add=True)
    handled = models.BooleanField(default=False)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.name} – {self.get_service_display()}"
