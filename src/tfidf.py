import math


def tokenize(text):
    """
    Tokeniza o texto usando o método TF-IDF.

    Args:
        text (str): texto a ser tokenizado
    Returns:
        list: lista de tokens
    """
    return text.lower().split()


def build_vocabulary(texts):
    """
    Cria o vocabulário de um conjunto de textos.

    Args:
        texts (list): lista de textos
    Returns:
        dict: vocabulário
    """
    vocabulary = set()
    for text in texts:
        vocabulary.update(tokenize(text))

    return vocabulary


def df(term, tokenized_products):
    """
    Calcula df de um termo


    Args:
        term: termo a ser calculado
        tokenized_products: lista de documentos tokenizados

    Returns:
        int: Em quantos documentos o termo aparece
    """

    count = 0

    for product in tokenized_products:
        if term in product:
            count += 1

    return count


def idf(term, tokenized_products):
    """
    Calcula o idf para um determinado termo

    Args:
        term: termo que calcularemos o idf
        tokenized_products: lista de documentos tokenizados

    Returns:
        float: IDF calculado
    """

    term_df = df(term, tokenized_products)

    return math.log2(len(tokenized_products) / term_df)


def tf(term, tokenized_document):
    """
    Calcula tf de um termo em um documento

    Args:
        term: termo que calcularemos o tf
        tokenized_document: um único documento tokenizado

    Returns:
        float: TF calculado
    """

    return tokenized_document.count(term) / len(tokenized_document)


def doc_tfidf_vector(tokenized_document, vocabulary, tokenized_products):
    """

    Gera Vetor TF-IDF para um documento

    Args:
        tokenized_document: um único documento tokenizado
        vocabulary: vocabulário total
        tokenized_products: lista de documentos tokenizados

    Returns:
        list: Vetor TF-IDF de um documento
    """

    tfidf_vector = []
    for term in vocabulary:
        tfidf_value = tf(term, tokenized_document) * idf(term, tokenized_products)
        tfidf_vector.append(tfidf_value)

    return tfidf_vector


def build_tfidf_matrix(texts):
    """
    Gera a matriz TF-IDF completa para uma lista de textos.

    Args:
        texts (list): lista de strings (um texto por produto)

    Returns:
        tuple:
            vocabulary (list): lista ordenada de termos
            tfidf_matrix (list): lista de vetores TF-IDF
    """

    tokenized_products = [tokenize(text) for text in texts]

    vocabulary = build_vocabulary(texts)

    vocabulary = sorted(list(vocabulary))

    tfidf_matrix = []

    for tokenized_document in tokenized_products:
        vector = doc_tfidf_vector(tokenized_document, vocabulary, tokenized_products)
        tfidf_matrix.append(vector)

    return vocabulary, tfidf_matrix, tokenized_products


def text_tfidf_vector(text, vocabulary, tokenized_products):
    """
    Gera um vetor TF-IDF para um texto livre usando o vocabulário dos produtos.

    Args:
        text (str): texto do perfil do usuário
        vocabulary (list): vocabulário dos produtos
        tokenized_products (list): documentos tokenizados dos produtos

    Returns:
        list: vetor TF-IDF do texto
    """

    tokenized_document = tokenize(text)

    return doc_tfidf_vector(tokenized_document, vocabulary, tokenized_products)
