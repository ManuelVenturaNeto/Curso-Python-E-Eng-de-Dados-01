# MOD_005

Servidor FastAPI que recebe uma pergunta e responde usando Google AI Studio.

Passos:

1. Instale as dependencias com `pip install -r requirements.txt`
2. Defina a chave:
   `export GOOGLE_API_KEY="sua_chave"`
3. Rode `python run.py`

Postman:

- Metodo: `POST`
- URL: `http://127.0.0.1:8000/perguntar`
- Body > raw > JSON

Exemplo de JSON:

```json
{
  "pergunta": "O que e uma flor?"
}
```

Resposta esperada:

```json
{
  "resposta": "..."
}
```

Voce tambem pode abrir `http://127.0.0.1:8000/docs`.
