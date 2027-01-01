from rsb import app, db
from rsb.models import Genre, Book

genres_data = [
    ("Action", "action"),
    ("Adventure", "adventure"),
    ("Mystery", "mystery"),
    ("History", "history"),
    ("Sci-Fiction", "science-fiction"),
    ("Biography", "biography"),
    ("Religion", "religion"),
    ("Comedy", "comedy"),
    ("Horror", "horror"),
    ("Education", "education"),
    ("Drama", "drama"),
    ("Romance", "romance"),
    ("Supernatural", "supernatural"),
    ("Thriller", "thriller")
]

book_data = [
    ("C++ Programming Language", "Bjarne Stroustrup", "cpp.jpeg", "Textbook", ["education"]),
    ("52", "Geoff Johns", "52.webp", "Comic", ["adventure", "action"]),
    ("Choujin X", "Sui Ishida", "choujinx.jpg", "Manga", ["supernatural","drama", "action"]),
    ("The Hound of The Baskervilles", "Arthur Conan", "baskervilles.jpeg", "Novel", ["mystery","thriller"]),
    ("Long Walk to Freedom", "Nelson Mandela", "longWalktoFreedom.jpeg", "Non-fiction", ["biography", "history"]),
    ("Al-Wabil al-Sayyib", "Ibn Al-Qayyim", "wabilsayib.jpeg", "Non-fiction", ["religion"]),
    ("Dune", "Frank Herbert", "Dune.jpg", "Novel", ["science-fiction", "adventure"]),
    ("The Ravages of Time", "Chan Mou", "rot.jpg", "Manhua", ["history", "action", "drama"]),
    ("Batman: Under The Red Hood", "Judd Winick", "UnderTheRedHood.jpeg", "Comic", ["action", "thriller"]),
    ("Norwegian Wood", "Haruki Murakami", "wood.webp", "Novel", ["romance", "drama"])
]

with app.app_context():
    # genre data
    for name, slug in genres_data:
        genre = Genre.query.filter_by(slug=slug).first()

        if genre is None:
            genre = Genre(name=name, slug=slug)
            db.session.add(genre)

    db.session.commit()

    for title, author, cover, book_type, genre_slugs in book_data:
        book = Book.query.filter_by(title=title, author=author).first()

        if book is None:
            book = Book(title=title, author=author, cover_image=cover, book_type=book_type)
            db.session.add(book)

        for slug in genre_slugs:
            genre = Genre.query.filter_by(slug=slug).first()

            if genre is not None and genre not in book.genres:
                book.genres.append(genre)
    db.session.commit()