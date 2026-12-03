# Ireme Design

Portfolio website for Ireme Design, a Rwandan studio offering photo editing,
photo printing and custom banners. Built with Django 5.2.

## Pages

| Page | URL | What it shows |
|---|---|---|
| Home | `/` | Welcome section, three services, recent work, client testimonials |
| Services | `/services/` | Details for each service and how ordering works |
| Our Work | `/our-work/` | Before/after pairs and finished photos, with a photo viewer and **View more** |
| Contact | `/contact/` | Quote request form plus WhatsApp, phone and email when set |
| Admin | `/admin/` | Owner area for managing everything above |

## Run it locally (Windows PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser   # first time only
python manage.py runserver
```

Open http://127.0.0.1:8000/ for the site and http://127.0.0.1:8000/admin/ for the admin.

Run the tests with:

```powershell
python manage.py test portfolio
```

## Managing the website (admin)

- **Projects** – upload an *after* photo (required) and, for edits, a *before* photo.
  Tick **Published** to show it on Our Work. Projects with both photos appear as
  before/after pairs; single photos are grouped into portrait and landscape rows.
- **Testimonials** – tick **Published** to add a review to the homepage carousel.
- **Quote requests** – every form sent from the Contact page. Tick **Handled** when done.
- **Business info** – phone, WhatsApp, email, location, opening hours and social links.
  Anything left empty stays hidden on the site.

## Project structure

```
config/                     settings and URLs
portfolio/models.py         Project, Testimonial, BusinessInfo, QuoteRequest
portfolio/views.py          page views and the quote form
portfolio/forms.py          quote request form and validation
portfolio/admin.py          admin screens
portfolio/templates/        page templates (base.html holds the header and footer)
portfolio/static/portfolio/ css/site.css, js/site.js and images
```

## Settings for a live server

Development defaults work without any setup. On a live server set these
environment variables:

| Variable | Example |
|---|---|
| `DJANGO_SECRET_KEY` | a long random string |
| `DJANGO_DEBUG` | `False` |
| `DJANGO_ALLOWED_HOSTS` | `iremedesign.rw,www.iremedesign.rw` |

Then run `python manage.py collectstatic`. The SQLite database and `media/`
uploads are for local development; a live server needs persistent storage for both.
