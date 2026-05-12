"""Django admin registration for the notes app.

Registering :class:`~notes.models.Note` here lets a superuser create,
read, update, and delete notes from the built-in ``/admin/`` interface.
"""

from django.contrib import admin

from .models import Note


@admin.register(Note)
class NoteAdmin(admin.ModelAdmin):
    """Customisations applied to the Note model in the admin site."""

    # Columns shown on the change-list page.
    list_display = ("title", "created_at", "updated_at")

    # Fields that the admin search box queries against.
    search_fields = ("title", "content")
