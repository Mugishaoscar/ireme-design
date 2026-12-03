import shutil
import tempfile
from io import BytesIO

from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase, override_settings
from django.urls import reverse
from PIL import Image

from .models import BusinessInfo, Project, QuoteRequest, Testimonial

MEDIA_ROOT = tempfile.mkdtemp()


def make_image(name="photo.jpg", size=(40, 30)):
    buffer = BytesIO()
    Image.new("RGB", size, "purple").save(buffer, "JPEG")
    return SimpleUploadedFile(name, buffer.getvalue(), content_type="image/jpeg")


class PageTests(TestCase):
    def test_pages_load(self):
        for name in ["home", "services", "our_work", "contact"]:
            with self.subTest(page=name):
                response = self.client.get(reverse(name))
                self.assertEqual(response.status_code, 200)
                self.assertContains(response, "Ireme Design")

    def test_current_page_is_marked_in_navigation(self):
        response = self.client.get(reverse("services"))
        self.assertContains(response, f'href="{reverse("services")}" aria-current="page"')

    def test_our_work_empty_state(self):
        response = self.client.get(reverse("our_work"))
        self.assertContains(response, "New work is on the way")


class TestimonialTests(TestCase):
    def test_only_published_testimonials_show_on_home(self):
        Testimonial.objects.create(customer_name="Aline", message="Great prints", published=True)
        Testimonial.objects.create(customer_name="Hidden", message="Draft", published=False)

        response = self.client.get(reverse("home"))

        self.assertContains(response, "Great prints")
        self.assertNotContains(response, "Draft")

    def test_carousel_has_no_previous_or_next_buttons(self):
        Testimonial.objects.create(customer_name="Aline", message="Great prints", published=True)
        response = self.client.get(reverse("home"))
        self.assertNotContains(response, "review-previous")
        self.assertNotContains(response, "review-next")


@override_settings(MEDIA_ROOT=MEDIA_ROOT)
class ProjectTests(TestCase):
    @classmethod
    def tearDownClass(cls):
        super().tearDownClass()
        shutil.rmtree(MEDIA_ROOT, ignore_errors=True)

    def test_projects_are_grouped(self):
        Project.objects.create(
            title="Retouch", before_photo=make_image(), after_photo=make_image(), published=True
        )
        Project.objects.create(
            title="Tall", after_photo=make_image(size=(30, 40)), published=True
        )
        Project.objects.create(
            title="Wide", after_photo=make_image(size=(40, 30)), published=True
        )
        Project.objects.create(title="Secret", after_photo=make_image(), published=False)

        response = self.client.get(reverse("our_work"))

        self.assertEqual([p.title for p in response.context["pairs"]], ["Retouch"])
        self.assertEqual([p.title for p in response.context["portraits"]], ["Tall"])
        self.assertEqual([p.title for p in response.context["landscapes"]], ["Wide"])
        self.assertNotContains(response, "Secret")
        self.assertContains(response, "Before")
        self.assertContains(response, "After")

    def test_view_more_appears_after_six_photos(self):
        for number in range(7):
            Project.objects.create(
                title=f"Photo {number}", after_photo=make_image(size=(40, 30)), published=True
            )
        response = self.client.get(reverse("our_work"))
        self.assertContains(response, "View more")
        self.assertContains(response, "is-extra", count=1)


class ContactTests(TestCase):
    def valid_data(self, **overrides):
        data = {
            "name": "Aline",
            "phone": "+250 788 123 456",
            "email": "",
            "service": "banner",
            "needed_by": "",
            "details": "A graduation banner, 2m by 1m.",
        }
        data.update(overrides)
        return data

    def test_quote_request_is_saved(self):
        response = self.client.post(reverse("contact"), self.valid_data(), follow=True)

        self.assertEqual(QuoteRequest.objects.count(), 1)
        self.assertContains(response, "We received your request")

    def test_short_phone_number_is_rejected(self):
        response = self.client.post(reverse("contact"), self.valid_data(phone="123"))

        self.assertEqual(QuoteRequest.objects.count(), 0)
        self.assertContains(response, "at least 9 digits")

    def test_past_date_is_rejected(self):
        response = self.client.post(reverse("contact"), self.valid_data(needed_by="2020-01-01"))

        self.assertEqual(QuoteRequest.objects.count(), 0)
        self.assertContains(response, "today or a later date")

    def test_service_can_be_preselected(self):
        response = self.client.get(reverse("contact") + "?service=printing")
        self.assertEqual(response.context["form"].initial, {"service": "printing"})


class BusinessInfoTests(TestCase):
    def test_details_hidden_until_added(self):
        response = self.client.get(reverse("home"))
        self.assertNotContains(response, "wa.me")

    def test_details_show_in_footer(self):
        BusinessInfo.objects.create(
            whatsapp="+250 788 123 456",
            email="hello@example.com",
            instagram="https://instagram.com/example",
        )
        response = self.client.get(reverse("home"))
        self.assertContains(response, "https://wa.me/250788123456")
        self.assertContains(response, "hello@example.com")
        self.assertContains(response, "Instagram")


@override_settings(DEBUG=False, ALLOWED_HOSTS=["testserver"])
class NotFoundTests(TestCase):
    def test_custom_404_page(self):
        response = self.client.get("/no-such-page/")
        self.assertEqual(response.status_code, 404)
        self.assertContains(response, "couldn’t find that page", status_code=404)
