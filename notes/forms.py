"""Forms for the sticky notes application.

The application has a single form, ``NoteForm``, which is reused for
both the create and update views. Building a form straight off the
``Note`` model means Django generates the required HTML widgets and
validation rules automatically based on the model fields.
"""

from django import forms

from .models import Note


class NoteForm(forms.ModelForm):
    """Form used to create or edit a :class:`~notes.models.Note`.

    The ``Meta`` inner class wires the form to the ``Note`` model, lists
    the editable fields, and supplies custom widgets so the rendered
    HTML picks up the project's CSS classes and friendly placeholders.
    """

    class Meta:
        # Tie this ModelForm to the Note model.
        model = Note

        # Only the title and content are user-editable; ``created_at``
        # and ``updated_at`` are managed automatically by the model.
        fields = ["title", "content"]

        # Custom widgets so the rendered fields match the site's styling.
        widgets = {
            "title": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Enter note title",
                }
            ),
            "content": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "placeholder": "Write your note here...",
                    "rows": 6,
                }
            ),
        }
