import pandas as pd

NEWS_ICON = "https://digitalinnovationone.github.io/santander-dev-week-2023-api/icons/credit.svg"


def generate_ai_news(user):
    """Simula uma resposta de IA sem depender de API ou créditos externos."""
    name = str(user.get("name", "cliente")).strip() or "cliente"
    return f"{name}, invista hoje para construir um futuro financeiro mais tranquilo."


# EXTRACT - LEITURA
dataset = pd.read_csv("SDW2023.csv")

# TRANSFORM - GERA E ADICIONA CAMPO NEWS
noticias = []
for user in dataset.to_dict(orient="records"):
    news = generate_ai_news(user)
    print(news)
    noticias.append(news)

dataset["news_icon"] = NEWS_ICON
dataset["news_description"] = noticias

# LOAD - GRAVA NOVO CSV
dataset.to_csv("SDW2023_out.csv", index=False)
print("Arquivo SDW2023_out.csv gerado com sucesso.")
