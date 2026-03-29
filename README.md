# Curso

Cada pasta representa uma parte do curso. Todos os exemplos foram feitos para serem curtos e simples.

Estrutura:

- `MOD_001`: FastAPI com uma tela mostrando "FLORES PARA DONA FLORINDA"
- `MOD_002`: O mesmo conceito, mas separado em HTML, CSS, JS e Python
- `MOD_003`: Crawler com Selenium que le dados da Wikipedia e salva em JSON
- `MOD_004`: Usa a chave da Google AI Studio para responder uma pergunta fixa
- `MOD_005`: Usa a chave da Google AI Studio para responder uma pergunta enviada por request
- `MOD_006`: CRUD simples de pets com FastAPI, SQLite e Docker
- `MOD_007`: Baixa um JSON com todos os pokemon da PokeAPI

Como rodar qualquer modulo:

1. Entre na pasta do modulo
2. Instale as dependencias com `pip install -r requirements.txt`
3. Rode `python run.py`

Observacoes:

- `MOD_003` precisa de um navegador Chrome instalado
- `MOD_004` e `MOD_005` precisam da variavel `GOOGLE_API_KEY` ou `GEMINI_API_KEY`
- `MOD_006` tambem tem um `populate.py` para popular o banco
