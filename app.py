import streamlit as st

from src.csv_utils import load_products, load_users, load_ratings
from src.tfidf import build_tfidf_matrix, text_tfidf_vector
from src.recommender import recommend, cosine_similarity


st.set_page_config(
    page_title="Recomendador de Filmes", page_icon="🎬", layout="centered"
)

st.title("🎬 Sistema de Recomendação de Filmes")
st.write("Recomendação baseada em conteúdo usando TF-IDF implementado manualmente.")


products = load_products()
users = load_users()
ratings = load_ratings()

product_texts = [product["tags"] for product in products]
vocabulary, tfidf_matrix, tokenized_products = build_tfidf_matrix(product_texts)


st.sidebar.header("Configurações")

mode = st.sidebar.radio(
    "Modo",
    ["Usuário existente", "Novo usuário por avaliações", "Novo usuário por perfil"],
)

top_n = st.sidebar.slider(
    "Quantidade de recomendações", min_value=1, max_value=10, value=5
)


if mode == "Usuário existente":
    user_options = {
        f'{user["user_id"]} - {user["nome"]}': user["user_id"] for user in users
    }

    selected_user_label = st.sidebar.selectbox(
        "Selecione um usuário", list(user_options.keys())
    )

    selected_user_id = user_options[selected_user_label]

    st.subheader("Usuário selecionado")
    st.write(selected_user_label)

    st.subheader("Avaliações positivas do usuário")

    positive_ratings = [
        rating
        for rating in ratings
        if rating["user_id"] == selected_user_id and rating["rating"] >= 4
    ]

    if positive_ratings:
        for rating in positive_ratings:
            product_index = int(rating["product_id"]) - 1
            product = products[product_index]

            st.write(
                f'⭐ {rating["rating"]:.1f} — {product["nome"]} '
                f'({product["genero"]}, {product["publico"]}, {product["formato"]})'
            )
    else:
        st.warning("Este usuário não possui avaliações positivas.")

    st.subheader("Recomendações")

    if st.button("Gerar recomendações"):
        recommendations = recommend(
            selected_user_id, products, ratings, tfidf_matrix, top_n=top_n
        )

        if recommendations:
            for index, recommendation in enumerate(recommendations, start=1):
                product = recommendation["product"]
                score = recommendation["score"]

                st.markdown(f"### {index}. {product['nome']}")
                st.write(f"**Score:** {score:.4f}")
                st.write(
                    f"**Características:** "
                    f"{product['genero']} | {product['publico']} | {product['formato']}"
                )
                st.divider()
        else:
            st.info("Nenhuma recomendação encontrada.")

elif mode == "Novo usuário por perfil":
    st.subheader("Montar perfil manualmente")

    new_user_name = st.text_input("Nome do novo usuário")

    generos = st.multiselect(
        "Gêneros preferidos",
        ["acao", "comedia", "terror", "romance", "ficcao", "drama"],
    )

    publicos = st.multiselect(
        "Público-alvo preferido", ["infantil", "adolescente", "adulto"]
    )

    formatos = st.multiselect("Formato preferido", ["live_action", "animacao"])

    if st.button("Gerar recomendações por perfil"):
        if not new_user_name:
            st.warning("Informe o nome do usuário.")
        elif not generos and not publicos and not formatos:
            st.warning("Selecione pelo menos uma preferência.")
        else:
            profile_text = " ".join(generos + publicos + formatos)

            user_profile = text_tfidf_vector(
                profile_text, vocabulary, tokenized_products
            )

            recommendations = []

            for index, product in enumerate(products):
                product_vector = tfidf_matrix[index]
                score = cosine_similarity(user_profile, product_vector)

                recommendations.append({"product": product, "score": score})

            recommendations.sort(key=lambda item: item["score"], reverse=True)
            recommendations = recommendations[:top_n]

            st.write(f"Perfil criado para **{new_user_name}**:")
            st.code(profile_text)

            st.subheader("Recomendações")

            for index, recommendation in enumerate(recommendations, start=1):
                product = recommendation["product"]
                score = recommendation["score"]

                st.markdown(f"### {index}. {product['nome']}")
                st.write(f"**Score:** {score:.4f}")
                st.write(
                    f"**Características:** "
                    f"{product['genero']} | {product['publico']} | {product['formato']}"
                )
                st.divider()

else:
    st.subheader("Cadastro de novo usuário")

    new_user_name = st.text_input("Nome do novo usuário")

    st.write("Selecione alguns filmes e dê notas para criar o perfil inicial.")

    selected_movies = st.multiselect(
        "Filmes para avaliar",
        options=products,
        format_func=lambda product: product["nome"],
    )

    temporary_ratings = []

    if selected_movies:
        st.subheader("Avaliações")

        for product in selected_movies:
            rating_value = st.radio(
                f"Nota para {product['nome']}",
                options=[0, 1, 2, 3, 4, 5],
                horizontal=True,
                key=f"rating_{product['product_id']}",
            )

            temporary_ratings.append(
                {
                    "user_id": "new_user",
                    "product_id": product["product_id"],
                    "rating": float(rating_value),
                }
            )

    st.subheader("Recomendações")

    if st.button("Gerar recomendações para novo usuário"):
        if not new_user_name:
            st.warning("Informe o nome do usuário.")
        elif not temporary_ratings:
            st.warning("Selecione e avalie pelo menos um filme.")
        else:
            recommendations = recommend(
                "new_user", products, temporary_ratings, tfidf_matrix, top_n=top_n
            )

            st.write(f"Recomendações para **{new_user_name}**:")

            if recommendations:
                for index, recommendation in enumerate(recommendations, start=1):
                    product = recommendation["product"]
                    score = recommendation["score"]

                    st.markdown(f"### {index}. {product['nome']}")
                    st.write(f"**Score:** {score:.4f}")
                    st.write(
                        f"**Características:** "
                        f"{product['genero']} | {product['publico']} | {product['formato']}"
                    )
                    st.divider()
            else:
                st.info("Nenhuma recomendação encontrada.")
