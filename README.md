# FastAPI Book CRUD

API simples em FastAPI para gerenciamento de livros usando SQLite.

## Visão geral

O projeto expõe um CRUD básico para livros com rotas RESTful. A aplicação utiliza:
- FastAPI para a API
- Uvicorn como servidor ASGI
- SQLite para persistência de dados

## Estrutura do projeto

- `main.py` - entrada principal da aplicação e registro das rotas
- `routes/appRoutes.py` - define as rotas CRUD para livros
- `service/livroService.py` - lógica de negócio e operação de serviços
- `repository/connectionRepository.py` - acesso ao banco SQLite
- `repository/banco.db` - arquivo de banco de dados

## Requisitos

- Python 3.11+ (ou versão compatível)
- FastAPI
- Uvicorn

## Instalação

1. Crie e ative o ambiente virtual:
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

2. Instale as dependências:
   ```powershell
   pip install fastapi uvicorn
   ```

## Execução

Execute a aplicação com:
```powershell
python main.py
```

O servidor ficará disponível em `http://127.0.0.1:8000`.

## Endpoints

- `GET /livros` - lista todos os livros
- `GET /livros/{id}` - retorna um livro pelo ID
- `POST /livros` - cria um novo livro
- `PUT /livros/{id}` - atualiza um livro existente
- `DELETE /livros/{id}` - remove um livro pelo ID

## Formato de requisição para POST e PUT

Use JSON no corpo da requisição:
```json
{
  "titulo": "Nome do Livro",
  "autor": "Nome do Autor"
}
```

## Observações

- O banco SQLite é criado automaticamente na primeira execução.
- As rotas estão organizadas em `routes/appRoutes.py` e registradas em `main.py`.
- A camada de serviço está em `service/livroService.py`.
- A camada de dados está em `repository/connectionRepository.py`.
