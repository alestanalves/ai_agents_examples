# 🚀 COMECE AQUI - Agentes Autônomos com OpenAI SDK

## 📋 O Que Você Tem

Três exemplos progressivos de agentes autônomos usando o **SDK oficial OpenAI Agents** para produção.

```
agents_exemplos/
│
├── 🟢 1_agente_simples.py           # Exemplo básico (10 min apresentação)
├── 🟡 2_agente_intermediario.py     # Autonomia e múltiplas ferramentas (10 min)
├── 🔴 3_agente_autonomo_avancado.py # Sistema multi-agente (15 min)
│
├── 📖 README.md                      # Documentação completa
├── ⚡ GUIA_RAPIDO.md                # Guia para apresentação
├── 🎤 SLIDES.md                     # Conteúdo para slides
├── 🔧 EXEMPLOS_EXTENSAO.md          # Como estender para produção
│
├── 🧪 teste_rapido.py               # Testar configuração
├── ⚙️  setup_e_teste.sh             # Setup automatizado
└── 📦 requirements.txt              # Dependências
```

## ⚡ Início Ultra-Rápido (5 minutos)

### 1. Instalar
```bash
cd /home/alestan/codes/agents_exemplos
pip install -r requirements.txt
```

### 2. Configurar API Key
```bash
echo "OPENAI_API_KEY=sk-sua-chave-aqui" > .env
```
> 🔑 Obtenha em: https://platform.openai.com/api-keys

### 3. Testar
```bash
python teste_rapido.py
```

### 4. Executar Exemplos
```bash
python 1_agente_simples.py          # Básico
python 2_agente_intermediario.py     # Intermediário  
python 3_agente_autonomo_avancado.py # Avançado
```

## 🎯 Diferencial: OpenAI Agents SDK

### ❌ Antes (Chat Completions + Function Calling)
```python
# Muito código boilerplate
response = client.chat.completions.create(...)
if response.tool_calls:
    for tool_call in response.tool_calls:
        function_name = tool_call.function.name
        function_args = json.loads(...)
        # Executar manualmente, gerenciar estado, etc.
```

### ✅ Agora (OpenAI Agents SDK)
```python
from agents import Agent, Runner, function_tool

@function_tool
def minha_ferramenta(param: str) -> str:
    """Descrição clara da ferramenta."""
    return resultado

agente = Agent(
    name="Meu Agente",
    instructions="Como se comportar...",
    tools=[minha_ferramenta]
)

resultado = Runner.run_sync(
    starting_agent=agente,
    input="Tarefa do usuário"
)
# Pronto! O SDK gerencia tudo automaticamente
```

## 🌟 Recursos Killer

### 1. @function_tool - Simplicidade Máxima
```python
@function_tool
def calcular(a: float, b: float) -> float:
    """O agente lê esta descrição!"""
    return a + b

# Automaticamente vira uma ferramenta que o agente pode usar
```

### 2. Handoffs - Multi-Agente Fácil
```python
# Agentes especializados
agente_vendas = Agent(name="Vendas", tools=[...])
agente_suporte = Agent(name="Suporte", tools=[...])

# Coordenador que decide para quem transferir
coordenador = Agent(
    name="Atendimento",
    handoffs=[agente_vendas, agente_suporte]
)

# O sistema decide automaticamente qual agente usar!
Runner.run_sync(starting_agent=coordenador, input="...")
```

### 3. Instruções em Linguagem Natural
```python
Agent(
    name="Analista",
    instructions="""Você é um analista de dados.
    
    Quando receber dados:
    1. Primeiro valide os dados
    2. Depois analise estatísticas
    3. Por fim, gere insights
    
    Use a ferramenta X para Y.
    Seja sempre preciso e objetivo.
    """
)
```

## 📊 Progressão dos Exemplos

| | Exemplo 1 🟢 | Exemplo 2 🟡 | Exemplo 3 🔴 |
|---|---|---|---|
| **Conceito** | Function calling básico | Autonomia | Multi-agente |
| **Ferramentas** | 1 | 5 | 7+ |
| **Agentes** | 1 | 1 | 4 |
| **Handoffs** | ❌ | ❌ | ✅ |
| **Tempo demo** | 5 min | 7 min | 10 min |
| **Nível** | Iniciante | Intermediário | Avançado |

## 🎓 Para Sua Apresentação

### Estrutura Sugerida (50 min total)

**Introdução (10 min)**
- O que são agentes autônomos?
- Por que OpenAI Agents SDK? (vs. function calling manual)
- Visão geral dos 3 exemplos

**Exemplo 1 - LIVE (10 min)**
- Executar ao vivo: `python 1_agente_simples.py`
- Explicar: @function_tool, Agent, Runner
- Mostrar o código da ferramenta
- Destacar: simplicidade vs. abordagem anterior

**Exemplo 2 - LIVE (10 min)**
- Executar ao vivo: `python 2_agente_intermediario.py`
- Destacar: agente decidindo sozinho qual ferramenta usar
- Mostrar: múltiplas ferramentas, iterações, memória
- Comparar com Exemplo 1

**Exemplo 3 - LIVE (15 min)**
- Executar ao vivo: `python 3_agente_autonomo_avancado.py`
- Explicar: arquitetura multi-agente
- Demonstrar: handoffs automáticos
- Mostrar: estado do sistema, memória compartilhada
- Este é o "wow moment"! 🎆

**Conclusão (5 min)**
- Aplicações reais (e-commerce, suporte, análise)
- Como estender (EXEMPLOS_EXTENSAO.md)
- Perguntas

### 💡 Dicas de Apresentação

✅ **Faça**
- Execute os exemplos ao vivo (mais impactante!)
- Mostre o código junto (split screen)
- Pause para explicar cada ferramenta
- Use o exemplo 3 como clímax

✅ **Destaque**
- Diferença entre chatbot e agente
- Poder dos handoffs (transferências)
- Produção-ready, não protótipo
- Código limpo e simples

✅ **Interaja**
- "Que ferramenta vocês dariam para um agente?"
- "Onde vocês usariam isso?"
- Peça sugestões de tarefas para os agentes

## 📖 Leitura Recomendada

**Antes da apresentação:**
1. `README.md` - Entender conceitos principais
2. `GUIA_RAPIDO.md` - Estrutura da apresentação
3. Execute cada exemplo 2-3 vezes

**Para a audiência depois:**
1. `SLIDES.md` - Conteúdo para slides
2. `EXEMPLOS_EXTENSAO.md` - Como estender

## 🔧 Solução de Problemas

### "Module 'agents' not found"
```bash
pip install openai-agents
```

### "Invalid API Key"
- Verifique `.env`
- Confirme que a chave começa com `sk-`
- Teste em: https://platform.openai.com/playground

### "Rate limit exceeded"
- Aguarde 1 minuto
- Reduza frequência de testes
- Verifique limites em: https://platform.openai.com/usage

### Agente não usa ferramenta esperada
- Melhore a docstring da ferramenta
- Seja mais específico nas instruções do agente
- Verifique se a ferramenta está na lista `tools=[...]`

## 🎯 Próximos Passos Após a Apresentação

### Para os alunos:
1. Clonar/baixar este repositório
2. Executar os 3 exemplos
3. Modificar uma ferramenta
4. Criar um agente próprio
5. Estudar `EXEMPLOS_EXTENSAO.md`

### Para você:
1. Compartilhar repositório com a turma
2. Criar exercício prático
3. Propor projeto final (ex: chatbot para campus)

## 📚 Recursos

- **Docs oficiais**: https://openai.github.io/openai-agents-python/
- **GitHub SDK**: https://github.com/openai/openai-agents-python
- **OpenAI Cookbook**: https://cookbook.openai.com/
- **Community**: https://community.openai.com/

## ✅ Checklist Pré-Apresentação

- [ ] Testei os 3 exemplos
- [ ] Tenho créditos na conta OpenAI
- [ ] Internet funcionando
- [ ] Terminal em fonte grande
- [ ] Código aberto no editor
- [ ] README aberto em outra aba
- [ ] Água por perto 😊
- [ ] Backup: prints das saídas dos exemplos

---

## 🎉 Você Está Pronto!

Estes exemplos demonstram:
- ✅ **Conceitos fundamentais** de agentes autônomos
- ✅ **SDK oficial** da OpenAI para produção
- ✅ **Progressão clara** do simples ao avançado
- ✅ **Código limpo** e bem documentado
- ✅ **Aplicável** em projetos reais

**Boa sorte com sua apresentação! 🚀**

*Qualquer dúvida, consulte os arquivos de documentação ou a documentação oficial do SDK.*

