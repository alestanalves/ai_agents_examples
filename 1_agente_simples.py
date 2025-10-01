"""
EXEMPLO 1: AGENTE SIMPLES - Assistente de Matemática
=====================================================
Este é um agente básico usando o SDK OpenAI Agents para produção.
Demonstra o conceito fundamental de um agente com ferramentas (tools).

Documentação: https://openai.github.io/openai-agents-python/
"""

import os
from dotenv import load_dotenv
from agents import Agent, Runner, function_tool

# Carrega variáveis de ambiente
load_dotenv()

# PASSO 1: Definir ferramentas usando @function_tool
# ====================================================
# O decorador @function_tool transforma funções Python em ferramentas
# que o agente pode usar automaticamente

@function_tool
def calcular(operacao: str, a: float, b: float) -> float:
    """
    Realiza operações matemáticas básicas.
    
    Args:
        operacao: Tipo de operação ('adicao', 'subtracao', 'multiplicacao', 'divisao')
        a: Primeiro número
        b: Segundo número
    
    Returns:
        Resultado da operação
    """
    print(f"\n🔧 Ferramenta chamada: calcular")
    print(f"   Operação: {operacao}")
    print(f"   Valores: {a} e {b}")
    
    if operacao == "adicao":
        resultado = a + b
    elif operacao == "subtracao":
        resultado = a - b
    elif operacao == "multiplicacao":
        resultado = a * b
    elif operacao == "divisao":
        if b == 0:
            return "Erro: divisão por zero não é permitida"
        resultado = a / b
    else:
        return f"Erro: operação '{operacao}' não reconhecida"
    
    print(f"   Resultado: {resultado}\n")
    return resultado


# PASSO 2: Criar o Agente
# ========================
# O Agent é configurado com:
# - name: Nome identificador
# - instructions: Como o agente deve se comportar
# - tools: Lista de ferramentas disponíveis

agente_calculadora = Agent(
    name="Assistente de Matemática",
    instructions="""Você é um assistente matemático especializado.
    
    Suas responsabilidades:
    - Ajudar com operações matemáticas básicas
    - Usar a ferramenta 'calcular' sempre que necessário
    - Explicar os resultados de forma clara
    - Ser educado e prestativo
    
    Sempre que receber uma pergunta matemática, identifique:
    1. Qual operação fazer (adição, subtração, multiplicação, divisão)
    2. Quais são os números envolvidos
    3. Use a ferramenta calcular com os parâmetros corretos
    """,
    tools=[calcular],  # Ferramentas disponíveis para este agente
)


# PASSO 3: Função para executar o agente
# =======================================

def executar_agente(pergunta: str):
    """Executa o agente com uma pergunta do usuário"""
    print(f"\n{'='*70}")
    print(f"🤖 AGENTE SIMPLES - Assistente de Matemática (OpenAI Agents SDK)")
    print(f"{'='*70}")
    print(f"❓ Pergunta: {pergunta}\n")
    
    # Runner.run_sync executa o agente de forma síncrona
    resultado = Runner.run_sync(
        starting_agent=agente_calculadora,
        input=pergunta,
    )
    
    print(f"💡 Resposta Final:\n{resultado.final_output}")
    print(f"{'='*70}\n")
    
    return resultado


# PASSO 4: Exemplos de uso
# =========================

if __name__ == "__main__":
    print("\n" + "="*70)
    print(" "*15 + "🎓 DEMONSTRAÇÃO: AGENTE SIMPLES")
    print("="*70)
    print("\nEste exemplo demonstra:")
    print("  ✅ Como criar um agente usando o SDK OpenAI Agents")
    print("  ✅ Como definir ferramentas com @function_tool")
    print("  ✅ Como o agente decide quando usar ferramentas")
    print("  ✅ Fluxo básico: Pergunta → Ferramenta → Resposta")
    print("\n" + "="*70)
    
    # Exemplo 1: Adição simples
    executar_agente("Quanto é 150 + 275?")
    
    input("⏸️  Pressione ENTER para o próximo exemplo...\n")
    
    # Exemplo 2: Divisão
    executar_agente("Qual o resultado de 100 dividido por 4?")
    
    input("⏸️  Pressione ENTER para o próximo exemplo...\n")
    
    # Exemplo 3: Operação composta (o agente precisa raciocinar)
    executar_agente("Multiplique 15 por 8 e depois subtraia 20 do resultado")
    
    print("\n" + "="*70)
    print(" "*20 + "✨ Demonstração Concluída!")
    print("="*70)
    print("\n💡 Próximo passo: Execute o Exemplo 2 (agente intermediário)")
    print("   → python 2_agente_intermediario.py\n")
