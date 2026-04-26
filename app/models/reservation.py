import json
import os
import uuid
from datetime import datetime

DATA_PATH = os.path.join(os.path.dirname(__file__), '..', '..', 'data', 'reservations.json')


class Reservation:
    def __init__(self, id, book_id, book_title, customer_name, customer_email, created_at, status='ativa'):
        self.id = id
        self.book_id = book_id
        self.book_title = book_title
        self.customer_name = customer_name
        self.customer_email = customer_email
        self.created_at = created_at
        self.status = status

    def to_dict(self):
        return {
            'id': self.id,
            'book_id': self.book_id,
            'book_title': self.book_title,
            'customer_name': self.customer_name,
            'customer_email': self.customer_email,
            'created_at': self.created_at,
            'status': self.status,
        }

    @staticmethod
    def from_dict(data):
        return Reservation(
            id=data['id'],
            book_id=data['book_id'],
            book_title=data['book_title'],
            customer_name=data['customer_name'],
            customer_email=data['customer_email'],
            created_at=data['created_at'],
            status=data['status'],
        )


class ReservationRepository:
    def _load(self):
        with open(DATA_PATH, encoding='utf-8') as f:
            return json.load(f)

    def _save(self, data):
        with open(DATA_PATH, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

    def create(self, book_id, book_title, customer_name, customer_email):
        reservation = Reservation(
            id=str(uuid.uuid4())[:8].upper(),
            book_id=book_id,
            book_title=book_title,
            customer_name=customer_name,
            customer_email=customer_email,
            created_at=datetime.now().strftime('%d/%m/%Y %H:%M'),
        )
        data = self._load()
        data.append(reservation.to_dict())
        self._save(data)
        return reservation

    def get_by_id(self, reservation_id):
        for r in self._load():
            if r['id'] == reservation_id:
                return Reservation.from_dict(r)
        return None

    def cancel(self, reservation_id):
        data = self._load()
        for r in data:
            if r['id'] == reservation_id and r['status'] == 'ativa':
                r['status'] = 'cancelada'
                self._save(data)
                return True
        return False
