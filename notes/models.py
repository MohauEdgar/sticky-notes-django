"""Database models for the sticky notes application.

The application stores user-authored sticky notes. Each note has a short
title and a longer body, plus automatic timestamps that record when the
note was first created and most recently changed.
"""

from django.db import models


class Note(models.Model):
    """A single sticky note stored in the database.

    Fields
    ------
    title : CharField
        Short headline shown on the list view (max 200 chars, required).
    content : TextField
        The body of the note. No length limit beyond what the database
        backend imposes.
    created_at : DateTimeField
        Set once when the row is first inserted (``auto_now_add``).
    updated_at : DateTimeField
        Refreshed every time the row is saved (``auto_now``).
    """

    # Short headline; rendered as the heading of each note card.
    title = models.CharField(max_length=200)

    # Full note body; rendered on the detail page.
    content = models.TextField()

    # Stamped once when the note is created.
    created_at = models.DateTimeField(auto_now_add=True)

    # Updated automatically whenever the note is saved.
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        # Newest notes appear first on the list page.
        ordering = ["-created_at"]

    def __str__(self):
        """Return the note's title for use in the admin and shell."""
        return self.title
