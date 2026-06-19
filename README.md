# Music App

A Django-based music management application for maintaining artists, albums, songs, and genres from a simple server-rendered interface.

## Overview

This project uses a single Django project (`config`) with four installed apps:

- `artist`
- `album`
- `songs`
- `genre`

The app renders HTML templates with Django views and uses PostgreSQL as the configured database backend. The home page is a dashboard that shows total counts for artists, albums, songs, and genres.

## Implemented Features

### Dashboard

- Root route (`/`) shows summary counts for:
  - artists
  - albums
  - songs
  - genres
- Quick links are available for each management screen.

### Artist Management

- Add artist records
- View all artists in a table
- Edit existing artists
- Delete artists
- Assign multiple genres to an artist
- Optional artist photo field exists in the model

### Album Management

- Add album records
- View all albums in a table
- Optional cover image field exists in the model
- Release date is stored for each album

### Song Management

- Add song records
- View all songs in a table
- Associate a song with:
  - one album
  - one or more artists
  - one or more genres
- Optional audio file field exists in the model
- Play count field exists in the model

### Genre Management

- Add genre records
- View all genres in a table

## Tech Stack

- Python 3.9 virtual environment in `myenv`
- Django 4.2.30
- PostgreSQL
- Pillow
- psycopg2-binary
- Django templates with inline CSS

## Project Structure

```text
musicApp/
├── config/              # Django project settings, root URLs, WSGI/ASGI
├── artist/              # Artist app
├── album/               # Album app
├── songs/               # Song app
├── genre/               # Genre app
├── templates/           # Shared base, header, footer templates
├── manage.py
├── db.sqlite3           # Present in repo, but not used by current settings
└── README.md
```

## Data Model Summary

### Artist

- `artist_id`
- `artist_name`
- `bio`
- `photo`
- `genres` many-to-many with `Genre`

### Album

- `album_id`
- `album_name`
- `cover_image`
- `release_date`

### Songs

- `song_id`
- `song_name`
- `duration`
- `audio_file`
- `album` foreign key to `Album`
- `artist` many-to-many with `Artist`
- `genre` many-to-many with `Genre`
- `play_count`

### Genre

- `genre_id`
- `name`
- `description`

## URL Map

### Root and Admin

- `/` -> dashboard
- `/dashboard/` -> dashboard
- `/admin/` -> Django admin

### App Routes

- `/artist/`
- `/artist/edit/<artist_id>/`
- `/artist/delete/<artist_id>/`
- `/album/`
- `/song/`
- `/genre/`

## Local Setup

### 1. Create or use PostgreSQL database

The current Django settings are hardcoded to:

```python
NAME = "musicAppdb"
USER = "postgres"
PASSWORD = "root"
HOST = "127.0.0.1"
PORT = "5432"
```

Create that database in PostgreSQL or update [`config/settings.py`](/Users/abhamandwale/Documents/my_project/musicApp/config/settings.py) for your environment.

### 2. Activate the virtual environment

```bash
source myenv/bin/activate
```

### 3. Install dependencies if needed

If you are not using the checked-in virtual environment, install the packages used by the code:

```bash
pip install Django==4.2.30 Pillow psycopg2-binary
```

### 4. Apply migrations

```bash
python manage.py migrate
```

### 5. Run the development server

```bash
python manage.py runserver
```

Then open:

```text
http://127.0.0.1:8000/
```

## Template Layout

The UI uses a shared base template with:

- top navigation in [`templates/header.html`](/Users/abhamandwale/Documents/my_project/musicApp/templates/header.html)
- two-column content layout in [`templates/base.html`](/Users/abhamandwale/Documents/my_project/musicApp/templates/base.html)
- footer in [`templates/footer.html`](/Users/abhamandwale/Documents/my_project/musicApp/templates/footer.html)

Most pages follow the same pattern:

- left side: list/table of existing records
- right side: form for creating or editing records

## Current Limitations

These points reflect the current codebase as it exists now:

- Playlist navigation is shown in the header, but no `playlist` app or route is implemented.
- Only the artist module currently has working edit and delete routes.
- Album, song, and genre tables show Edit/Delete links, but those links are placeholders.
- Django admin is enabled, but the app models are not registered in the admin files yet.
- File fields exist for artist photos, album covers, and song audio, but media serving configuration is not set in `settings.py` and `urls.py`.
- Album and song forms include file inputs, but the templates do not currently use `enctype="multipart/form-data"`.
- The album view assigns `album.artist`, but the current `Album` model no longer contains an `artist` field.
- There are no functional test cases yet; the test files only contain the default Django test stubs.

## Verification

The project passes Django's built-in system check:

```bash
python manage.py check
```

Result:

```text
System check identified no issues (0 silenced).
```
