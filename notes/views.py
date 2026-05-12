"""View functions for the sticky notes application.

These views implement the four CRUD use cases:
    * ``note_list``    – list every note (Read all)
    * ``note_detail``  – read a single note (Read one)
    * ``note_create``  – Create a new note
    * ``note_update``  – Update an existing note
    * ``note_delete``  – Delete a note after confirmation
"""

from django.shortcuts import get_object_or_404, redirect, render

from .forms import NoteForm
from .models import Note


def note_list(request):
    """Render the page that lists every sticky note.

    All notes are fetched from the database and passed to the template.
    The default ordering on ``Note.Meta`` puts the newest notes first.
    """
    # Pull every note from the database.
    notes = Note.objects.all()

    # Build the template context.
    context = {
        "notes": notes,
        "page_title": "All Sticky Notes",
    }
    return render(request, "notes/note_list.html", context)


def note_detail(request, pk):
    """Render a single sticky note identified by its primary key.

    A 404 is returned if no note with that ``pk`` exists, which keeps the
    URL handlers safe from invalid IDs.
    """
    # ``get_object_or_404`` raises Http404 when the note does not exist.
    note = get_object_or_404(Note, pk=pk)
    return render(request, "notes/note_detail.html", {"note": note})


def note_create(request):
    """Handle creation of a new sticky note.

    On GET an empty form is shown. On POST the submitted data is
    validated; if valid, a new ``Note`` row is saved and the user is
    redirected to the list page. Otherwise the form is re-rendered with
    error messages.
    """
    if request.method == "POST":
        # Bind submitted data to the form for validation.
        form = NoteForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("note_list")
    else:
        # GET request: show an empty form.
        form = NoteForm()

    return render(request, "notes/note_form.html", {"form": form})


def note_update(request, pk):
    """Handle editing of an existing sticky note.

    The same template is reused for create and update; passing
    ``instance=note`` to the form pre-fills the fields with the current
    values and tells the form to update that row on save.
    """
    # Fetch the existing note (404 if missing).
    note = get_object_or_404(Note, pk=pk)

    if request.method == "POST":
        # Bind both the POST data and the existing instance.
        form = NoteForm(request.POST, instance=note)
        if form.is_valid():
            form.save()
            # On success send the user to the detail page for that note.
            return redirect("note_detail", pk=note.pk)
    else:
        # GET request: pre-fill the form with current values.
        form = NoteForm(instance=note)

    return render(request, "notes/note_form.html", {"form": form, "note": note})


def note_delete(request, pk):
    """Handle deletion of a sticky note.

    GET requests render a confirmation page. POST actually deletes the
    record and redirects to the list view. This two-step pattern guards
    against accidental deletion via crawlers / link prefetchers.
    """
    note = get_object_or_404(Note, pk=pk)

    if request.method == "POST":
        # User confirmed: delete and go back to the list.
        note.delete()
        return redirect("note_list")

    # GET: show the confirmation page first.
    return render(request, "notes/note_confirm_delete.html", {"note": note})
