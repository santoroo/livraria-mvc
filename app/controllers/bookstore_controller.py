from flask import Blueprint, render_template
from app.models.bookstore import Bookstore
from app.models.book import BookRepository

bp = Blueprint('bookstore', __name__)
book_repo = BookRepository()


@bp.route('/')
def index():
    all_books = book_repo.get_all()
    featured = all_books[:4]
    return render_template('index.html', featured=featured)


@bp.route('/info')
def info():
    store = Bookstore.get_info()
    return render_template('bookstore/info.html', store=store)
