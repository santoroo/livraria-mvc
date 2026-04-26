from flask import Flask


def create_app():
    app = Flask(__name__, template_folder='templates', static_folder='../static')
    app.secret_key = 'livraria-mvc-secret'

    from app.controllers.bookstore_controller import bp as bookstore_bp
    from app.controllers.book_controller import bp as books_bp
    from app.controllers.reservation_controller import bp as reservations_bp

    app.register_blueprint(bookstore_bp)
    app.register_blueprint(books_bp)
    app.register_blueprint(reservations_bp)

    return app
