from fastapi import FastAPI
from fastapi.responses import HTMLResponse
import uvicorn

app = FastAPI(title="MOD_001")


@app.get("/", response_class=HTMLResponse)
def home():
    return """
    <!DOCTYPE html>
    <html lang="pt-BR">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>MOD_001</title>
        <style>
            body {
                margin: 0;
                min-height: 100vh;
                display: grid;
                place-items: center;
                background: #fff7f0;
                font-family: Arial, sans-serif;
            }
            h1 {
                color: #c44569;
                text-align: center;
            }
        </style>
    </head>
    <body>
        <h1>FLORES PARA DONA FLORINDA</h1>
    </body>
    </html>
    """


if __name__ == "__main__":
    uvicorn.run("run:app", host="0.0.0.0", port=8080)
 