import math


def dot_product(vector_a, vector_b):
    """
    Calcula o produto escalar entre dois vetores.

    Args:
        vector_a (list): primeiro vetor
        vector_b (list): segundo vetor

    Returns:
        float: produto escalar
    """

    return sum(a * b for a, b in zip(vector_a, vector_b))


def vector_norm(vector):
    """
    Calcula a norma (magnitude) de um vetor.

    Args:
        vector (list): vetor numérico

    Returns:
        float: norma do vetor
    """

    return math.sqrt(sum(x**2 for x in vector))


def cosine_similarity(vector_a, vector_b):
    """
    Calcula a similaridade de cosseno entre dois vetores.

    Args:
        vector_a (list): primeiro vetor
        vector_b (list): segundo vetor

    Returns:
        float: similaridade entre os vetores (0 a 1)
    """

    dot = dot_product(vector_a, vector_b)
    norm_a = vector_norm(vector_a)
    norm_b = vector_norm(vector_b)

    if norm_a == 0 or norm_b == 0:
        return 0

    return dot / (norm_a * norm_b)


def build_user_profile(user_id, ratings, tfidf_matrix):
    """
    Monta o perfil do usuário de acordo com as suas avaliações


    """

    user_ratings = [
        rating
        for rating in ratings
        if rating["user_id"] == user_id and rating["rating"] >= 4
    ]

    vector_size = len(tfidf_matrix[0])
    user_profile = [0] * vector_size

    if not user_ratings:
        return user_profile

    total_ratings = 0

    for rating in user_ratings:
        product_index = int(rating["product_id"]) - 1
        product_vector = tfidf_matrix[product_index]
        rating_value = rating["rating"]

        for i in range(vector_size):
            user_profile[i] += product_vector[i] * rating_value

        total_ratings += rating_value

    for i in range(vector_size):
        user_profile[i] = user_profile[i] / total_ratings

    return user_profile


def recommend(user_id, products, ratings, tfidf_matrix, top_n=5):
    """
    Gera recomendações de filmes para um usuário.

    Args:
        user_id (str): id do usuário
        products (list): lista de produtos (com nome, id, etc)
        ratings (list): lista de avaliações
        tfidf_matrix (list): matriz TF-IDF dos produtos
        top_n (int): quantidade de recomendações

    Returns:
        list: lista dos top_n produtos recomendados com score
    """

    user_profile = build_user_profile(user_id, ratings, tfidf_matrix)

    rated_product_ids = set(
        rating["product_id"] for rating in ratings if rating["user_id"] == user_id
    )

    recommendations = []

    for i, product in enumerate(products):
        product_id = product["product_id"]

        if product_id in rated_product_ids:
            continue

        product_vector = tfidf_matrix[i]

        score = cosine_similarity(user_profile, product_vector)

        recommendations.append({"product": product, "score": score})

    recommendations.sort(key=lambda x: x["score"], reverse=True)

    return recommendations[:top_n]
