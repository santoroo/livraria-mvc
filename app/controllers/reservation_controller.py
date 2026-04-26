from flask import Blueprint, render_template, request, redirect, url_for, abort, flash
from app.models.book import BookRepository
from app.models.reservation import ReservationRepository

bp = Blueprint('reservations', __name__, url_prefix='/reservations')
book_repo = BookRepository()
reservation_repo = ReservationRepository()


@bp.route('/new/<book_id>')
def new(book_id):
    book = book_repo.get_by_id(book_id)
    if not book:
        abort(404)
    return render_template('reservations/new.html', book=book)


@bp.route('/', methods=['POST'])
def create():
    book_id = request.form.get('book_id')
    customer_name = request.form.get('customer_name', '').strip()
    customer_email = request.form.get('customer_email', '').strip()

    book = book_repo.get_by_id(book_id)
    if not book:
        abort(404)

    if not customer_name or not customer_email:
        flash('Por favor, preencha todos os campos.', 'error')
        return redirect(url_for('reservations.new', book_id=book_id))

    if book.available_copies <= 0:
        flash('Não há exemplares disponíveis para reserva.', 'error')
        return redirect(url_for('books.detail', book_id=book_id))

    success = book_repo.decrement_copies(book_id)
    if not success:
        flash('Não foi possível concluir a reserva.', 'error')
        return redirect(url_for('books.detail', book_id=book_id))

    reservation = reservation_repo.create(book_id, book.title, customer_name, customer_email)
    return redirect(url_for('reservations.confirmation', reservation_id=reservation.id))


@bp.route('/<reservation_id>')
def confirmation(reservation_id):
    reservation = reservation_repo.get_by_id(reservation_id)
    if not reservation:
        abort(404)
    return render_template('reservations/confirmation.html', reservation=reservation)


@bp.route('/<reservation_id>/cancel', methods=['POST'])
def cancel(reservation_id):
    reservation = reservation_repo.get_by_id(reservation_id)
    if not reservation:
        abort(404)
    cancelled = reservation_repo.cancel(reservation_id)
    if cancelled:
        book_repo.increment_copies(reservation.book_id)
        flash('Reserva cancelada com sucesso.', 'success')
    else:
        flash('Não foi possível cancelar a reserva.', 'error')
    return redirect(url_for('reservations.confirmation', reservation_id=reservation_id))
