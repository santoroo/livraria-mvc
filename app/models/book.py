import json
import os

DATA_PATH = os.path.join(os.path.dirname(__file__), '..', '..', 'data', 'books.json')


class Book:
    def __init__(self, id, title, author, category, price, available_copies, description):
        self.id = id
        self.title = title
        self.author = author
        self.category = category
        self.price = price
        self.available_copies = available_copies
        self.description = description

    def to_dict(self):
        return {
            'id': self.id,
            'title': self.title,
            'author': self.author,
            'category': self.category,
            'price': self.price,
            'available_copies': self.available_copies,
            'description': self.description,
        }

    @staticmethod
    def from_dict(data):
        return Book(
            id=data['id'],
            title=data['title'],
            author=data['author'],
            category=data['category'],
            price=data['price'],
            available_copies=data['available_copies'],
            description=data['description'],
        )


class BookRepository:
    def _load(self):
        with open(DATA_PATH, encoding='utf-8') as f:
            return json.load(f)

    def _save(self, data):
        with open(DATA_PATH, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

    def get_all(self):
        return [Book.from_dict(b) for b in self._load()]

    def get_by_id(self, book_id):
        for b in self._load():
            if b['id'] == book_id:
                return Book.from_dict(b)
        return None

    def search(self, query, filter_by='all'):
        query = query.lower()
        results = []
        for b in self._load():
            if filter_by == 'title' and query in b['title'].lower():
                results.append(Book.from_dict(b))
            elif filter_by == 'author' and query in b['author'].lower():
                results.append(Book.from_dict(b))
            elif filter_by == 'category' and query in b['category'].lower():
                results.append(Book.from_dict(b))
            elif filter_by == 'all' and (
                query in b['title'].lower()
                or query in b['author'].lower()
                or query in b['category'].lower()
            ):
                results.append(Book.from_dict(b))
        return results

    def decrement_copies(self, book_id):
        data = self._load()
        for b in data:
            if b['id'] == book_id and b['available_copies'] > 0:
                b['available_copies'] -= 1
                self._save(data)
                return True
        return False

    def get_suggestions(self, book_id, category, limit=3):
        return [
            Book.from_dict(b) for b in self._load()
            if b['category'] == category and b['id'] != book_id
        ][:limit]

    def increment_copies(self, book_id):
        data = self._load()
        for b in data:
            if b['id'] == book_id:
                b['available_copies'] += 1
                self._save(data)
                return
