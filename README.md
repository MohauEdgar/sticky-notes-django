# Sticky Notes Application - Practical Task 1 and Part 2

## Overview
This is a Django CRUD application for creating, viewing, updating, and deleting sticky notes.

## Features
- Create sticky notes
- View all sticky notes
- View note details
- Edit existing notes
- Delete notes with confirmation
- Styled with CSS
- Static files configured
- Admin registration included
- Comprehensive automated test suite covering models, forms, URLs, and views (32 tests)

## Project structure
- `sticky_notes/` - Django project configuration
- `notes/` - Django app for sticky note functionality
- `diagrams/` - required UML/design diagrams
- `research_answers.md` - Part 2 research answers

## Setup instructions
1. Create and activate a virtual environment.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run migrations:
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```
4. Collect static files:
   ```bash
   python manage.py collectstatic --noinput
   ```
5. Start the server:
   ```bash
   python manage.py runserver
   ```
6. Run the tests:
   ```bash
   python manage.py test
   ```
   To run only the notes app tests with verbose output:
   ```bash
   python manage.py test notes -v 2
   ```

## Test coverage
The `notes/tests.py` file contains 32 unit tests organised by component:
- **NoteModelTest** – field defaults, timestamps, ordering, `__str__`
- **NoteFormTest** – form validation (required fields, max length)
- **NoteUrlTest** – URL pattern resolution to the correct view
- **NoteListViewTest / NoteDetailViewTest / NoteCreateViewTest /
  NoteUpdateViewTest / NoteDeleteViewTest** – HTTP responses, templates,
  CRUD behaviour, and 404 handling for missing notes

## Optional admin setup
```bash
python manage.py createsuperuser
```

## Part 2 deliverables included
- Sticky Notes CRUD Django application
- Use case, class, and sequence diagrams
- Research answers on HTTP state management and migrating Django to MariaDB

## Submission note
Do not submit the `venv` folder.
