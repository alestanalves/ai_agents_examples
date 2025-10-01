# 🤖 Agentes Autônomos com OpenAI
## Uma Jornada do Simples ao Avançado

---

## 👋 Apresentação

**Tema**: Agentes Autônomos com IA

**Objetivo**: Entender como construir agentes que pensam, planejam e agem de forma autônoma

**Exemplos**: 3 demonstrações progressivas ao vivo

---

## 🤔 O Que É Um Agente Autônomo?

### Chatbot Tradicional
```
Usuário: "Qual o clima?"
Bot: "Não sei, sou apenas um assistente de texto"
```

### Agente Autônomo
```
Usuário: "Qual o clima?"
Agente: [Decide usar ferramenta de clima]
        [Busca clima da localização do usuário]
        [Retorna] "Está 22°C e parcialmente nublado"
```

---

## 🆚 Chatbot vs Agente

| Característica | Chatbot | Agente Autônomo |
|----------------|---------|-----------------|
| **Capacidade** | Responde texto | Executa ações |
| **Ferramentas** | Nenhuma | Múltiplas |
| **Decisão** | Pré-programada | Autônoma |
| **Planejamento** | Não | Sim |
| **Aprendizado** | Não | Sim |

---

## 🧩 Componentes de um Agente

1. **LLM (Cérebro)**: GPT-4, Claude, etc.
2. **Ferramentas (Mãos)**: Funções que o agente pode executar
3. **Memória (Experiência)**: Contexto e aprendizados
4. **Planejamento (Estratégia)**: Como alcançar objetivos
5. **Avaliação (Auto-crítica)**: Medir progresso

---

## 📚 Nossa Jornada

### Exemplo 1: Agente Simples 🟢
- Uma ferramenta
- Fluxo linear
- Fundamentos

### Exemplo 2: Agente Intermediário 🟡
- Múltiplas ferramentas
- Decisão autônoma
- Iterações

### Exemplo 3: Agente Avançado 🔴
- Planejamento
- Memória
- Auto-avaliação

---

## 🟢 EXEMPLO 1: Agente Simples

### Conceito: Function Calling

```python
tools = [{
    "type": "function",
    "function": {
        "name": "calcular",
        "description": "Realiza operações matemáticas",
        "parameters": {
            "operacao": ["adição", "subtração", ...],
            "a": "número",
            "b": "número"
        }
    }
}]
```

---

## 🟢 Demo 1: Assistente de Matemática

**[EXECUTAR AO VIVO]**

```bash
python 1_agente_simples.py
```

**Observar**:
1. Como o agente identifica que precisa de uma ferramenta
2. Argumentos que ele escolhe
3. Resposta final formatada

---

## 🟢 O Que Aprendemos?

✅ **Function Calling**: LLM chama funções

✅ **Descrições claras**: São críticas para o agente decidir

✅ **Fluxo básico**: Pergunta → Ferramenta → Resposta

**Limitação**: Só resolve matemática simples

---

## 🟡 EXEMPLO 2: Agente Intermediário

### Evolução: Autonomia

- ✅ 4 ferramentas diferentes
- ✅ Agente decide qual usar
- ✅ Pode usar múltiplas em sequência
- ✅ Mantém contexto

---

## 🟡 Ferramentas Disponíveis

1. **buscar_clima()** - Informações meteorológicas
2. **analisar_dados()** - Estatísticas de números
3. **salvar_nota()** - Memória de curto prazo
4. **obter_hora_atual()** - Data e hora

**Diferencial**: Agente escolhe sozinho!

---

## 🟡 Demo 2: Assistente de Pesquisa

**[EXECUTAR AO VIVO]**

```bash
python 2_agente_intermediario.py
```

**Observar**:
1. Autonomia na escolha de ferramentas
2. Múltiplas iterações
3. Memória entre ações

---

## 🟡 O Que Aprendemos?

✅ **Autonomia**: Agente decide sozinho

✅ **Coordenação**: Usa múltiplas ferramentas

✅ **Iterações**: Loop de raciocínio

✅ **Contexto**: Mantém informações

**Limitação**: Não planeja antecipadamente

---

## 🔴 EXEMPLO 3: Agente Avançado

### Sistema Completo

```
📋 Planejamento
  ↓
🔍 Pesquisa
  ↓
⚙️ Processamento
  ↓
💾 Aprendizado
  ↓
📊 Auto-avaliação
```

---

## 🔴 7 Ferramentas Avançadas

1. **criar_plano()** - Planejamento estratégico
2. **pesquisar_informacao()** - Base de conhecimento
3. **processar_dados()** - Múltiplas operações
4. **tomar_decisao()** - Critérios complexos
5. **executar_tarefa()** - Subtarefas do plano
6. **atualizar_memoria()** - Aprendizado persistente
7. **avaliar_progresso()** - Auto-crítica

---

## 🔴 Sistema de Estado

```python
class EstadoAgente:
    memoria_longo_prazo   # Aprendizados
    planos_ativos         # Planos em execução
    historico_acoes       # Todas as ações
    aprendizados         # Por categoria
    contexto_atual       # Estado atual
```

**O agente se torna consciente de suas próprias ações!**

---

## 🔴 Demo 3: Sistema Multi-Agente

**[EXECUTAR AO VIVO]**

```bash
python 3_agente_autonomo_avancado.py
```

**Observar**:
1. Criação de plano
2. Pesquisa e processamento
3. Decisões complexas
4. Dashboard de estado final

---

## 🔴 O Que Aprendemos?

✅ **Planejamento**: Pensa antes de agir

✅ **Memória**: Aprende e lembra

✅ **Auto-avaliação**: Monitora progresso

✅ **Adaptação**: Ajusta estratégia

**Resultado**: Agente verdadeiramente autônomo!

---

## 📊 Comparação Final

| Métrica | Exemplo 1 | Exemplo 2 | Exemplo 3 |
|---------|-----------|-----------|-----------|
| Ferramentas | 1 | 4 | 7 |
| Iterações | 1-2 | 2-5 | 5-15 |
| Autonomia | Baixa | Média | Alta |
| Planejamento | ❌ | ❌ | ✅ |
| Memória | ❌ | Curto | Longo |
| Aprendizado | ❌ | ❌ | ✅ |

---

## 💼 Aplicações Reais

### 1. Atendimento ao Cliente
Agente que decide se resolve sozinho ou escala para humano

### 2. Análise de Dados
Recebe objetivo de negócio → decide análises → gera relatório

### 3. Automação de Tarefas
Gerencia agenda, emails, calendário autonomamente

### 4. Pesquisa Científica
Busca papers → compara → sugere experimentos

---

## 🎯 Código-Chave

### Function Calling
```python
response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=messages,
    tools=tools,           # Ferramentas disponíveis
    tool_choice="auto"     # Agente decide
)
```

---

## 🎯 Execução de Ferramentas

```python
if response_message.tool_calls:
    for tool_call in response_message.tool_calls:
        function_name = tool_call.function.name
        function_args = json.loads(tool_call.function.arguments)
        
        # Executa a função
        result = available_functions[function_name](**function_args)
        
        # Retorna resultado ao agente
        messages.append({
            "role": "tool",
            "name": function_name,
            "content": str(result)
        })
```

---

## 🎯 Loop Autônomo

```python
while iteracao < max_iteracoes:
    response = model(messages, tools)
    
    if not response.tool_calls:
        return response.content  # Terminou!
    
    for tool in response.tool_calls:
        result = execute(tool)
        messages.append(result)
    
    iteracao += 1
```

**O agente continua até alcançar o objetivo**

---

## 🚀 Tecnologias Utilizadas

- **OpenAI GPT-4o-mini**: Modelo de linguagem
- **Function Calling**: Capacidade de chamar funções
- **Python**: Linguagem de implementação
- **JSON**: Formato de comunicação

**Tudo open source e disponível!**

---

## 🔮 Futuro dos Agentes

### Tendências

1. **Multi-Agentes**: Vários agentes colaborando
2. **Especialização**: Agentes expert em áreas específicas
3. **Memória Vetorial**: Busca semântica em conhecimento
4. **Aprendizado Contínuo**: Melhora com uso
5. **Integração**: APIs, bancos de dados, IoT

---

## ⚠️ Desafios e Limitações

### Técnicos
- Custo de API por chamada
- Latência em múltiplas iterações
- Controle de loops infinitos

### Éticos
- Transparência nas decisões
- Responsabilidade por ações
- Viés nos modelos

---

## 🛡️ Boas Práticas

1. **Descrições Claras**: Ferramentas bem documentadas
2. **Validação**: Verificar inputs/outputs
3. **Limites**: Max iterações, timeout
4. **Logging**: Registrar todas as ações
5. **Testes**: Casos de uso diversos
6. **Monitoramento**: Custos e performance

---

## 📖 Recursos para Aprender Mais

- **Documentação OpenAI**: platform.openai.com/docs
- **OpenAI Cookbook**: cookbook.openai.com
- **LangChain**: Abstrações para agentes
- **AutoGPT**: Exemplo de agente avançado
- **BabyAGI**: Agente com planejamento

---

## 💡 Como Começar?

### 1. Comece Simples
- Uma ferramenta
- Um objetivo claro
- Teste muito

### 2. Adicione Complexidade
- Mais ferramentas
- Autonomia gradual
- Memória

### 3. Sistema Completo
- Planejamento
- Auto-avaliação
- Multi-agentes

---

## 🎓 Exercício para Casa

**Desafio**: Criar um agente que:

1. Recebe um tópico de pesquisa
2. Busca informações (simule ou use API)
3. Analisa e resume
4. Identifica lacunas
5. Sugere próximos passos

**Use os exemplos como base!**

---

## 🤝 Vamos Construir Juntos!

### Brainstorming

**Que agente vocês criariam?**

- Área de aplicação?
- Ferramentas necessárias?
- Nível de autonomia?

*[Discussão com a audiência]*

---

## 📁 Recursos da Apresentação

Todo o código está disponível:

```
agents_exemplos/
├── 1_agente_simples.py
├── 2_agente_intermediario.py
├── 3_agente_autonomo_avancado.py
├── README.md
├── GUIA_RAPIDO.md
└── requirements.txt
```

**Clone e experimente!**

---

## 🙏 Obrigado!

### Principais Aprendizados

1. Agentes ≠ Chatbots
2. Function Calling é a base
3. Autonomia vem de ferramentas + decisão
4. Planejamento + Memória = Inteligência
5. O futuro é autônomo!

---

## ❓ Perguntas?

**Contatos**:
- GitHub: [seu-usuario]
- Email: [seu-email]
- LinkedIn: [seu-linkedin]

**Código**: github.com/[seu-repo]/agents_exemplos

---

## 🚀 Próximos Passos

1. **Teste os exemplos**
2. **Modifique as ferramentas**
3. **Crie seu próprio agente**
4. **Compartilhe seus resultados**
5. **Continue aprendendo**

**A era dos agentes autônomos está começando!**

---

# 🎯 Fim

## Vamos revolucionar juntos! 🤖✨

