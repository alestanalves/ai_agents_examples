"""
EXEMPLO 3: AGENTE AUTÔNOMO AVANÇADO - Sistema Multi-Agente com Handoffs
========================================================================
Sistema multi-agente completo demonstrando:
- Múltiplos agentes especializados
- Handoffs (transferência) entre agentes
- Planejamento e coordenação
- Memória compartilhada

Documentação: https://openai.github.io/openai-agents-python/
"""

import os
from dotenv import load_dotenv
from agents import Agent, Runner, function_tool
from datetime import datetime
from typing import List, Dict
import json

load_dotenv()

# Sistema de memória compartilhada
class SistemaMemoria:
    def __init__(self):
        self.planos = []
        self.conhecimento = {}
        self.decisoes = []
        self.aprendizados = {}
    
    def adicionar_plano(self, plano: Dict):
        self.planos.append({**plano, "timestamp": datetime.now().isoformat()})
    
    def adicionar_conhecimento(self, categoria: str, info):
        if categoria not in self.conhecimento:
            self.conhecimento[categoria] = []
        self.conhecimento[categoria].append({"info": info, "timestamp": datetime.now().isoformat()})
    
    def aprender(self, categoria: str, aprendizado: str):
        if categoria not in self.aprendizados:
            self.aprendizados[categoria] = []
        self.aprendizados[categoria].append(aprendizado)

memoria_sistema = SistemaMemoria()

# FERRAMENTAS - Agente de Planejamento
@function_tool
def criar_plano_acao(objetivo: str, passos: List[str]) -> str:
    """Cria um plano de ação detalhado."""
    print(f"\n   📋 Criando plano: {objetivo}")
    plano = {"id": len(memoria_sistema.planos) + 1, "objetivo": objetivo, "passos": passos}
    memoria_sistema.adicionar_plano(plano)
    return f"✅ Plano criado! Objetivo: {objetivo}\nPassos: " + "\n".join(f"{i}. {p}" for i, p in enumerate(passos, 1))

@function_tool
def avaliar_progresso(objetivo: str, acoes: List[str]) -> str:
    """Avalia progresso em direção ao objetivo."""
    print(f"\n   📊 Avaliando progresso")
    total = len(acoes)
    progresso = min(90, total * 15)
    return json.dumps({"objetivo": objetivo, "progresso": progresso, "acoes": total}, ensure_ascii=False)

# FERRAMENTAS - Agente de Pesquisa
@function_tool
def pesquisar_topico(topico: str) -> str:
    """Pesquisa informações sobre um tópico."""
    print(f"\n   🔍 Pesquisando: {topico}")
    
    base = {
        "inteligencia artificial": {
            "def": "Campo da computação focado em simular inteligência humana",
            "apps": ["Assistentes virtuais", "Análise dados", "Automação"],
            "tendencias": ["IA generativa", "LLMs", "Agentes autônomos"]
        },
        "agentes autonomos": {
            "def": "Sistemas de IA que operam independentemente",
            "caract": ["Decisão autônoma", "Planejamento", "Aprendizado"],
            "exemplos": ["Chatbots avançados", "Robôs", "Sistemas recomendação"]
        }
    }
    
    info = base.get(topico.lower(), {"def": f"Info sobre {topico}", "nota": "Base limitada"})
    memoria_sistema.adicionar_conhecimento(topico, info)
    return json.dumps(info, ensure_ascii=False, indent=2)

# FERRAMENTAS - Agente de Análise
@function_tool
def analisar_informacao(dados: str, tipo: str) -> str:
    """Analisa informações."""
    print(f"\n   🔬 Analisando - Tipo: {tipo}")
    
    if tipo == "resumir":
        return json.dumps({"resumo": dados[:150] + "...", "palavras": len(dados.split())}, ensure_ascii=False)
    elif tipo == "extrair_pontos":
        pontos = [l.strip() for l in dados.split('\n') if l.strip()][:5]
        return json.dumps({"pontos_chave": pontos}, ensure_ascii=False)
    return json.dumps({"resultado": "Análise concluída"}, ensure_ascii=False)

@function_tool
def tomar_decisao(pergunta: str, opcoes: List[str], criterios: List[str]) -> str:
    """Toma decisão baseada em critérios."""
    print(f"\n   🤔 Decidindo: {pergunta}")
    decisao = {"pergunta": pergunta, "decisao": opcoes[0], "criterios": criterios}
    memoria_sistema.decisoes.append(decisao)
    return json.dumps(decisao, ensure_ascii=False, indent=2)

# FERRAMENTAS - Memória
@function_tool
def salvar_aprendizado(categoria: str, aprendizado: str) -> str:
    """Salva aprendizado na memória."""
    print(f"\n   🧠 Salvando aprendizado: {categoria}")
    memoria_sistema.aprender(categoria, aprendizado)
    return f"✅ Aprendizado salvo em '{categoria}'"

# AGENTES ESPECIALIZADOS
agente_planejamento = Agent(
    name="Planejador Estratégico",
    instructions="""Você cria PLANOS DETALHADOS.
    
Use:
- criar_plano_acao: criar planos estruturados
- avaliar_progresso: medir andamento
    
Seja metódico e organize bem os passos!""",
    tools=[criar_plano_acao, avaliar_progresso, salvar_aprendizado],
)

agente_pesquisa = Agent(
    name="Pesquisador",
    instructions="""Você PESQUISA INFORMAÇÕES.
    
Use:
- pesquisar_topico: buscar conhecimento
- salvar_aprendizado: registrar descobertas
    
Seja minucioso e organize os resultados!""",
    tools=[pesquisar_topico, salvar_aprendizado],
)

agente_analise = Agent(
    name="Analista",
    instructions="""Você ANALISA e DECIDE.
    
Use:
- analisar_informacao: processar dados
- tomar_decisao: decisões complexas
- salvar_aprendizado: registrar insights
    
Seja analítico e fundamentado!""",
    tools=[analisar_informacao, tomar_decisao, salvar_aprendizado],
)

# COORDENADOR PRINCIPAL
agente_coordenador = Agent(
    name="Coordenador Principal",
    instructions="""Você COORDENA o sistema multi-agente.
    
Agentes disponíveis:

1. 📋 Planejador Estratégico
   Para: criar planos, estruturar tarefas

2. 🔍 Pesquisador
   Para: buscar informações sobre tópicos

3. 🔬 Analista
   Para: analisar dados, tomar decisões

Processo:
1. Analise o objetivo
2. Escolha agente(s) apropriado(s)
3. Transfira (handoff) quando necessário
4. Sintetize resultados

Seja um líder eficaz!""",
    handoffs=[agente_planejamento, agente_pesquisa, agente_analise],
)

# EXECUÇÃO
def executar_sistema(objetivo: str):
    """Executa o sistema multi-agente"""
    print(f"\n{'='*90}")
    print(f"🧠 SISTEMA MULTI-AGENTE (OpenAI Agents SDK)")
    print(f"{'='*90}")
    print(f"\n🎯 Objetivo: {objetivo}\n")
    print(f"{'─'*90}")
    print(f"⚙️  Sistema iniciado - Coordenador analisando...")
    print(f"{'─'*90}\n")
    
    resultado = Runner.run_sync(starting_agent=agente_coordenador, input=objetivo)
    
    print(f"\n{'─'*90}")
    print(f"✅ RESULTADO FINAL")
    print(f"{'─'*90}")
    print(f"{resultado.final_output}")
    print(f"{'='*90}\n")
    return resultado

def mostrar_estado():
    """Mostra estado do sistema"""
    print(f"\n{'='*90}")
    print(f"📊 ESTADO DO SISTEMA")
    print(f"{'='*90}")
    print(f"\n📈 Estatísticas:")
    print(f"   • Planos: {len(memoria_sistema.planos)}")
    print(f"   • Decisões: {len(memoria_sistema.decisoes)}")
    print(f"   • Categorias conhecimento: {len(memoria_sistema.conhecimento)}")
    print(f"   • Categorias aprendizado: {len(memoria_sistema.aprendizados)}")
    
    if memoria_sistema.planos:
        print(f"\n📋 Planos:")
        for p in memoria_sistema.planos:
            print(f"   • {p.get('objetivo', 'N/A')} ({len(p.get('passos', []))} passos)")
    
    if memoria_sistema.aprendizados:
        print(f"\n🧠 Aprendizados:")
        for cat, aprend in memoria_sistema.aprendizados.items():
            print(f"   • {cat}: {len(aprend)} itens")
    
    print(f"\n{'='*90}\n")

if __name__ == "__main__":
    print("\n" + "="*90)
    print(" "*20 + "🎓 DEMONSTRAÇÃO: SISTEMA MULTI-AGENTE")
    print("="*90)
    print("\nDemonstra:")
    print("  ✅ 4 agentes especializados")
    print("  ✅ Handoffs entre agentes")
    print("  ✅ Coordenação autônoma")
    print("  ✅ Memória compartilhada")
    print("\n" + "="*90)
    
    print("\n📍 EXEMPLO 1: Pesquisa e Análise")
    executar_sistema("Pesquise sobre inteligência artificial e me dê um resumo dos pontos principais.")
    
    input("⏸️  ENTER para ver estado...\n")
    mostrar_estado()
    
    input("⏸️  ENTER para próximo exemplo...\n")
    
    print("\n📍 EXEMPLO 2: Planejamento")
    executar_sistema("Crie um plano para desenvolver um chatbot usando OpenAI Agents SDK.")
    
    input("⏸️  ENTER para estado final...\n")
    mostrar_estado()
    
    print("="*90)
    print(" "*25 + "✨ Demonstração Completa!")
    print("="*90 + "\n")

