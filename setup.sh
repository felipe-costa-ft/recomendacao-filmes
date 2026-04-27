#!/bin/bash

echo "🎬 Configurando Sistema de Recomendação de Filmes..."
echo ""

# Criar ambiente virtual
echo "📦 Criando ambiente virtual..."
python -m venv .venv

# Ativar ambiente virtual
echo "🚀 Ativando ambiente virtual..."
source .venv/bin/activate

# Instalar dependências
echo "📚 Instalando dependências..."
pip install -r requirements.txt

echo ""
echo "✅ Setup concluído com sucesso!"
echo ""
echo "Para ativar o ambiente virtual, execute:"
echo "  source .venv/bin/activate"
echo ""
echo "Para rodar a aplicação web:"
echo "  streamlit run app.py"
echo ""
echo "Para abrir o notebook:"
echo "  jupyter notebook recomendacao_filmes.ipynb"
