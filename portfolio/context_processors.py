from django.db import DatabaseError

from .models import BusinessInfo


def business(request):
    """Make the studio's contact details available in every template."""
    try:
        info = BusinessInfo.load()
    except DatabaseError:
        # The table may not exist yet before migrations run.
        info = BusinessInfo()
    return {"business": info}
