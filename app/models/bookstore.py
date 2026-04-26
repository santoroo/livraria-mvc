class Bookstore:
    name = "Livraria Mackenzie"
    address = "Rua da Consolação, 896 – Consolação, São Paulo – SP"
    phone = "(11) 2114-8000"
    email = "contato@livrariamackenzie.com.br"
    hours = {
        "Segunda a Sexta": "09h – 20h",
        "Sábado": "09h – 18h",
        "Domingo": "10h – 16h",
    }
    about = (
        "A Livraria Mackenzie é um espaço dedicado à leitura, cultura e conhecimento. "
        "Com um acervo de mais de 5.000 títulos, oferecemos obras de ficção, literatura "
        "técnica, infantil e muito mais. Venha nos visitar!"
    )

    @classmethod
    def get_info(cls):
        return {
            'name': cls.name,
            'address': cls.address,
            'phone': cls.phone,
            'email': cls.email,
            'hours': cls.hours,
            'about': cls.about,
        }
