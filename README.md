# Biblioteca

Projeto desenvolvido para a Segunda Avaliação de Laboratório de Programação Back End.

**Aluno:** Vitor Hugo Oliveira  
**Matrícula:** RA202423030

## Repositórios

- GitHub: https://github.com/Vtbjj/biblioteca
- Docker Hub: https://hub.docker.com/r/Vtbjj/biblioteca-web

## Como executar

1. Clone o repositório:

```powershell
git clone https://github.com/Vtbjj/biblioteca.git
cd biblioteca
```

2. Crie o arquivo de ambiente:

```powershell
Copy-Item .env.example .env
```

3. Inicie os containers:

```powershell
docker compose up --build
```

4. A API estará disponível em:

- http://localhost:8000/api/livros/
- http://localhost:8000/api/leitores/
- http://localhost:8000/api/emprestimos/
- http://localhost:8000/admin/

## Executar a imagem do Docker Hub

```powershell
docker pull Vtbjj/biblioteca-web:v1
docker compose up --build
```
