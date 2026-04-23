import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# ── Padrões para detecção de saudação e despedida ──────────────────────────
SAUDACOES = re.compile(
    r"\b(oi|olá|ola|hey|e aí|eai|bom dia|boa tarde|boa noite|tudo bem|tudo bom|como vai)\b",
    re.IGNORECASE,
)
DESPEDIDAS = re.compile(
    r"\b(tchau|até mais|ate mais|até logo|ate logo|obrigad[oa]|valeu|flw|falou|bye|adeus)\b",
    re.IGNORECASE,
)

RESPOSTA_SAUDACAO     = "Olá! Sou o assistente virtual da SPTrans. Como posso te ajudar?"
RESPOSTA_DESPEDIDA    = "Até mais! Bom transporte! 🚌"
RESPOSTA_NAO_ENTENDEU = "Desculpe, não encontrei informações sobre isso."

LIMIAR_SIMILARIDADE = 0.1


class Chatbot:
    def __init__(self, dados, preprocessamento=None):
        self.dados = dados
        self.perguntas = [item["pergunta"] for item in dados]
        self.respostas = [item["resposta"] for item in dados]
        self.preprocessamento = preprocessamento

        # Pré-processa o corpus com o mesmo pipeline que será usado na busca
        textos = (
            [preprocessamento(p) for p in self.perguntas]
            if preprocessamento
            else self.perguntas
        )

        # Vetoriza o corpus com TF-IDF
        print("Gerando vetores TF-IDF...")
        self.vectorizer = TfidfVectorizer(min_df=1)
        self.vetores = self.vectorizer.fit_transform(textos)
        print("Pronto!")

    def _detectar_intencao(self, texto: str) -> str | None:
        """Retorna 'saudacao', 'despedida' ou None."""
        if SAUDACOES.search(texto):
            return "saudacao"
        if DESPEDIDAS.search(texto):
            return "despedida"
        return None

    def responder(self, texto_usuario: str) -> str:
        # Verifica saudação/despedida antes de qualquer vetorização
        intencao = self._detectar_intencao(texto_usuario)
        if intencao == "saudacao":
            return RESPOSTA_SAUDACAO
        if intencao == "despedida":
            return RESPOSTA_DESPEDIDA

        # Aplica o mesmo pré-processamento do corpus na entrada do usuário
        texto_busca = (
            self.preprocessamento(texto_usuario)
            if self.preprocessamento
            else texto_usuario
        )

        # Transforma usando o vocabulário já ajustado no corpus
        vetor_usuario = self.vectorizer.transform([texto_busca])

        # Calcula similaridade de cosseno
        similaridade = cosine_similarity(vetor_usuario, self.vetores)

        indice       = similaridade.argmax()
        melhor_valor = similaridade[0][indice]

        print(f"Melhor match: '{self.perguntas[indice]}'")
        print(f"Score TF-IDF: {melhor_valor:.3f}")

        if melhor_valor < LIMIAR_SIMILARIDADE:
            return RESPOSTA_NAO_ENTENDEU

        return self.respostas[indice]