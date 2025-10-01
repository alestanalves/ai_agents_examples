# 🚀 Guia Rápido - Agentes Autônomos

## ⚡ Início Rápido (5 minutos)

### 1. Instalar dependências
```bash
pip install -r requirements.txt
```

### 2. Configurar chave da API
```bash
# Criar arquivo .env
echo "OPENAI_API_KEY=sk-sua-chave-aqui" > .env

# OU usar o script de setup
./setup_e_teste.sh
```

### 3. Executar exemplos
```bash
# Exemplo 1 - Agente Simples
python 1_agente_simples.py

# Exemplo 2 - Agente Intermediário
python 2_agente_intermediario.py

# Exemplo 3 - Agente Avançado
python 3_agente_autonomo_avancado.py
```

---

## 📊 Comparação Rápida

### Exemplo 1: Agente Simples 🟢
- **Tempo**: ~30 segundos
- **Complexidade**: Baixa
- **Interações**: 1-2
- **Melhor para**: Demonstrar conceito básico de function calling

**Quando usar na apresentação**: Introdução, primeiros 10 minutos

### Exemplo 2: Agente Intermediário 🟡
- **Tempo**: ~1-2 minutos
- **Complexidade**: Média
- **Interações**: 2-5
- **Melhor para**: Mostrar autonomia e decisão

**Quando usar na apresentação**: Meio da apresentação, explicar tomada de decisão

### Exemplo 3: Agente Avançado 🔴
- **Tempo**: ~3-5 minutos
- **Complexidade**: Alta
- **Interações**: 5-15
- **Melhor para**: Demonstrar sistema completo com planejamento

**Quando usar na apresentação**: Clímax da apresentação, mostrar o que é possível

---

## 💡 Dicas para a Apresentação

### Antes da Apresentação
- [ ] Testar todos os exemplos
- [ ] Verificar saldo da conta OpenAI
- [ ] Preparar perguntas alternativas caso algo falhe
- [ ] Aumentar fonte do terminal (Ctrl + Shift + Plus)
- [ ] Ter backup da saída dos exemplos

### Durante a Apresentação

**Exemplo 1 - Mostre:**
- ✅ Como o agente identifica que precisa usar uma ferramenta
- ✅ Os argumentos que ele escolhe
- ✅ O fluxo: pergunta → ferramenta → resposta

**Exemplo 2 - Destaque:**
- ✅ O agente decidindo qual ferramenta usar
- ✅ Uso de múltiplas ferramentas em sequência
- ✅ Como ele mantém contexto

**Exemplo 3 - Foque em:**
- ✅ Planejamento estratégico
- ✅ Auto-avaliação
- ✅ Aprendizado e memória
- ✅ Dashboard de estado no final

### Perguntas Sugeridas

**Para o Exemplo 1:**
```
"Quanto é 150 + 275?"
"Divida 100 por 4 e depois multiplique por 3"
```

**Para o Exemplo 2:**
```
"Me diga o clima em São Paulo e salve em uma nota"
"Analise os números 10, 20, 30, 40, 50"
```

**Para o Exemplo 3:**
```
"Pesquise sobre IA e crie um resumo"
"Crie um plano para desenvolver um chatbot"
```

---

## 🎯 Estrutura de Apresentação (50 min)

### Parte 1: Introdução (10 min)
- O que são agentes autônomos?
- Diferença entre chatbot e agente
- Por que são importantes?

**Slide sugerido**: Mostrar diagrama
```
Chatbot:     Pergunta → Resposta
Agente:      Objetivo → [Planejar → Executar → Avaliar]* → Resultado
```

### Parte 2: Exemplo 1 (10 min)
- Executar ao vivo
- Explicar function calling
- Mostrar código da ferramenta

**Código para mostrar:**
```python
tools = [{
    "type": "function",
    "function": {
        "name": "calcular",
        "description": "...",
        "parameters": {...}
    }
}]
```

### Parte 3: Exemplo 2 (10 min)
- Executar ao vivo
- Comparar com Exemplo 1
- Mostrar autonomia

**Destaque**: "Olhem, ele decidiu usar duas ferramentas sozinho!"

### Parte 4: Exemplo 3 (15 min)
- Executar ao vivo
- Pausar para explicar cada fase:
  1. Planejamento
  2. Pesquisa
  3. Processamento
  4. Aprendizado
  5. Auto-avaliação

**Destaque**: Dashboard final mostrando tudo que o agente fez

### Parte 5: Conclusão (5 min)
- Aplicações práticas
- Limitações
- Próximos passos

---

## 🛠️ Troubleshooting Rápido

### ❌ "Invalid API Key"
```bash
# Verificar .env
cat .env
# Deve mostrar: OPENAI_API_KEY=sk-...
```

### ❌ "Module not found"
```bash
pip install -r requirements.txt
```

### ❌ Agente muito lento
```python
# No código, trocar modelo:
model="gpt-4o-mini"  # Mais rápido
```

### ❌ Timeout ou erro de rede
- Verificar internet
- Verificar status da OpenAI: status.openai.com

---

## 📱 Interação com a Audiência

### Pergunte:
1. "Quem já usou ChatGPT?" (espere respostas)
2. "Alguém sabe a diferença entre chatbot e agente?" (discussão)
3. "Que outras ferramentas vocês dariam para um agente?" (brainstorm)

### Mostre:
1. Modificar uma ferramenta ao vivo
2. Adicionar nova pergunta sugerida pela audiência
3. Mostrar logs de execução

### Desafie:
"Agora vocês! Que agente autônomo vocês criariam?"

---

## 🎓 Conceitos-Chave para Explicar

### 1. Function Calling
> "É como dar ferramentas para o modelo de IA usar quando precisar"

### 2. Autonomia
> "O agente decide sozinho quais ferramentas usar e quando"

### 3. Planejamento
> "Antes de agir, o agente cria um plano de como alcançar o objetivo"

### 4. Memória
> "O agente aprende com suas ações e lembra para o futuro"

### 5. Auto-avaliação
> "O agente verifica se está no caminho certo e ajusta se necessário"

---

## 📊 Métricas para Destacar

### Exemplo 1
- 1 ferramenta
- 1-2 interações
- 100% previsível

### Exemplo 2
- 4 ferramentas
- 2-5 interações
- 70% previsível

### Exemplo 3
- 7 ferramentas
- 5-15 interações
- 30% previsível (mais criativo!)

---

## 💼 Aplicações Reais

Mencione casos de uso:

1. **Atendimento ao Cliente**
   - Agente que pesquisa na base de conhecimento
   - Decide escalar para humano se necessário
   - Aprende com interações

2. **Análise de Dados**
   - Recebe objetivo de negócio
   - Decide quais análises fazer
   - Gera relatório automaticamente

3. **Automação de Tarefas**
   - Agenda reuniões
   - Envia emails
   - Gerencia calendário

4. **Pesquisa e Desenvolvimento**
   - Busca papers científicos
   - Compara abordagens
   - Sugere experimentos

---

## 🔮 Futuro dos Agentes

Termine com visão de futuro:

- Multi-agentes colaborando
- Agentes especializados
- Agentes com memória permanente
- Agentes que aprendem continuamente

**Frase de efeito**:
> "Estamos saindo da era dos chatbots e entrando na era dos agentes autônomos"

---

## ✅ Checklist Final

Antes de subir ao palco:

- [ ] Testei todos os 3 exemplos
- [ ] Tenho créditos na conta OpenAI
- [ ] Internet está funcionando
- [ ] Terminal com fonte grande
- [ ] Backup das saídas dos exemplos
- [ ] Código aberto no editor
- [ ] README aberto em outra aba
- [ ] Água por perto 😊

**Você está pronto! Boa sorte na apresentação! 🎤🚀**

