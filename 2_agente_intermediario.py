"""
EXEMPLO 2: AGENTE INTERMEDIÁRIO - Assistente de Pesquisa Multi-Funcional
=========================================================================
Este agente demonstra autonomia em decisões, múltiplas ferramentas e contexto.
Usa o SDK OpenAI Agents para produção.

Documentação: https://openai.github.io/openai-agents-python/
"""

import os
from dotenv import load_dotenv
from agents import Agent, Runner, function_tool
from datetime import datetime
from typing import List, Dict
import json

# Carrega variáveis de ambiente
load_dotenv()

# Memória simples do agente
memoria = {
    "notas": [],
    "historico_clima": []
}


# PASSO 1: Definir Múltiplas Ferramentas
# ========================================

@function_tool
def buscar_clima(cidade: str) -> str:
    """
    Busca informações de clima para uma cidade específica.
    
    Args:
        cidade: Nome da cidade para consultar o clima
    
    Returns:
        Informações de clima formatadas
    """
    print(f"\n   🌤️  Buscando clima para: {cidade}")
    
    # Simulação de dados (em produção, usaria API real)
    climas = {
        "são paulo": {"temp": 22, "condicao": "Parcialmente nublado", "umidade": 65},
        "rio de janeiro": {"temp": 28, "condicao": "Ensolarado", "umidade": 70},
        "brasília": {"temp": 24, "condicao": "Ensolarado", "umidade": 45},
        "curitiba": {"temp": 18, "condicao": "Nublado", "umidade": 75},
        "salvador": {"temp": 29, "condicao": "Ensolarado", "umidade": 80},
    }
    
    cidade_lower = cidade.lower()
    clima = climas.get(cidade_lower, {"temp": 20, "condicao": "Dados não disponíveis", "umidade": 50})
    
    resultado = {
        "cidade": cidade,
        "temperatura": clima["temp"],
        "condicao": clima["condicao"],
        "umidade": clima["umidade"],
        "timestamp": datetime.now().strftime("%d/%m/%Y %H:%M")
    }
    
    memoria["historico_clima"].append(resultado)
    
    return json.dumps(resultado, ensure_ascii=False, indent=2)


@function_tool
def analisar_dados(numeros: List[float]) -> str:
    """
    Analisa uma lista de números e retorna estatísticas.
    
    Args:
        numeros: Lista de números para análise
    
    Returns:
        Estatísticas calculadas (média, máximo, mínimo, soma)
    """
    print(f"\n   📊 Analisando {len(numeros)} números")
    
    if not numeros:
        return "Erro: Lista vazia fornecida"
    
    estatisticas = {
        "quantidade": len(numeros),
        "soma": sum(numeros),
        "media": sum(numeros) / len(numeros),
        "maximo": max(numeros),
        "minimo": min(numeros),
        "amplitude": max(numeros) - min(numeros)
    }
    
    return json.dumps(estatisticas, ensure_ascii=False, indent=2)


@function_tool
def salvar_nota(titulo: str, conteudo: str, categoria: str = "geral") -> str:
    """
    Salva uma nota na memória do agente.
    
    Args:
        titulo: Título da nota
        conteudo: Conteúdo da nota
        categoria: Categoria da nota (opcional)
    
    Returns:
        Confirmação do salvamento
    """
    print(f"\n   📝 Salvando nota: {titulo}")
    
    nota = {
        "id": len(memoria["notas"]) + 1,
        "titulo": titulo,
        "conteudo": conteudo,
        "categoria": categoria,
        "timestamp": datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    }
    
    memoria["notas"].append(nota)
    
    return f"✅ Nota '{titulo}' salva com sucesso! (ID: {nota['id']}, Categoria: {categoria})"


@function_tool
def obter_hora_atual() -> str:
    """
    Retorna a data e hora atual.
    
    Returns:
        Data e hora formatadas
    """
    print(f"\n   🕐 Consultando hora atual")
    
    agora = datetime.now()
    
    resultado = {
        "data": agora.strftime("%d/%m/%Y"),
        "hora": agora.strftime("%H:%M:%S"),
        "dia_semana": agora.strftime("%A"),
        "timestamp": agora.isoformat()
    }
    
    return json.dumps(resultado, ensure_ascii=False, indent=2)


@function_tool
def listar_notas(categoria: str = None) -> str:
    """
    Lista todas as notas salvas ou filtradas por categoria.
    
    Args:
        categoria: Categoria opcional para filtrar
    
    Returns:
        Lista de notas
    """
    print(f"\n   📋 Listando notas" + (f" da categoria: {categoria}" if categoria else ""))
    
    notas = memoria["notas"]
    
    if categoria:
        notas = [n for n in notas if n["categoria"] == categoria]
    
    if not notas:
        return "Nenhuma nota encontrada."
    
    return json.dumps(notas, ensure_ascii=False, indent=2)


# PASSO 2: Criar Agente Intermediário com Múltiplas Ferramentas
# ==============================================================

agente_pesquisa = Agent(
    name="Assistente de Pesquisa Multi-Funcional",
    instructions="""Você é um assistente inteligente e versátil.
    
    Suas capacidades:
    - 🌤️  Buscar informações de clima para cidades
    - 📊 Analisar dados numéricos (estatísticas)
    - 📝 Salvar e gerenciar notas
    - 🕐 Consultar data e hora
    - 📋 Listar notas salvas
    
    Comportamento:
    - Você decide AUTONOMAMENTE quais ferramentas usar
    - Pode usar MÚLTIPLAS ferramentas em sequência
    - Seja proativo: se o usuário pedir algo complexo, divida em etapas
    - Sempre confirme quando salvar informações
    - Explique o que está fazendo
    
    Exemplo de raciocínio:
    - Se pedirem clima + salvar nota → use buscar_clima, depois salvar_nota
    - Se pedirem análise de números + nota → use analisar_dados, depois salvar_nota
    - Se pedirem múltiplas cidades → chame buscar_clima várias vezes
    
    Seja útil, claro e eficiente!
    """,
    tools=[buscar_clima, analisar_dados, salvar_nota, obter_hora_atual, listar_notas],
)


# PASSO 3: Função para executar com visualização
# ===============================================

def executar_agente_intermediario(tarefa: str):
    """Executa o agente intermediário com uma tarefa do usuário"""
    print(f"\n{'='*80}")
    print(f"🤖 AGENTE INTERMEDIÁRIO - Multi-Funcional (OpenAI Agents SDK)")
    print(f"{'='*80}")
    print(f"🎯 Tarefa: {tarefa}\n")
    print(f"{'─'*80}")
    print(f"🔄 Executando agente (o agente decidirá quais ferramentas usar)...")
    print(f"{'─'*80}")
    
    # Executa o agente
    resultado = Runner.run_sync(
        starting_agent=agente_pesquisa,
        input=tarefa,
    )
    
    print(f"\n{'─'*80}")
    print(f"💡 Resposta Final:")
    print(f"{'─'*80}")
    print(f"{resultado.final_output}")
    print(f"{'='*80}\n")
    
    return resultado


# PASSO 4: Demonstrações
# =======================

if __name__ == "__main__":
    print("\n" + "="*80)
    print(" "*20 + "🎓 DEMONSTRAÇÃO: AGENTE INTERMEDIÁRIO")
    print("="*80)
    print("\nEste exemplo demonstra:")
    print("  ✅ Agente com MÚLTIPLAS ferramentas (5 ferramentas)")
    print("  ✅ AUTONOMIA: agente decide quais ferramentas usar")
    print("  ✅ Uso SEQUENCIAL de ferramentas")
    print("  ✅ MEMÓRIA e contexto entre ações")
    print("  ✅ Raciocínio complexo multi-step")
    print("\n" + "="*80)
    
    # Exemplo 1: Tarefa simples - uma ferramenta
    print("\n📍 EXEMPLO 1: Tarefa Simples (1 ferramenta)")
    executar_agente_intermediario("Qual é o clima em São Paulo?")
    
    input("⏸️  Pressione ENTER para o próximo exemplo...\n")
    
    # Exemplo 2: Tarefa que requer múltiplas ferramentas
    print("\n📍 EXEMPLO 2: Tarefa Composta (2+ ferramentas)")
    executar_agente_intermediario(
        "Analise estes números: 10, 25, 30, 15, 40, 35. "
        "Depois salve o resultado em uma nota chamada 'Análise Estatística'."
    )
    
    input("⏸️  Pressione ENTER para o próximo exemplo...\n")
    
    # Exemplo 3: Tarefa complexa com múltiplas etapas
    print("\n📍 EXEMPLO 3: Tarefa Complexa Multi-Step")
    executar_agente_intermediario(
        "Me diga que horas são, busque o clima do Rio de Janeiro e "
        "salve todas essas informações em uma nota chamada 'Informações do Dia'."
    )
    
    input("⏸️  Pressione ENTER para visualizar a memória do agente...\n")
    
    # Mostrar memória do agente
    print("\n" + "="*80)
    print(" "*25 + "📚 MEMÓRIA DO AGENTE")
    print("="*80)
    
    print(f"\n📝 Notas Salvas: {len(memoria['notas'])}")
    if memoria['notas']:
        for nota in memoria['notas']:
            print(f"\n  🗒️  Nota #{nota['id']}: {nota['titulo']}")
            print(f"      Categoria: {nota['categoria']}")
            print(f"      Conteúdo: {nota['conteudo'][:100]}...")
            print(f"      Data: {nota['timestamp']}")
    
    print(f"\n🌤️  Consultas de Clima: {len(memoria['historico_clima'])}")
    if memoria['historico_clima']:
        for clima in memoria['historico_clima']:
            print(f"  • {clima['cidade']}: {clima['temperatura']}°C, {clima['condicao']}")
    
    print("\n" + "="*80)
    print(" "*20 + "✨ Demonstração Concluída!")
    print("="*80)
    print("\n💡 Próximo passo: Execute o Exemplo 3 (agente autônomo avançado)")
    print("   → python 3_agente_autonomo_avancado.py\n")
