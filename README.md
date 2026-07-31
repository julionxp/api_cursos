# 🚀 Cursos API - FastAPI + SQLAlchemy

Uma API REST desenvolvida com **FastAPI**, utilizando **SQLAlchemy Assíncrono** e **PostgreSQL**, criada com o objetivo de praticar conceitos de desenvolvimento backend moderno.

O projeto implementa um CRUD completo de cursos, seguindo uma arquitetura organizada em camadas e utilizando boas práticas de organização de código.

---

## 🛠 Tecnologias

- Python 3.x
- FastAPI
- SQLAlchemy (Async)
- AsyncPG
- PostgreSQL
- Pydantic
- Docker / Docker Compose
- Uvicorn

---

## 📂 Estrutura do Projeto

```text
.
├── api/
│   └── v1/
│       ├── api.py
│       └── endpoints/
│           └── curso.py
│
├── core/
│   ├── configs.py
│   ├── database.py
│   └── deps.py
│
├── models/
│   ├── __all_models.py
│   └── curso_model.py
│
├── schemas/
│   └── curso_schema.py
│
├── criar_tabelas.py
├── docker-compose.yml
├── main.py
└── requirements.txt
```

---

## 📌 Funcionalidades

- ✅ CRUD completo de cursos
- ✅ Banco de dados PostgreSQL
- ✅ SQLAlchemy Assíncrono
- ✅ Validação de dados com Pydantic
- ✅ Dependency Injection com FastAPI
- ✅ Organização em camadas
- ✅ Versionamento da API (`/api/v1`)
- ✅ Docker para o banco de dados

---

## 📖 Endpoints

| Método | Endpoint | Descrição |
|---------|----------|-----------|
| GET | `/api/v1/cursos` | Lista todos os cursos |
| GET | `/api/v1/cursos/{id}` | Busca um curso pelo ID |
| POST | `/api/v1/cursos` | Cria um novo curso |
| PUT | `/api/v1/cursos/{id}` | Atualiza um curso |
| DELETE | `/api/v1/cursos/{id}` | Remove um curso |

---

## ▶ Como executar

### Clone o projeto

```bash
git clone https://github.com/julionxp/api_cursos.git
```

---

### Instale as dependências

```bash
pip install -r requirements.txt
```

---

### Inicie o PostgreSQL

```bash
docker-compose up -d
```

---

### Crie as tabelas

```bash
python criar_tabelas.py
```

---

### Execute a API

```bash
python main.py
```

ou

```bash
uvicorn main:app --reload
```

---

## 📚 Conceitos praticados

- Desenvolvimento de APIs REST
- Arquitetura em camadas
- Organização de projetos FastAPI
- SQLAlchemy ORM
- AsyncEngine
- AsyncSession
- Session Factory
- Dependency Injection
- Models
- Schemas
- CRUD
- ORM
- Docker
- PostgreSQL
- Versionamento de API

---

## 🔄 Fluxo da aplicação

```text
Cliente

    │

    ▼

FastAPI

    │

    ▼

Endpoint

    │

    ▼

Schema (Pydantic)

    │

    ▼

Model (SQLAlchemy)

    │

    ▼

PostgreSQL

    │

    ▼

Resposta para o cliente
```

---

## 📌 Próximos passos

Este projeto ainda está em desenvolvimento.

Funcionalidades planejadas:

- 🔐 Autenticação com JWT
- 👤 Autorização baseada em usuários
- 📄 Paginação
- 🔎 Filtros de busca
- 📑 Documentação mais completa
- 🧪 Testes automatizados
- ☁ Deploy da aplicação

---

## 🎯 Objetivo

Este projeto foi desenvolvido como parte dos meus estudos em desenvolvimento backend utilizando FastAPI e SQLAlchemy, com foco em compreender desde a criação da API até a comunicação assíncrona com o banco de dados.

O objetivo é evoluí-lo gradualmente adicionando autenticação, autorização, testes e deploy para simular uma aplicação utilizada em ambiente de produção.
