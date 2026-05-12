"""URL routing for the notes app.

Each URL pattern is given a ``name`` so views and templates can build
links via ``reverse()`` / ``{% url %}`` without hard-coding paths.
"""

from django.urls import path

from .views import note_create, note_delete, note_detail, note_list, note_update

urlpatterns = [
    # GET / – list every note (home page).
    path("", note_list, name="note_list"),

    # GET /note/<pk>/ – read a single note.
    path("note/<int:pk>/", note_detail, name="note_detail"),

    # GET / POST /note/new/ – create a new note.
    path("note/new/", note_create, name="note_create"),

    # GET / POST /note/<pk>/edit/ – update an existing note.
    path("note/<int:pk>/edit/", note_update, name="note_update"),

    # GET / POST /note/<pk>/delete/ – delete an existing note.
    path("note/<int:pk>/delete/", note_delete, name="note_delete"),
]
