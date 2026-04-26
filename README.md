# Livraria MVC — Exercício 2 (Lab 7)

Aplicação web de livraria implementada com **Arquitetura MVC** usando Python e Flask.

**Disciplina:** Engenharia de Software — Mackenzie  
**Exercício:** Lab 7 — Exercício 2 (Arquitetura MVC)

---

## Funcionalidades (MVP)

| User Story | Rota |
|---|---|
| Consultar informações e horários da livraria | `/info` |
| Pesquisar livros por título, autor ou categoria | `/books/search` |
| Visualizar disponibilidade e preço de um livro | `/books/<id>` |
| Reservar um exemplar até chegar na livraria | `/reservations/new/<id>` |
| Sugestões de livros da mesma categoria | `/books/<id>` (seção inferior) |

---

## Arquitetura MVC

```
app/
├── models/                   ← M — regras de negócio e acesso a dados
│   ├── book.py               (Book, BookRepository)
│   ├── reservation.py        (Reservation, ReservationRepository)
│   └── bookstore.py          (dados estáticos da livraria)
├── controllers/              ← C — recebe requisições, chama Models, escolhe a View
│   ├── bookstore_controller.py   (rotas / e /info)
│   ├── book_controller.py        (rotas /books/*)
│   └── reservation_controller.py (rotas /reservations/*)
└── templates/                ← V — apresentação (Jinja2)
    ├── base.html
    ├── index.html
    ├── bookstore/info.html
    ├── books/list.html
    ├── books/detail.html
    └── reservations/new.html + confirmation.html

static/css/style.css          ← estilos
data/books.json               ← banco de dados (JSON)
data/reservations.json        ← reservas persistidas
run.py                        ← ponto de entrada
```

**Fluxo:** `Usuário → Controller → Model → Controller → View → Usuário`  
A View nunca acessa o Model diretamente.

---

## Como rodar

### Pré-requisitos
- Python 3.10 ou superior ([python.org](https://www.python.org/downloads/))
- pip (já vem com o Python)

### Passos

```bash
# 1. Clone o repositório
git clone https://github.com/santoroo/livraria-mvc.git
cd livraria-mvc

# 2. Instale a dependência
pip install flask

# 3. Inicie o servidor
python run.py
```

Abra o navegador em **http://127.0.0.1:5000**

> Não é necessário banco de dados. Os dados são persistidos em `data/books.json` e `data/reservations.json`.

---

## Rotas disponíveis

| Método | Rota | Descrição |
|---|---|---|
| GET | `/` | Página inicial com busca e destaques |
| GET | `/info` | Informações e horários da livraria |
| GET | `/books/` | Listagem com filtro por categoria |
| GET | `/books/search?q=&by=` | Busca por título, autor ou categoria |
| GET | `/books/<id>` | Detalhe do livro + sugestões |
| GET | `/reservations/new/<id>` | Formulário de reserva |
| POST | `/reservations/` | Confirma a reserva |
| GET | `/reservations/<id>` | Visualiza reserva |
| POST | `/reservations/<id>/cancel` | Cancela reserva |

---

## Tecnologias

- **Python 3** + **Flask** — backend e roteamento
- **Jinja2** — templates HTML (View)
- **CSS puro** — estilização do front-end
- **JSON** — persistência de dados
