"""Unit tests for the Sticky Notes application.

These tests exercise the core use cases of the app:
    * Note model (fields, defaults, ordering, string representation)
    * NoteForm (validation rules)
    * URL patterns (correct view resolution)
    * Views (list / detail / create / update / delete)

Run with:
    python manage.py test notes
"""

from django.test import TestCase
from django.urls import resolve, reverse

from .forms import NoteForm
from .models import Note
from .views import (
    note_create,
    note_delete,
    note_detail,
    note_list,
    note_update,
)


# ---------------------------------------------------------------------------
# Model tests
# ---------------------------------------------------------------------------
class NoteModelTest(TestCase):
    """Tests for the Note model."""

    def setUp(self):
        self.note = Note.objects.create(
            title="Buy groceries",
            content="Milk, eggs, bread, coffee.",
        )

    def test_note_has_expected_title(self):
        self.assertEqual(self.note.title, "Buy groceries")

    def test_note_has_expected_content(self):
        self.assertEqual(self.note.content, "Milk, eggs, bread, coffee.")

    def test_string_representation_uses_title(self):
        self.assertEqual(str(self.note), "Buy groceries")

    def test_created_and_updated_timestamps_are_set(self):
        self.assertIsNotNone(self.note.created_at)
        self.assertIsNotNone(self.note.updated_at)

    def test_updated_at_changes_on_save(self):
        original_updated_at = self.note.updated_at
        self.note.title = "Buy groceries (updated)"
        self.note.save()
        self.note.refresh_from_db()
        self.assertGreaterEqual(self.note.updated_at, original_updated_at)

    def test_default_ordering_is_newest_first(self):
        Note.objects.all().delete()
        first = Note.objects.create(title="Older", content="...")
        second = Note.objects.create(title="Newer", content="...")
        ordered_titles = list(Note.objects.values_list("title", flat=True))
        self.assertEqual(ordered_titles, [second.title, first.title])


# ---------------------------------------------------------------------------
# Form tests
# ---------------------------------------------------------------------------
class NoteFormTest(TestCase):
    """Tests for the NoteForm."""

    def test_form_valid_with_title_and_content(self):
        form = NoteForm(data={"title": "Reminder", "content": "Pay bills"})
        self.assertTrue(form.is_valid())

    def test_form_invalid_without_title(self):
        form = NoteForm(data={"title": "", "content": "Some content"})
        self.assertFalse(form.is_valid())
        self.assertIn("title", form.errors)

    def test_form_invalid_without_content(self):
        form = NoteForm(data={"title": "A title", "content": ""})
        self.assertFalse(form.is_valid())
        self.assertIn("content", form.errors)

    def test_form_invalid_when_title_too_long(self):
        form = NoteForm(data={"title": "x" * 201, "content": "something"})
        self.assertFalse(form.is_valid())
        self.assertIn("title", form.errors)


# ---------------------------------------------------------------------------
# URL tests
# ---------------------------------------------------------------------------
class NoteUrlTest(TestCase):
    """Ensure each named URL resolves to the correct view function."""

    def test_note_list_url_resolves(self):
        self.assertEqual(resolve(reverse("note_list")).func, note_list)

    def test_note_detail_url_resolves(self):
        self.assertEqual(
            resolve(reverse("note_detail", args=[1])).func, note_detail
        )

    def test_note_create_url_resolves(self):
        self.assertEqual(resolve(reverse("note_create")).func, note_create)

    def test_note_update_url_resolves(self):
        self.assertEqual(
            resolve(reverse("note_update", args=[1])).func, note_update
        )

    def test_note_delete_url_resolves(self):
        self.assertEqual(
            resolve(reverse("note_delete", args=[1])).func, note_delete
        )


# ---------------------------------------------------------------------------
# View tests
# ---------------------------------------------------------------------------
class NoteListViewTest(TestCase):
    def setUp(self):
        self.note = Note.objects.create(
            title="First note",
            content="Remember to finish the sticky notes task.",
        )

    def test_list_view_returns_200(self):
        response = self.client.get(reverse("note_list"))
        self.assertEqual(response.status_code, 200)

    def test_list_view_uses_correct_template(self):
        response = self.client.get(reverse("note_list"))
        self.assertTemplateUsed(response, "notes/note_list.html")

    def test_list_view_displays_note_title(self):
        response = self.client.get(reverse("note_list"))
        self.assertContains(response, "First note")

    def test_list_view_shows_empty_message_when_no_notes(self):
        Note.objects.all().delete()
        response = self.client.get(reverse("note_list"))
        self.assertContains(response, "No sticky notes available yet.")


class NoteDetailViewTest(TestCase):
    def setUp(self):
        self.note = Note.objects.create(
            title="Detail note",
            content="Details of the note go here.",
        )

    def test_detail_view_returns_200_for_existing_note(self):
        response = self.client.get(
            reverse("note_detail", args=[self.note.pk])
        )
        self.assertEqual(response.status_code, 200)

    def test_detail_view_uses_correct_template(self):
        response = self.client.get(
            reverse("note_detail", args=[self.note.pk])
        )
        self.assertTemplateUsed(response, "notes/note_detail.html")

    def test_detail_view_shows_title_and_content(self):
        response = self.client.get(
            reverse("note_detail", args=[self.note.pk])
        )
        self.assertContains(response, self.note.title)
        self.assertContains(response, self.note.content)

    def test_detail_view_returns_404_for_missing_note(self):
        response = self.client.get(reverse("note_detail", args=[9999]))
        self.assertEqual(response.status_code, 404)


class NoteCreateViewTest(TestCase):
    def test_create_view_get_renders_form(self):
        response = self.client.get(reverse("note_create"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "notes/note_form.html")

    def test_create_view_post_creates_note_and_redirects(self):
        response = self.client.post(
            reverse("note_create"),
            data={"title": "Created note", "content": "Some content"},
        )
        self.assertRedirects(response, reverse("note_list"))
        self.assertTrue(Note.objects.filter(title="Created note").exists())

    def test_create_view_invalid_post_shows_errors_and_does_not_save(self):
        response = self.client.post(
            reverse("note_create"),
            data={"title": "", "content": ""},
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(Note.objects.count(), 0)


class NoteUpdateViewTest(TestCase):
    def setUp(self):
        self.note = Note.objects.create(
            title="Original title",
            content="Original content",
        )

    def test_update_view_get_prefills_form(self):
        response = self.client.get(
            reverse("note_update", args=[self.note.pk])
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Original title")

    def test_update_view_post_updates_note_and_redirects(self):
        response = self.client.post(
            reverse("note_update", args=[self.note.pk]),
            data={"title": "Updated title", "content": "Updated content"},
        )
        self.assertRedirects(
            response, reverse("note_detail", args=[self.note.pk])
        )
        self.note.refresh_from_db()
        self.assertEqual(self.note.title, "Updated title")
        self.assertEqual(self.note.content, "Updated content")

    def test_update_view_returns_404_for_missing_note(self):
        response = self.client.get(reverse("note_update", args=[9999]))
        self.assertEqual(response.status_code, 404)


class NoteDeleteViewTest(TestCase):
    def setUp(self):
        self.note = Note.objects.create(
            title="Doomed note",
            content="About to be deleted",
        )

    def test_delete_view_get_renders_confirmation_page(self):
        response = self.client.get(
            reverse("note_delete", args=[self.note.pk])
        )
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(
            response, "notes/note_confirm_delete.html"
        )
        self.assertContains(response, "Doomed note")

    def test_delete_view_post_deletes_note_and_redirects(self):
        response = self.client.post(
            reverse("note_delete", args=[self.note.pk])
        )
        self.assertRedirects(response, reverse("note_list"))
        self.assertFalse(Note.objects.filter(pk=self.note.pk).exists())

    def test_delete_view_returns_404_for_missing_note(self):
        response = self.client.post(reverse("note_delete", args=[9999]))
        self.assertEqual(response.status_code, 404)
