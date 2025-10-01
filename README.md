# 🤖 Agentes Autônomos com OpenAI Agents SDK

Três exemplos progressivos de agentes autônomos usando o **SDK oficial OpenAI Agents** para produção.

> 📚 **Documentação Oficial**: https://openai.github.io/openai-agents-python/

## 🎯 Por Que Este SDK?

O **OpenAI Agents SDK** é a ferramenta oficial para construir agentes de IA em **produção**, oferecendo:

- ✅ **@function_tool**: Decorador simples para criar ferramentas
- ✅ **Agent**: Abstração de alto nível para agentes
- ✅ **Runner**: Execução síncrona e assíncrona
- ✅ **Handoffs**: Transferência automática entre agentes
- ✅ **Multi-agente**: Sistemas complexos com agentes especializados

## 📦 Estrutura

```
agents_exemplos/
│
├── 1_agente_simples.py           # Agente básico com 1 ferramenta
├── 2_agente_intermediario.py     # Agente com múltiplas ferramentas
├── 3_agente_autonomo_avancado.py # Sistema multi-agente com handoffs
│
├── README.md                      # Este arquivo
├── GUIA_RAPIDO.md                # Guia para apresentação
├── requirements.txt               # Dependências
├── teste_rapido.py               # Script de teste
└── setup_e_teste.sh              # Setup automatizado
```

## 🚀 Instalação Rápida

### 1. Instalar dependências

```bash
pip install -r requirements.txt
```

### 2. Configurar chave API

Crie arquivo `.env`:

```bash
echo "OPENAI_API_KEY=sk-sua-chave-aqui" > .env
```

Obtenha sua chave em: https://platform.openai.com/api-keys

### 3. Testar configuração

```bash
python teste_rapido.py
```

### 4. Executar exemplos

```bash
python 1_agente_simples.py
python 2_agente_intermediario.py
python 3_agente_autonomo_avancado.py
```

## 📚 Os Três Exemplos

### 1️⃣ Agente Simples - Assistente de Matemática

**Arquivo**: `1_agente_simples.py`

**Conceitos demonstrados**:
- Criação de ferramenta com `@function_tool`
- Definição de agente com `Agent()`
- Execução com `Runner.run_sync()`

**Código-chave**:
```python
from agents import Agent, Runner, function_tool

@function_tool
def calcular(operacao: str, a: float, b: float) -> float:
    """Realiza operações matemáticas."""
    # implementação
    return resultado

agente = Agent(
    name="Calculadora",
    instructions="Você é um assistente matemático...",
    tools=[calcular]
)

resultado = Runner.run_sync(
    starting_agent=agente,
    input="Quanto é 10 + 5?"
)
```

**Para quê**: Introdução aos conceitos básicos (10 min)

---

### 2️⃣ Agente Intermediário - Multi-Funcional

**Arquivo**: `2_agente_intermediario.py`

**Conceitos demonstrados**:
- Múltiplas ferramentas (5 ferramentas diferentes)
- Autonomia na escolha de ferramentas
- Memória entre ações
- Processamento de dados complexos

**Ferramentas incluídas**:
- `buscar_clima()` - Informações meteorológicas
- `analisar_dados()` - Estatísticas de números
- `salvar_nota()` - Gerenciamento de notas
- `obter_hora_atual()` - Data e hora
- `listar_notas()` - Consultar notas

**Código-chave**:
```python
agente = Agent(
    name="Assistente Multi-Funcional",
    instructions="Você decide autonomamente quais ferramentas usar...",
    tools=[buscar_clima, analisar_dados, salvar_nota, obter_hora_atual, listar_notas]
)
```

**Para quê**: Demonstrar autonomia e coordenação (10 min)

---

### 3️⃣ Agente Autônomo Avançado - Sistema Multi-Agente

**Arquivo**: `3_agente_autonomo_avancado.py`

**Conceitos demonstrados**:
- **Sistema multi-agente** com 4 agentes especializados
- **Handoffs** (transferências) entre agentes
- Memória compartilhada entre agentes
- Coordenação autônoma
- Planejamento estratégico

**Arquitetura**:
```
Coordenador Principal
    ├─→ Planejador Estratégico (criar_plano, avaliar_progresso)
    ├─→ Pesquisador (pesquisar_topico)
    └─→ Analista (analisar_informacao, tomar_decisao)
```

**Código-chave**:
```python
# Agentes especializados
agente_planejamento = Agent(name="Planejador", tools=[...])
agente_pesquisa = Agent(name="Pesquisador", tools=[...])
agente_analise = Agent(name="Analista", tools=[...])

# Coordenador com handoffs
agente_coordenador = Agent(
    name="Coordenador",
    instructions="Você coordena múltiplos agentes...",
    handoffs=[agente_planejamento, agente_pesquisa, agente_analise]
)

# Sistema decide automaticamente qual agente usar!
resultado = Runner.run_sync(
    starting_agent=agente_coordenador,
    input="Crie um plano sobre IA..."
)
```

**Para quê**: Mostrar sistema completo de produção (15 min)

---

## 🎓 Comparação Progressiva

| Característica | Exemplo 1 🟢 | Exemplo 2 🟡 | Exemplo 3 🔴 |
|----------------|--------------|--------------|--------------|
| **Ferramentas** | 1 | 5 | 7+ |
| **Agentes** | 1 | 1 | 4 (multi-agente) |
| **Autonomia** | Baixa | Média | Alta |
| **Handoffs** | ❌ | ❌ | ✅ |
| **Planejamento** | ❌ | ❌ | ✅ |
| **Memória** | ❌ | Curto prazo | Compartilhada |
| **Coordenação** | ❌ | ❌ | ✅ |
| **Complexidade** | Básico | Intermediário | Avançado |

## 🔑 Conceitos-Chave do SDK

### 1. `@function_tool`

Transforma funções Python em ferramentas que agentes podem usar:

```python
@function_tool
def minha_ferramenta(parametro: str) -> str:
    """Descrição da ferramenta - o agente lê isso!"""
    return resultado
```

### 2. `Agent()`

Define um agente com:
- `name`: Nome identificador
- `instructions`: Como o agente deve se comportar
- `tools`: Lista de ferramentas disponíveis
- `handoffs`: Outros agentes para transferir tarefas

### 3. `Runner.run_sync()`

Executa o agente de forma síncrona:

```python
resultado = Runner.run_sync(
    starting_agent=meu_agente,
    input="Tarefa do usuário"
)
```

### 4. `handoffs`

Permite que um agente transfira tarefas para outros agentes especializados:

```python
coordenador = Agent(
    name="Coordenador",
    handoffs=[agente1, agente2, agente3]
)
# O coordenador decide automaticamente para qual agente transferir!
```

## 💡 Para Apresentações

### Estrutura Sugerida (50 min)

1. **Introdução (5 min)**
   - O que são agentes autônomos?
   - Por que usar o SDK OpenAI Agents?

2. **Exemplo 1 - Fundamentos (10 min)**
   - Execute ao vivo
   - Mostre @function_tool
   - Explique Agent e Runner

3. **Exemplo 2 - Autonomia (10 min)**
   - Execute ao vivo
   - Destaque decisão autônoma
   - Mostre múltiplas ferramentas

4. **Exemplo 3 - Produção (15 min)**
   - Execute ao vivo
   - Explique handoffs
   - Mostre coordenação multi-agente

5. **Discussão (10 min)**
   - Aplicações práticas
   - Próximos passos

### Pontos-Chave para Destacar

✅ **SDK Oficial**: Produção-ready, não apenas protótipo
✅ **Simplicidade**: `@function_tool` torna tudo mais fácil
✅ **Handoffs**: Recurso killer para sistemas complexos
✅ **Multi-agente**: Escalável e modular

## 🛠️ Desenvolvimento

### Criar Nova Ferramenta

```python
@function_tool
def minha_nova_ferramenta(parametro: tipo) -> tipo_retorno:
    """
    Descrição clara do que a ferramenta faz.
    
    Args:
        parametro: Descrição do parâmetro
    
    Returns:
        Descrição do retorno
    """
    # implementação
    return resultado
```

### Criar Novo Agente

```python
novo_agente = Agent(
    name="Nome do Agente",
    instructions="""Instruções claras sobre:
    - O que o agente faz
    - Como deve se comportar
    - Quando usar cada ferramenta
    """,
    tools=[ferramenta1, ferramenta2],
    handoffs=[outro_agente] if necessário
)
```

### Executar com Contexto

```python
resultado = Runner.run_sync(
    starting_agent=agente,
    input="Tarefa do usuário",
    context_variables={"user_id": 123}  # Opcional
)
```

## 📊 Aplicações Reais

### 1. Atendimento ao Cliente
```python
agente_triagem = Agent(
    handoffs=[agente_vendas, agente_suporte, agente_tecnico]
)
# Cliente descreve problema → Sistema roteia automaticamente
```

### 2. Análise de Dados
```python
agente_analista = Agent(
    tools=[buscar_dados, processar, visualizar, gerar_relatorio]
)
# "Analise vendas do Q1" → Agente coordena todas as etapas
```

### 3. Automação de Tarefas
```python
agente_assistente = Agent(
    tools=[enviar_email, agendar_reuniao, criar_documento]
)
# "Agende reunião com João" → Agente executa autonomamente
```

## ⚠️ Boas Práticas

### ✅ Faça

- Use type hints nas ferramentas
- Escreva docstrings detalhadas
- Dê instruções claras aos agentes
- Use handoffs para especialização
- Teste cada ferramenta isoladamente

### ❌ Evite

- Ferramentas muito genéricas
- Instruções ambíguas
- Muitas ferramentas em um agente (use handoffs)
- Ferramentas sem tratamento de erros

## 📖 Recursos

- **Docs Oficiais**: https://openai.github.io/openai-agents-python/
- **GitHub**: https://github.com/openai/openai-agents-python
- **OpenAI Cookbook**: https://cookbook.openai.com/
- **API Reference**: https://platform.openai.com/docs

## 🐛 Troubleshooting

### Erro: Module 'agents' not found
```bash
pip install openai-agents
```

### Erro: Invalid API Key
```bash
# Verifique .env
cat .env
# Deve mostrar: OPENAI_API_KEY=sk-...
```

### Agente não usa ferramenta
- Verifique a docstring da ferramenta
- Melhore as instruções do agente
- Certifique-se que a ferramenta está na lista `tools`

## 🎯 Próximos Passos

Depois de dominar estes exemplos:

1. **Integre APIs reais**
   - APIs de clima, busca, databases
   
2. **Adicione persistência**
   - Salve conversas em banco de dados
   - Implemente memória de longo prazo

3. **Escale o sistema**
   - Adicione mais agentes especializados
   - Implemente filas de tarefas
   - Monitore performance

4. **Deploy em produção**
   - Containerize com Docker
   - Configure CI/CD
   - Implemente logging e monitoring

---

**Desenvolvido para apresentação educacional sobre Agentes Autônomos**

*Boa sorte com sua apresentação! 🚀*
