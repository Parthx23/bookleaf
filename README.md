# Bookleaf

Bookleaf is a book discovery website built with Python, Flask, HTML, and CSS. It includes eight classic books that you can search by title or author, filter by genre, and open for a synopsis and links to read or preview, see reader reviews, and buy a copy.

## Run locally

From the project folder, run these commands with Python 3 installed.

```powershell
python -m pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5000 in your browser. Press `Ctrl+C` in the terminal to stop the server.

## How it works

- `app.py` defines the catalog and detail routes. The search form sends the query and genre to Flask, which filters the catalog before rendering the results.
- `books.py` contains the catalog and the external links for each book. Add a dictionary with a unique `slug` to include another book. The links open the provider's site directly, so they require an internet connection but no API key.
- `templates/` contains the Jinja HTML templates. The catalog and detail page share the same header, footer, and book cover markup.
- `public/static/` contains the stylesheet and hero image. Flask serves it locally and Vercel serves it from the public directory.
