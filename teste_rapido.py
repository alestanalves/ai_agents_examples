"""
🧪 Script de Teste Rápido - OpenAI Agents SDK
==============================================
Verifica se tudo está configurado corretamente antes da apresentação.
"""

import os
import sys
from dotenv import load_dotenv

def testar_configuracao():
    """Testa se a configuração está correta"""
    print("\n" + "="*70)
    print("🧪 TESTE DE CONFIGURAÇÃO - OpenAI Agents SDK")
    print("="*70 + "\n")
    
    # Teste 1: Verificar imports
    print("1️⃣  Testando imports...")
    try:
        from agents import Agent, Runner, function_tool
        print("   ✅ SDK OpenAI Agents importado com sucesso!")
    except ImportError as e:
        print(f"   ❌ Erro ao importar openai-agents: {e}")
        print("   → Execute: pip install openai-agents")
        return False
    
    # Teste 2: Verificar arquivo .env
    print("\n2️⃣  Testando arquivo .env...")
    if not os.path.exists('.env'):
        print("   ❌ Arquivo .env não encontrado!")
        print("   → Execute: echo 'OPENAI_API_KEY=sk-sua-chave' > .env")
        print("   → Obtenha sua chave em: https://platform.openai.com/api-keys")
        return False
    else:
        print("   ✅ Arquivo .env encontrado!")
    
    # Teste 3: Carregar variáveis de ambiente
    print("\n3️⃣  Testando variáveis de ambiente...")
    load_dotenv()
    api_key = os.getenv("OPENAI_API_KEY")
    
    if not api_key:
        print("   ❌ OPENAI_API_KEY não encontrada no .env!")
        print("   → Adicione OPENAI_API_KEY=sk-sua-chave no arquivo .env")
        return False
    
    if api_key == "sua-chave-aqui":
        print("   ❌ Você precisa substituir 'sua-chave-aqui' pela sua chave real!")
        print("   → Obtenha em: https://platform.openai.com/api-keys")
        return False
    
    if not api_key.startswith("sk-"):
        print("   ⚠️  A chave API parece inválida (deve começar com 'sk-')")
        return False
    
    print(f"   ✅ OPENAI_API_KEY encontrada (sk-...{api_key[-4:]})")
    
    # Teste 4: Verificar arquivos dos exemplos
    print("\n4️⃣  Verificando arquivos dos exemplos...")
    arquivos = [
        "1_agente_simples.py",
        "2_agente_intermediario.py",
        "3_agente_autonomo_avancado.py"
    ]
    
    todos_presentes = True
    for arquivo in arquivos:
        if os.path.exists(arquivo):
            print(f"   ✅ {arquivo}")
        else:
            print(f"   ❌ {arquivo} não encontrado!")
            todos_presentes = False
    
    if not todos_presentes:
        return False
    
    # Sucesso!
    print("\n" + "="*70)
    print("✨ CONFIGURAÇÃO COMPLETA E PRONTA!")
    print("="*70)
    print("\n🎉 Você está pronto para sua apresentação!")
    print("\nExecute os exemplos:")
    print("  • python 1_agente_simples.py")
    print("  • python 2_agente_intermediario.py")
    print("  • python 3_agente_autonomo_avancado.py")
    print("\n" + "="*70 + "\n")
    return True

def testar_exemplo_basico():
    """Executa um teste básico do SDK"""
    print("\n" + "="*70)
    print("🚀 TESTE BÁSICO - OpenAI Agents SDK")
    print("="*70 + "\n")
    
    try:
        from agents import Agent, Runner, function_tool
        
        load_dotenv()
        
        # Criar ferramenta simples
        @function_tool
        def somar(a: float, b: float) -> float:
            """Soma dois números."""
            return a + b
        
        # Criar agente
        agente = Agent(
            name="Calculadora Teste",
            instructions="Use a função somar para calcular.",
            tools=[somar]
        )
        
        print("Testando: Quanto é 7 + 3?\n")
        
        # Executar
        resultado = Runner.run_sync(
            starting_agent=agente,
            input="Quanto é 7 + 3?"
        )
        
        print(f"✅ Resposta do agente: {resultado.final_output}")
        
        print("\n" + "="*70)
        print("✅ TESTE BEM-SUCEDIDO!")
        print("="*70)
        print("\n💡 O SDK OpenAI Agents está funcionando perfeitamente!")
        print("   Você está pronto para executar os exemplos completos.\n")
        
        return True
        
    except Exception as e:
        print(f"\n❌ Erro durante o teste: {e}")
        print("\nPossíveis causas:")
        print("  • Chave API inválida ou sem créditos")
        print("  • Problema de conexão com internet")
        print("  • SDK não instalado corretamente")
        print("\nSolução:")
        print("  1. Verifique sua chave API")
        print("  2. Confirme que tem créditos: https://platform.openai.com/usage")
        print("  3. Reinstale: pip install openai-agents --upgrade\n")
        return False

if __name__ == "__main__":
    # Executar teste de configuração
    if testar_configuracao():
        # Se passou, perguntar sobre teste básico
        resposta = input("\n🔬 Deseja executar um teste básico do SDK? (s/n): ")
        if resposta.lower() in ['s', 'sim', 'y', 'yes']:
            testar_exemplo_basico()
        else:
            print("\n✨ Ótimo! Você está pronto para começar!")
    else:
        print("\n❌ Corrija os problemas acima antes de continuar.")
        sys.exit(1)
