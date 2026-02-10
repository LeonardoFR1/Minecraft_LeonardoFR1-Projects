from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import database
import numpy as np

modelo = SentenceTransformer("all-MiniLM-L6-v2")


def normalizar(texto):
    return texto.lower().strip()


def aprender(pergunta, resposta):
    database.salvar(normalizar(pergunta), resposta)


def responder(pergunta):
    pergunta = normalizar(pergunta)
    dados = database.carregar()

    if not dados:
        return "Ainda não sei responder isso. Pode me ensinar?"

    perguntas = [p for p, r in dados]
    respostas = [r for p, r in dados]

    emb_pergunta = modelo.encode([pergunta])
    emb_base = modelo.encode(perguntas)

    similaridades = cosine_similarity(emb_pergunta, emb_base)[0]
    melhor = similaridades.argmax()

    if similaridades[melhor] >= 0.65:
        return respostas[melhor]

    return "Não sei responder isso. Você pode me ensinar."
