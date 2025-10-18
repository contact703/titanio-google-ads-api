# Arquitetura da API - Titanio Google Ads

## 📐 Visão Geral

A API do Titanio Studio para Google Ads é construída com uma arquitetura modular e escalável, separando responsabilidades em camadas distintas.

## 🏗️ Camadas da Aplicação

### 1. **Camada de Apresentação (API Layer)**
- **Arquivo:** `index.py`
- **Responsabilidade:** Endpoints FastAPI, validação de requests, orquestração
- **Tecnologia:** FastAPI, Pydantic

### 2. **Camada de Negócio (Business Logic)**
- **Arquivos:** `api/campaigns.py`, `api/ads.py`, `api/ai_generator.py`
- **Responsabilidade:** Lógica de negócio, regras de criação de campanhas
- **Tecnologia:** Python, Google Ads API, OpenAI API

### 3. **Camada de Integração (Integration Layer)**
- **Arquivo:** `api/google_ads_client.py`
- **Responsabilidade:** Comunicação com Google Ads API
- **Tecnologia:** google-ads library

### 4. **Camada de Utilidades (Utils)**
- **Arquivos:** `utils/auth.py`, `utils/response.py`
- **Responsabilidade:** Autenticação, formatação de respostas
- **Tecnologia:** google-auth-oauthlib

## 🔄 Fluxo de Dados

### Criação Manual de Campanha

```
Cliente → FastAPI Endpoint → CampaignManager → Google Ads Client → Google Ads API
```

### Criação Automática com IA

```
Cliente → FastAPI Endpoint → AIAdGenerator (OpenAI) → CampaignManager → AdManager → Google Ads API
```

## 🔐 Autenticação

### OAuth 2.0 Flow

1. Cliente acessa `/auth/start`
2. API retorna `auth_url`
3. Usuário autoriza no Google
4. Google redireciona para `/oauth2callback`
5. API salva `refresh_token`
6. `refresh_token` é usado para todas as requisições subsequentes

### Credenciais Necessárias

- **Developer Token:** Identifica a aplicação
- **Client ID:** OAuth 2.0 client ID
- **Client Secret:** OAuth 2.0 client secret
- **Refresh Token:** Token de longa duração para acesso contínuo
- **Customer ID:** ID da conta Google Ads (MCC ou individual)

## 🧩 Módulos Principais

### `api/google_ads_client.py`

**Classe:** `TitanioGoogleAdsClient`

**Métodos:**
- `get_customer_info(customer_id)`: Informações da conta
- `list_campaigns(customer_id, limit)`: Lista campanhas

### `api/campaigns.py`

**Classe:** `CampaignManager`

**Métodos:**
- `create_search_campaign()`: Cria campanha de pesquisa
- `create_ad_group()`: Cria grupo de anúncios
- `add_keywords()`: Adiciona palavras-chave
- `_create_campaign_budget()`: Cria orçamento (método privado)

### `api/ads.py`

**Classe:** `AdManager`

**Métodos:**
- `create_responsive_search_ad()`: Cria anúncio responsivo
- `create_text_ad()`: Cria anúncio de texto expandido

### `api/ai_generator.py`

**Classe:** `AIAdGenerator`

**Métodos:**
- `generate_ad_copy()`: Gera headlines e descriptions com IA
- `generate_keywords()`: Gera palavras-chave com IA

## 📊 Modelo de Dados

### Campaign (Campanha)

```python
{
    "campaign_id": str,
    "campaign_name": str,
    "status": str,  # ENABLED, PAUSED, REMOVED
    "type": str,  # SEARCH, DISPLAY, VIDEO
    "budget": float,
    "start_date": str,  # YYYYMMDD
    "end_date": str  # YYYYMMDD (opcional)
}
```

### Ad Group (Grupo de Anúncios)

```python
{
    "ad_group_id": str,
    "ad_group_name": str,
    "campaign_id": str,
    "cpc_bid_micros": int,  # CPC em micros (1000000 = $1.00)
    "status": str
}
```

### Responsive Search Ad

```python
{
    "ad_id": str,
    "headlines": List[str],  # 3-15 headlines, max 30 chars each
    "descriptions": List[str],  # 2-4 descriptions, max 90 chars each
    "final_url": str,
    "status": str
}
```

## 🔄 Padrões de Design

### 1. **Dependency Injection**
- Clientes são injetados nos managers
- Facilita testes e manutenção

### 2. **Factory Pattern**
- `TitanioGoogleAdsClient` cria instâncias do cliente Google Ads
- Centraliza configuração

### 3. **Strategy Pattern**
- Diferentes tipos de anúncios (Responsive, Text) implementam mesma interface
- Fácil adicionar novos tipos

### 4. **Repository Pattern**
- `CampaignManager` e `AdManager` abstraem acesso aos dados
- Separa lógica de negócio da API

## 🚀 Escalabilidade

### Horizontal Scaling

- API é stateless (exceto OAuth flow temporário)
- Pode rodar múltiplas instâncias
- Load balancer distribui requisições

### Caching

- Implementar cache para `list_campaigns`
- Redis para armazenar tokens temporários
- Cache de respostas de IA para economizar custos

### Rate Limiting

- Google Ads API tem limites de taxa
- Implementar rate limiting no FastAPI
- Queue para processar requisições em lote

## 🔒 Segurança

### Proteção de Credenciais

- Variáveis de ambiente para secrets
- `.gitignore` protege arquivos sensíveis
- Nunca logue credenciais

### CORS

- Configurado para permitir origens específicas em produção
- Atualmente `allow_origins=["*"]` apenas para desenvolvimento

### Validação de Input

- Pydantic valida todos os inputs
- Previne injection attacks
- Sanitiza dados antes de enviar para Google Ads API

## 📈 Monitoramento

### Logs Recomendados

- Todas as chamadas à Google Ads API
- Erros e exceções
- Tempo de resposta
- Uso de IA (custos)

### Métricas

- Taxa de sucesso de criação de campanhas
- Tempo médio de resposta
- Custos de IA por requisição
- Erros por tipo

## 🧪 Testes

### Testes Unitários

```python
# Exemplo
def test_create_campaign():
    mock_client = MockGoogleAdsClient()
    manager = CampaignManager(mock_client)
    result = manager.create_search_campaign(...)
    assert result['campaign_id'] is not None
```

### Testes de Integração

- Usar conta de teste do Google Ads
- Validar fluxo completo OAuth
- Testar criação real de campanhas (modo test)

## 🔮 Futuras Melhorias

### Curto Prazo

- [ ] Implementar cache com Redis
- [ ] Adicionar rate limiting
- [ ] Logs estruturados (JSON)
- [ ] Testes automatizados

### Médio Prazo

- [ ] Suporte a campanhas Display e Video
- [ ] Relatórios e analytics
- [ ] Webhooks para notificações
- [ ] Dashboard web

### Longo Prazo

- [ ] Machine Learning para otimização de lances
- [ ] A/B testing automatizado
- [ ] Integração com outras plataformas (Facebook Ads, TikTok Ads)
- [ ] Multi-tenancy (SaaS)

## 📚 Referências

- [Google Ads API Documentation](https://developers.google.com/google-ads/api/docs/start)
- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [OpenAI API Documentation](https://platform.openai.com/docs)
- [OAuth 2.0 Specification](https://oauth.net/2/)

---

**Última atualização:** Outubro 2025  
**Versão:** 1.0.0

