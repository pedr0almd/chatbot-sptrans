import re
import string
import spacy
import nltk

# Baixa os recursos necessários do nltk na primeira execução
nltk.download("stopwords", quiet=True)
nltk.download("punkt", quiet=True)

from nltk.corpus import stopwords

# Carrega o modelo de português do spaCy
pln = spacy.load("pt_core_news_sm")

# Stopwords combinadas: nltk + spaCy (português)
_stop_nltk  = set(stopwords.words("portuguese"))
_stop_spacy = spacy.lang.pt.stop_words.STOP_WORDS
STOP_WORDS  = _stop_nltk | _stop_spacy

# Palavras interrogativas preservadas mesmo sendo stopwords
# São essenciais para diferenciar perguntas como "como" e "quem"
EXCECOES = {"como", "quem", "onde", "quando", "quanto", "qual", "quais", "por"}


def preprocessamento(texto: str) -> str:
    """
    Pipeline de pré-processamento:
      1. Remove URLs
      2. Lowercase
      3. Tokenização e lematização via spaCy
      4. Remove pontuação, dígitos e tokens curtos
      5. Remove stopwords (nltk + spaCy), exceto palavras interrogativas
    """
    # 1. Remove URLs
    texto = re.sub(r"https?://\S+", " ", texto)

    # 2. Lowercase
    texto = texto.lower()

    # 3. Tokenização e lematização com spaCy
    doc = pln(texto)

    tokens = []
    for token in doc:
        # 4. Filtra pontuação, dígitos e tokens muito curtos
        if (
            token.text in string.punctuation
            or token.is_digit
            or len(token.text) <= 1
        ):
            continue

        lema = token.lemma_

        # 5. Remove stopwords, mas preserva interrogativas
        if lema in STOP_WORDS and lema not in EXCECOES:
            continue

        tokens.append(lema)

    return " ".join(tokens)