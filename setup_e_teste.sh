#!/bin/bash

# Script de configuração e teste para os exemplos de Agentes Autônomos

echo "=========================================="
echo "🤖 Setup - Agentes Autônomos com OpenAI"
echo "=========================================="
echo ""

# Verificar se Python está instalado
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 não encontrado. Por favor, instale Python 3.8 ou superior."
    exit 1
fi

echo "✅ Python encontrado: $(python3 --version)"
echo ""

# Verificar se pip está instalado
if ! command -v pip &> /dev/null && ! command -v pip3 &> /dev/null; then
    echo "❌ pip não encontrado. Por favor, instale pip."
    exit 1
fi

echo "✅ pip encontrado"
echo ""

# Instalar dependências
echo "📦 Instalando dependências..."
pip install -r requirements.txt --quiet

if [ $? -eq 0 ]; then
    echo "✅ Dependências instaladas com sucesso!"
else
    echo "❌ Erro ao instalar dependências."
    exit 1
fi
echo ""

# Verificar se .env existe
if [ ! -f .env ]; then
    echo "⚠️  Arquivo .env não encontrado!"
    echo ""
    echo "Por favor, crie um arquivo .env com sua chave da API OpenAI:"
    echo "  1. Copie o arquivo de exemplo: cp .env.example .env"
    echo "  2. Edite .env e adicione sua chave: OPENAI_API_KEY=sk-..."
    echo "  3. Obtenha sua chave em: https://platform.openai.com/api-keys"
    echo ""
    exit 1
fi

echo "✅ Arquivo .env encontrado!"
echo ""

# Verificar se a chave está configurada
if grep -q "sua-chave-aqui" .env; then
    echo "⚠️  Atenção: Parece que você ainda não configurou sua chave da API!"
    echo "   Edite o arquivo .env e adicione sua chave real da OpenAI."
    echo ""
    exit 1
fi

echo "✅ Chave API configurada!"
echo ""

echo "=========================================="
echo "✨ Configuração concluída com sucesso!"
echo "=========================================="
echo ""
echo "Você pode executar os exemplos:"
echo "  • python 1_agente_simples.py"
echo "  • python 2_agente_intermediario.py"
echo "  • python 3_agente_autonomo_avancado.py"
echo ""

