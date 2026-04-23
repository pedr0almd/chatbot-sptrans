import json
import os

def carregar_dados(caminho: str = None) -> list[dict]:
    """
    Carrega e retorna os dados do arquivo JSON.
    
    Retorna:
        Lista de dicts com chaves 'pergunta' e 'resposta'
    """
    if caminho is None:
        # assume que dados.json está na raiz do projeto
        base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        caminho = os.path.join(base, "dados.json")

    if not os.path.exists(caminho):
        raise FileNotFoundError(f"Arquivo não encontrado: {caminho}")

    with open(caminho, "r", encoding="utf-8") as f:
        dados = json.load(f)

    if not isinstance(dados, list) or not all(
        "pergunta" in item and "resposta" in item for item in dados
    ):
        raise ValueError("JSON inválido: esperado lista de {pergunta, resposta}")

    return dados