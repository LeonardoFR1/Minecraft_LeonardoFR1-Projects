from fastapi import FastAPI
from pydantic import BaseModel
import ia_core

app = FastAPI()


class Mensagem(BaseModel):
    msg: str


@app.post("/chat")
def chat(dados: Mensagem):
    texto = dados.msg

    if texto.lower().startswith("aprenda"):
        try:
            conteudo = texto.replace("aprenda:", "").strip()
            pergunta, resposta = conteudo.split("=", 1)
            ia_core.aprender(pergunta, resposta)
            return {"resposta": "Aprendido com sucesso!"}
        except:
            return {"resposta": "Formato inválido. Use: aprenda pergunta = resposta"}

    resposta = ia_core.responder(texto)
    return {"resposta": resposta}
