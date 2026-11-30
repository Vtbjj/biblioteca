# Biblioteca

Projeto Django do laboratório de Programação Back End.

## Estrutura

- `backend/config/`: configuracoes do projeto Django
- `backend/leitores/`: aplicacao de leitores
- `backend/livros/`: aplicacao de livros
- `backend/emprestimos/`: aplicacao de emprestimos
- `backend/manage.py`: interface administrativa do Django

## Executar localmente

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python backend/manage.py migrate
python backend/manage.py runserver
```

Acesse http://127.0.0.1:8000/.

## Modulos

- **Leitores:** cadastro de leitores com nome, e-mail e telefone.
- **Livros:** cadastro de titulo, autor, ISBN, ano e quantidade disponivel.
- **Emprestimos:** relacionamento entre leitor, livro e datas de emprestimo/devolucao.

As tabelas podem ser administradas em http://127.0.0.1:8000/admin/.

## Executar com Docker

```powershell
Copy-Item .env.example .env
docker compose up --build
```
