# Doctello_Flask_Project

A small Flask website.

## Quick local run

1. Create and activate a Python virtualenv

```bash
python -m venv .venv
# Windows
.\.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate
```

2. Install dependencies

```bash
pip install -r requirements.txt
```

3. Run locally

```bash
python app.py
# or for production-like server
gunicorn app:app
```

Visit http://127.0.0.1:5000/

## Prepare & push to GitHub

1. Initialize git and commit

```bash
git init
git add .
git commit -m "Initial commit"
```

2. Create a repository on GitHub, then add remote and push

```bash
# replace <your-repo-url> with the HTTPS remote shown by GitHub
git remote add origin <your-repo-url>
git branch -M main
git push -u origin main
```

## Deploy options

- Heroku / Render: this project includes a `Procfile` and `requirements.txt`. On Heroku, create an app and push the repository. Heroku will use `gunicorn` to serve the `app` WSGI app.

- GitHub Pages is not suitable (static only). Use Render, Heroku, or a VPS.

## Notes

- Edit `app.py` to set production configs (secret keys, debug=False) before deploying.
- Add the `static/fonts/` glyphicons if you need Bootstrap icons, or use a CDN.
