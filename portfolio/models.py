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