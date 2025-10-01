# 🔧 Exemplos de Extensão - OpenAI Agents SDK

Exemplos práticos de como estender e personalizar os agentes para casos de uso reais.

## 📚 Índice

1. [Integrando APIs Reais](#integrando-apis-reais)
2. [Adicionando Persistência](#adicionando-persistência)
3. [Multi-Agentes Avançado](#multi-agentes-avançado)
4. [Tratamento de Erros](#tratamento-de-erros)
5. [Logging e Monitoramento](#logging-e-monitoramento)

---

## 🌐 Integrando APIs Reais

### Exemplo: API de Clima Real (OpenWeatherMap)

```python
from agents import Agent, Runner, function_tool
import requests
import os

@function_tool
def buscar_clima_real(cidade: str) -> str:
    """Busca clima real usando OpenWeatherMap API."""
    api_key = os.getenv("OPENWEATHER_API_KEY")
    url = f"http://api.openweathermap.org/data/2.5/weather"
    
    try:
        response = requests.get(url, params={
            "q": cidade,
            "appid": api_key,
            "units": "metric",
            "lang": "pt_br"
        })
        response.raise_for_status()
        data = response.json()
        
        return {
            "cidade": data["name"],
            "temperatura": data["main"]["temp"],
            "sensacao": data["main"]["feels_like"],
            "descricao": data["weather"][0]["description"],
            "umidade": data["main"]["humidity"]
        }
    except Exception as e:
        return {"erro": str(e)}
```

### Exemplo: Busca na Web (Serper API)

```python
@function_tool
def buscar_web(query: str, num_resultados: int = 5) -> str:
    """Busca informações na web usando Serper API."""
    import requests
    
    url = "https://google.serper.dev/search"
    headers = {
        "X-API-KEY": os.getenv("SERPER_API_KEY"),
        "Content-Type": "application/json"
    }
    
    payload = {
        "q": query,
        "num": num_resultados
    }
    
    response = requests.post(url, json=payload, headers=headers)
    results = response.json()
    
    return {
        "query": query,
        "resultados": [
            {
                "titulo": r["title"],
                "link": r["link"],
                "snippet": r["snippet"]
            }
            for r in results.get("organic", [])[:num_resultados]
        ]
    }

# Criar agente com busca real
agente_pesquisador = Agent(
    name="Pesquisador Web",
    instructions="Use buscar_web para encontrar informações atualizadas.",
    tools=[buscar_web]
)
```

---

## 💾 Adicionando Persistência

### Exemplo: SQLite para Histórico de Conversas

```python
import sqlite3
from datetime import datetime
from agents import Agent, Runner, function_tool

# Inicializar banco
conn = sqlite3.connect('agente_memoria.db')
cursor = conn.cursor()

cursor.execute('''
    CREATE TABLE IF NOT EXISTS conversas (
        id INTEGER PRIMARY KEY,
        timestamp TEXT,
        usuario TEXT,
        agente TEXT,
        contexto TEXT
    )
''')
conn.commit()

@function_tool
def salvar_conversa(usuario: str, agente: str, contexto: str) -> str:
    """Salva conversa no banco de dados."""
    cursor.execute(
        "INSERT INTO conversas (timestamp, usuario, agente, contexto) VALUES (?, ?, ?, ?)",
        (datetime.now().isoformat(), usuario, agente, contexto)
    )
    conn.commit()
    return "Conversa salva com sucesso!"

@function_tool
def buscar_historico(usuario: str, limite: int = 5) -> str:
    """Busca histórico de conversas."""
    cursor.execute(
        "SELECT timestamp, agente, contexto FROM conversas WHERE usuario = ? ORDER BY id DESC LIMIT ?",
        (usuario, limite)
    )
    resultados = cursor.fetchall()
    
    return [
        {"timestamp": r[0], "agente": r[1], "contexto": r[2]}
        for r in resultados
    ]
```

### Exemplo: Redis para Cache

```python
import redis
import json

r = redis.Redis(host='localhost', port=6379, db=0)

@function_tool
def cache_resultado(chave: str, valor: dict, ttl: int = 3600) -> str:
    """Armazena resultado em cache."""
    r.setex(chave, ttl, json.dumps(valor))
    return f"Resultado armazenado em cache por {ttl}s"

@function_tool
def obter_cache(chave: str) -> dict:
    """Recupera resultado do cache."""
    valor = r.get(chave)
    if valor:
        return json.loads(valor)
    return None
```

---

## 🤝 Multi-Agentes Avançado

### Exemplo: Sistema de E-commerce

```python
from agents import Agent, Runner, function_tool

# Ferramentas especializadas
@function_tool
def buscar_produtos(categoria: str, max_preco: float = None) -> list:
    """Busca produtos no catálogo."""
    # Integração com banco de produtos
    pass

@function_tool
def verificar_estoque(produto_id: str) -> dict:
    """Verifica disponibilidade em estoque."""
    pass

@function_tool
def calcular_frete(cep: str, peso: float) -> dict:
    """Calcula frete para o CEP."""
    pass

@function_tool
def processar_pagamento(valor: float, metodo: str) -> dict:
    """Processa pagamento."""
    pass

@function_tool
def enviar_notificacao(usuario_id: str, mensagem: str) -> str:
    """Envia notificação ao usuário."""
    pass

# Agentes especializados
agente_catalogo = Agent(
    name="Especialista em Catálogo",
    instructions="Você ajuda clientes a encontrar produtos.",
    tools=[buscar_produtos, verificar_estoque]
)

agente_logistica = Agent(
    name="Especialista em Logística",
    instructions="Você calcula fretes e prazos de entrega.",
    tools=[calcular_frete]
)

agente_vendas = Agent(
    name="Especialista em Vendas",
    instructions="Você processa pagamentos e finaliza vendas.",
    tools=[processar_pagamento, enviar_notificacao]
)

# Coordenador de vendas
agente_vendas_coordenador = Agent(
    name="Coordenador de Vendas",
    instructions="""Você coordena o processo completo de venda:
    
    1. Para buscar produtos → transfira para Especialista em Catálogo
    2. Para calcular frete → transfira para Especialista em Logística  
    3. Para finalizar compra → transfira para Especialista em Vendas
    
    Sempre mantenha o cliente informado sobre cada etapa!
    """,
    handoffs=[agente_catalogo, agente_logistica, agente_vendas]
)

# Uso
resultado = Runner.run_sync(
    starting_agent=agente_vendas_coordenador,
    input="Quero comprar um notebook, calcular o frete para 01310-100 e finalizar a compra"
)
```

---

## ⚠️ Tratamento de Erros

### Exemplo: Ferramentas Resilientes

```python
from typing import Optional
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@function_tool
def ferramenta_segura(parametro: str) -> dict:
    """Ferramenta com tratamento robusto de erros."""
    try:
        # Validação de entrada
        if not parametro or len(parametro) < 3:
            return {
                "sucesso": False,
                "erro": "Parâmetro inválido: deve ter pelo menos 3 caracteres"
            }
        
        # Lógica principal
        resultado = processar_dados(parametro)
        
        # Log de sucesso
        logger.info(f"Ferramenta executada com sucesso: {parametro}")
        
        return {
            "sucesso": True,
            "dados": resultado
        }
        
    except ValueError as e:
        logger.error(f"Erro de valor: {e}")
        return {
            "sucesso": False,
            "erro": f"Valor inválido: {str(e)}",
            "tipo_erro": "ValueError"
        }
    
    except ConnectionError as e:
        logger.error(f"Erro de conexão: {e}")
        return {
            "sucesso": False,
            "erro": "Falha na conexão. Tente novamente.",
            "tipo_erro": "ConnectionError",
            "retry": True
        }
    
    except Exception as e:
        logger.exception(f"Erro inesperado: {e}")
        return {
            "sucesso": False,
            "erro": "Erro inesperado. Contate o suporte.",
            "tipo_erro": type(e).__name__
        }

def processar_dados(parametro: str):
    """Função auxiliar com lógica de negócio."""
    # Implementação
    pass
```

### Exemplo: Retry Automático

```python
from functools import wraps
import time

def retry(max_tentativas=3, delay=1):
    """Decorator para retry automático."""
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for tentativa in range(max_tentativas):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    if tentativa == max_tentativas - 1:
                        raise
                    logger.warning(f"Tentativa {tentativa + 1} falhou: {e}. Retrying...")
                    time.sleep(delay)
            return None
        return wrapper
    return decorator

@function_tool
@retry(max_tentativas=3, delay=2)
def api_externa(endpoint: str) -> dict:
    """Chama API externa com retry automático."""
    response = requests.get(endpoint)
    response.raise_for_status()
    return response.json()
```

---

## 📊 Logging e Monitoramento

### Exemplo: Sistema de Logging Avançado

```python
import logging
from datetime import datetime
import json

# Configurar logging estruturado
class JSONFormatter(logging.Formatter):
    def format(self, record):
        log_data = {
            "timestamp": datetime.utcnow().isoformat(),
            "level": record.levelname,
            "message": record.getMessage(),
            "module": record.module,
            "function": record.funcName
        }
        
        if hasattr(record, 'extra_data'):
            log_data.update(record.extra_data)
        
        return json.dumps(log_data)

# Setup
handler = logging.FileHandler('agente_logs.jsonl')
handler.setFormatter(JSONFormatter())

logger = logging.getLogger('agente')
logger.addHandler(handler)
logger.setLevel(logging.INFO)

# Uso em ferramentas
@function_tool
def ferramenta_monitorada(acao: str) -> dict:
    """Ferramenta com logging detalhado."""
    inicio = time.time()
    
    logger.info(
        "Iniciando ferramenta",
        extra={'extra_data': {'acao': acao, 'tipo': 'inicio'}}
    )
    
    try:
        resultado = executar_acao(acao)
        duracao = time.time() - inicio
        
        logger.info(
            "Ferramenta concluída",
            extra={'extra_data': {
                'acao': acao,
                'duracao': duracao,
                'sucesso': True
            }}
        )
        
        return resultado
        
    except Exception as e:
        duracao = time.time() - inicio
        
        logger.error(
            "Ferramenta falhou",
            extra={'extra_data': {
                'acao': acao,
                'duracao': duracao,
                'erro': str(e),
                'sucesso': False
            }}
        )
        raise
```

### Exemplo: Métricas com Prometheus

```python
from prometheus_client import Counter, Histogram, start_http_server

# Definir métricas
ferramenta_chamadas = Counter(
    'agente_ferramenta_chamadas_total',
    'Número total de chamadas a ferramentas',
    ['ferramenta', 'status']
)

ferramenta_duracao = Histogram(
    'agente_ferramenta_duracao_segundos',
    'Duração das chamadas às ferramentas',
    ['ferramenta']
)

# Instrumentar ferramenta
@function_tool
def ferramenta_com_metricas(parametro: str) -> dict:
    """Ferramenta com métricas Prometheus."""
    with ferramenta_duracao.labels(ferramenta='exemplo').time():
        try:
            resultado = processar(parametro)
            ferramenta_chamadas.labels(ferramenta='exemplo', status='sucesso').inc()
            return resultado
        except Exception as e:
            ferramenta_chamadas.labels(ferramenta='exemplo', status='erro').inc()
            raise

# Iniciar servidor de métricas
# start_http_server(8000)
```

---

## 🔒 Segurança e Validação

### Exemplo: Validação de Entrada

```python
from pydantic import BaseModel, validator, ValidationError

class ParametrosTransacao(BaseModel):
    valor: float
    destinatario: str
    tipo: str
    
    @validator('valor')
    def valor_positivo(cls, v):
        if v <= 0:
            raise ValueError('Valor deve ser positivo')
        if v > 10000:
            raise ValueError('Valor excede limite permitido')
        return v
    
    @validator('tipo')
    def tipo_valido(cls, v):
        tipos_permitidos = ['pix', 'ted', 'boleto']
        if v not in tipos_permitidos:
            raise ValueError(f'Tipo deve ser um de: {tipos_permitidos}')
        return v

@function_tool
def processar_transacao_validada(
    valor: float,
    destinatario: str,
    tipo: str
) -> dict:
    """Processa transação com validação robusta."""
    try:
        # Validar com Pydantic
        params = ParametrosTransacao(
            valor=valor,
            destinatario=destinatario,
            tipo=tipo
        )
        
        # Processar transação validada
        resultado = executar_transacao(params)
        
        return {
            "sucesso": True,
            "transacao_id": resultado.id,
            "mensagem": "Transação processada com sucesso"
        }
        
    except ValidationError as e:
        return {
            "sucesso": False,
            "erros": [erro['msg'] for erro in e.errors()]
        }
```

---

## 🚀 Deploy em Produção

### Exemplo: API REST com FastAPI

```python
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from agents import Agent, Runner

app = FastAPI()

class TarefaRequest(BaseModel):
    input: str
    agente: str = "default"

@app.post("/executar-agente")
async def executar_agente_api(tarefa: TarefaRequest):
    """Endpoint para executar agente."""
    try:
        agente = obter_agente(tarefa.agente)
        
        resultado = Runner.run_sync(
            starting_agent=agente,
            input=tarefa.input
        )
        
        return {
            "sucesso": True,
            "resultado": resultado.final_output
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/status")
async def status():
    """Endpoint de health check."""
    return {"status": "ok", "agentes": ["default", "pesquisador", "analista"]}

def obter_agente(nome: str) -> Agent:
    """Retorna agente configurado."""
    agentes = {
        "default": agente_default,
        "pesquisador": agente_pesquisa,
        "analista": agente_analise
    }
    return agentes.get(nome, agente_default)

# Para executar:
# uvicorn app:app --host 0.0.0.0 --port 8000
```

---

## 📝 Resumo de Boas Práticas

### ✅ Faça

1. **Validação robusta de entradas**
2. **Tratamento de erros específicos**
3. **Logging estruturado**
4. **Retry em operações de rede**
5. **Monitoramento de métricas**
6. **Testes unitários de ferramentas**
7. **Documentação clara**
8. **Type hints em tudo**

### ❌ Evite

1. **Expor credenciais em código**
2. **Ignorar exceções**
3. **Ferramentas sem timeout**
4. **Logs excessivos em produção**
5. **Ferramentas bloqueantes sem async**
6. **Hardcoding de configurações**
7. **Falta de rate limiting**

---

**Estes exemplos mostram como levar agentes de protótipo para produção!** 🚀

