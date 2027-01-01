from datetime import datetime
from rsb import db, login_manager
from flask_login import UserMixin

@login_manager.user_loader
def load_user(user_id):
    return db.session.get(User, int(user_id))

# Book <---> genre
book_genre = db.Table(
    'book_genre',
    db.Column('book_id', db.Integer, db.ForeignKey('book.id'), primary_key=True),
    db.Column('genre_id', db.Integer, db.ForeignKey('genre.id'), primary_key=True)
    )
class User(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    fname = db.Column(db.String(25), nullable=False)
    lname = db.Column(db.String(25), nullable=False)
    username = db.Column(db.String(25),unique=True, nullable=False)
    email = db.Column(db.String(125),unique=True, nullable=False)
    image_file = db.Column(db.String(255), nullable=False, default='default.jpg')
    password = db.Column(db.String(255), nullable=False,)

    book_entries = db.relationship('UserBook', backref='user', lazy=True, cascade='all, delete-orphan')

    def __repr__(self):
        return f"User('{self.fname}', '{self.lname}', '{self.username}', '{self.email}', '{self.image_file}')"
    
class Book(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    author = db.Column(db.String(120), nullable=False, default='Unknown')
    book_type = db.Column(db.String(30), nullable=False, server_default='Unknown')
    cover_image = db.Column(db.String(255), nullable=False, default='default_cover.jpg')
    summary = db.Column(db.Text, nullable=True)
    date_added = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)

    genres = db.relationship('Genre', secondary=book_genre, back_populates='books', lazy=True)
    user_entries = db.relationship('UserBook', backref='book', lazy=True, cascade='all, delete-orphan')

    def __repr__(self):
        return f"Book('{self.title}', '{self.date_added}')"

class Genre(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), unique=True, nullable=False)
    slug = db.Column(db.String(32), unique=True, nullable=False)
    icon = db.Column(db.String(255), nullable=False, default='default_icon.jpg')

    books = db.relationship('Book', secondary=book_genre, back_populates='genres')

    def __repr__(self):
        return f"Genre('{self.name}')"
class UserBook(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    book_id = db.Column(db.Integer, db.ForeignKey('book.id'), nullable=False)
    status = db.Column(db.String(30), nullable=False, default='To Read')
    favourite = db.Column(db.Boolean, nullable=False, default=False)
    date_added = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    __table_args__ = (db.UniqueConstraint('user_id', 'book_id'), )

    def __repr__(self):
        return f"UserBook('{self.user_id}', '{self.book_id}', '{self.status}')"
