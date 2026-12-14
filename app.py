from flask import Flask, abort, render_template, request

from books import BOOKS

app = Flask(__name__, static_folder="public/static", static_url_path="/static")
GENRES = sorted({book["genre"] for book in BOOKS})


@app.get("/")
def home():
    query = request.args.get("q", "").strip()
    genre = request.args.get("genre", "")
    if genre not in GENRES:
        genre = ""

    search = query.casefold()
    results = [
        book for book in BOOKS
        if (not genre or book["genre"] == genre)
        and (search in book["title"].casefold() or search in book["author"].casefold())
    ]
    return render_template(
        "index.html", books=results, genres=GENRES, query=query, genre=genre
    )


@app.get("/books/<slug>")
def book_detail(slug):
    book = next((book for book in BOOKS if book["slug"] == slug), None)
    if book is None:
        abort(404)
    return render_template("detail.html", book=book)


if __name__ == "__main__":
    app.run()
