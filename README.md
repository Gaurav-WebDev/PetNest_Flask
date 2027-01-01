# PetNest — Flask Web Development Starter

> A small Flask exercise using PetNest's frontend design to demonstrate dynamic routes, Jinja templates and static assets.

## Learning objectives

- Create Flask routes and render HTML templates.
- Pass a value from Python to a template.
- Reuse navigation and layout with Jinja template inheritance.
- Serve CSS, images and videos using Flask's static file URLs.

## Getting started

You need Python 3 and pip. Clone or download the repository and open a terminal at the project root.

```bash
python -m venv .venv
```

Activate the environment:

- Windows PowerShell: `.\.venv\Scripts\Activate.ps1`
- macOS/Linux: `source .venv/bin/activate`

Then install Flask and run the app:

```bash
python -m pip install Flask
python app.py
```

Open `http://127.0.0.1:5000`. The application enables debug mode for local learning; do not use that mode in production.

## Implemented routes

| Path | Template |
| --- | --- |
| `/` | `templates/index.html` — home page, example dynamic name |
| `/about` | `templates/about.html` — about page |

The Products and Contact templates are present, but their routes and navigation wiring are not implemented in `app.py`.

```
app.py        Flask application and routes
templates/    HTML pages and base layout
static/       Stylesheets and media assets
```

## Suggested exercises

- Add routes for Products and Contact and update the navigation links.
- Convert the remaining pages into shared Jinja layouts.
- Pass sample product data from Python into a template.
- Add form handling and validation with test data.

This is a learning scaffold, not an operational pet store. It does not provide a database, authentication, a shopping cart or payment processing.
