import csv


def read_csv(path):
    with open(path, mode="r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        return list(reader)


def load_products(path="data/produtos.csv"):
    products = read_csv(path)

    for product in products:
        product["tags"] = " ".join([
            product["genero"],
            product["publico"],
            product["formato"],
        ])

    return products


def load_users(path="data/usuarios.csv"):
    return read_csv(path)


def load_ratings(path="data/avaliacoes.csv"):
    ratings = read_csv(path)

    for rating in ratings:
        rating["rating"] = float(rating["rating"])

    return ratings