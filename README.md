# Sistema de Recomendacao de Filmes

Sistema de recomendacao de filmes baseado em conteudo utilizando **TF-IDF (Term Frequency - Inverse Document Frequency)** implementado manualmente, sem uso de bibliotecas como scikit-learn.

## Autor

**Felipe da Graca Costa** - Matricula 252009161

Universidade de Brasilia (UnB) - CIC0135 - INTRODUCAO A INTELIGENCIA ARTIFICIAL

## Como funciona

1. Cada filme possui caracteristicas (genero, publico-alvo, formato) que formam um "documento" textual
2. O algoritmo TF-IDF transforma esses textos em vetores numericos, valorizando termos mais discriminativos
3. O perfil do usuario e construido como media ponderada dos vetores dos filmes que ele avaliou positivamente
4. A **similaridade de cosseno** compara o perfil do usuario com cada filme do catalogo
5. Os filmes mais similares (e ainda nao assistidos) sao recomendados

## Estrutura do Projeto

```
recomendacao-filmes/
├── app.py                          # Aplicacao web com Streamlit
├── recomendacao_filmes.ipynb       # Notebook Jupyter com explicacao passo a passo
├── requirements.txt                # Dependencias do projeto
├── data/
│   ├── produtos.csv                # Catalogo de 50 filmes
│   ├── usuarios.csv                # Cadastro de usuarios
│   └── avaliacoes.csv              # Avaliacoes dos usuarios
├── src/
│   ├── csv_utils.py                # Utilitarios para leitura de CSV
│   ├── tfidf.py                    # Implementacao do TF-IDF
│   └── recommender.py              # Motor de recomendacao
└── scripts/
    └── generar_usuarios_500.py     # Script para gerar dados de teste
```

## Pre-requisitos

- Python 3.10 ou superior

## Instalacao

1. Clone o repositorio e acesse a pasta do projeto:

```bash
cd recomendacao-filmes
```

2. Crie e ative o ambiente virtual:

```bash
python -m venv .venv
source .venv/bin/activate
```

3. Instale as dependencias:

```bash
pip install -r requirements.txt
pip install matplotlib jupyter
```

## Como Executar

### Aplicacao Web (Streamlit)

```bash
streamlit run app.py
```

A aplicacao abrira no navegador com tres modos de uso:

- **Usuario existente** — selecione um usuario cadastrado e veja recomendacoes baseadas no seu historico
- **Novo usuario por avaliacoes** — avalie alguns filmes e receba recomendacoes
- **Novo usuario por perfil** — informe preferencias de genero, publico e formato

### Notebook Jupyter

```bash
jupyter notebook recomendacao_filmes.ipynb
```

O notebook abrira no navegador. Execute as celulas sequencialmente (Shift+Enter) para acompanhar o passo a passo:

1. Carregamento e visualizacao dos dados
2. Tokenizacao dos textos
3. Construcao do vocabulario
4. Calculo do TF-IDF com explicacao das formulas
5. Construcao da matriz TF-IDF
6. Similaridade de cosseno entre filmes
7. Construcao do perfil do usuario
8. Geracao de recomendacoes
9. Testes com diferentes usuarios
10. Recomendacao por perfil para novos usuarios
11. Visualizacao: mapa de calor de similaridade entre filmes
12. Visualizacao: distribuicao de IDF por termo

## Tecnologias

- **Python** — linguagem principal
- **Streamlit** — interface web interativa
- **Pandas** — visualizacao tabular dos dados
- **Matplotlib** — graficos e visualizacoes no notebook
- **Jupyter** — notebook interativo para explicacao do projeto
