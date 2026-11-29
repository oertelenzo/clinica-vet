# Clinica Veterinaria - API REST

API com Django + Django REST Framework + PostgreSQL + Docker.

## Apps
- tutores: Tutor (nome, telefone, data_cadastro, ativo)
- pets: Pet (nome, especie, peso, data_nascimento, tutor FK)
- consultas: Consulta (data, motivo, valor, status, pet FK)

## Como rodar
```bash
cp .env.example .env     # depois troque DJANGO_SECRET_KEY e POSTGRES_PASSWORD
docker compose up --build
docker compose exec web python manage.py createsuperuser
```

Admin: http://localhost:8000/admin
API: http://localhost:8000/api/

## Rotas
- /api/tutores/ e /api/tutores/<id>/  (GET, POST, PUT, PATCH, DELETE)
- /api/pets/ e /api/pets/<id>/  (GET, POST, PUT, PATCH, DELETE)
- /api/consultas/ e /api/consultas/<id>/  (GET, POST, PUT, PATCH, DELETE)
- /api/consultas/agendadas/  (so consultas AGENDADA)
- /api/consultas/resumo/  (por pet: total de consultas e agendadas)

Regra de negocio: o mesmo pet nao pode ter duas consultas ativas na mesma data (400).

## Respostas

**1. Por que usar Docker?**
O Docker junta tudo que o projeto precisa para rodar: o Python, as bibliotecas, o código e o banco PostgreSQL. Assim o projeto funciona igual em qualquer computador, sem eu ter que instalar o banco na minha máquina e sem o problema de "na minha máquina funciona". Quem baixar o repositório só precisa ter o Docker e rodar `docker compose up --build`.

**2. Por que o .env nao vai para o GitHub?**
O `.env` guarda informações secretas, como a chave secreta do Django e a senha do banco de dados. Se ele fosse para o GitHub, qualquer pessoa que abrisse o repositório poderia ver essas senhas. Por isso ele fica no `.gitignore`. No lugar dele vai o `.env.example`, que só mostra os nomes das variáveis com valores de exemplo, e cada pessoa copia esse arquivo para `.env` e coloca os seus próprios valores.

**3. Qual a diferenca entre PUT e PATCH?**
O PUT substitui o recurso inteiro, então preciso mandar todos os campos, mesmo os que não mudaram. O PATCH atualiza só uma parte, e mando apenas os campos que quero mudar. No meu projeto, para marcar uma consulta como realizada, usei PATCH com `{"status": "REALIZADA"}` e não precisei reenviar a data, o motivo nem o pet.