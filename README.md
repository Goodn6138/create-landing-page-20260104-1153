# Simple Flask Landing Page

This repository contains a minimal example of a Flask application that serves a static landing page.

## Files

- **app.py** – The Flask backend. It defines a single route (`/`) that renders the landing page using `render_template_string`.
- **index.html** – The same HTML used for the landing page. It can be served directly or used as a reference/template.
- **requirements.txt** – Lists the required Python packages (Flask).
- **README.md** – This documentation.

## How it works

`app.py` stores the HTML for the landing page in a multi‑line string (`HTML`). When a user visits the root URL (`/`), Flask calls the `home` view function, which returns the HTML via `render_template_string`. The page displays a centered heading, a short description, and a styled **Get Started** button.

## Running the project

```bash
# Clone the repository
git clone <repo-url>
cd <repo-directory>

# Create a virtual environment (optional but recommended)
python -m venv venv
source venv/bin/activate   # On Windows use `venv\Scripts\activate`

# Install dependencies
pip install -r requirements.txt

# Start the Flask development server
python app.py
```

Open your browser and navigate to `http://127.0.0.1:5000/` to see the landing page.

## Customisation

- Edit `index.html` or the `HTML` variable in `app.py` to change the content or styling.
- Add more routes in `app.py` if you want to expand the site.

---

Enjoy building with Flask!