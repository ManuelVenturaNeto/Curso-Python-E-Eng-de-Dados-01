# MOD_006

CRUD simples de especies de pets com FastAPI, SQLite e Docker.

Subir com Docker:

1. `docker build -t mod006 .`
2. `docker run --name mod006 -p 8000:8000 mod006`

Popular o banco:

1. Em outro terminal, rode `docker exec -it mod006 python populate.py`

Rotas:

- `GET /pets/1`
- `POST /pets`
- `PUT /pets/1`
- `DELETE /pets/1`

Exemplo de body para `POST` e `PUT`:

```json
{
  "species": "Cavalo"
}
```
