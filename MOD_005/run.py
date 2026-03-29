import os

from fastapi import FastAPI, HTTPException
from google import genai
from pydantic import BaseModel
import uvicorn
#PARECE QUE HÁ ALGO DE ERRADO NÃO É MESMO????


app = FastAPI(title="MOD_005")


class PerguntaRequest(BaseModel):
    pergunta: str


class PerguntaResponse(BaseModel):
    resposta: str


def get_client():
    api_key = os.getenv("GOOGLE_API_KEY") or os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("Defina GOOGLE_API_KEY ou GEMINI_API_KEY antes de rodar.")
    return genai.Client(api_key=api_key)


@app.post("/perguntar", response_model=PerguntaResponse)
def perguntar(body: PerguntaRequest):
    client = None

    try:
        client = get_client()
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=body.pergunta,
        )
        return {"resposta": response.text or "Sem resposta."}
    except RuntimeError as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc
    finally:
        if client is not None:
            client.close()


if __name__ == "__main__":
    uvicorn.run("run:app", host="0.0.0.0", port=8000)
