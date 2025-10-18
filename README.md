# Titanio Studio - Google Ads API

API completa para gerenciamento automatizado de campanhas do Google Ads com geração de conteúdo por IA.

## 🚀 Características

- ✅ Autenticação OAuth 2.0 com Google
- ✅ Gerenciamento completo de campanhas
- ✅ Criação de grupos de anúncios
- ✅ Adição de palavras-chave
- ✅ Criação de anúncios responsivos
- ✅ Geração automática de copy com IA (OpenAI)
- ✅ Geração automática de palavras-chave com IA
- ✅ Criação automática de campanhas completas
- ✅ Documentação Swagger automática
- ✅ Respostas padronizadas e formatadas

## 📋 Pré-requisitos

- Python 3.11+
- Conta Google Ads com acesso à API
- Developer Token do Google Ads (modo Test ou Production)
- Credenciais OAuth 2.0
- Chave da API OpenAI

## 🔧 Instalação

### 1. Clone o repositório

```bash
git clone https://github.com/contact703/titanio-google-ads-api.git
cd titanio-google-ads-api
```

### 2. Instale as dependências

```bash
pip install -r requirements.txt
```

### 3. Configure as variáveis de ambiente

Copie o arquivo `.env.example` para `.env` e preencha com suas credenciais:

```bash
cp .env.example .env
```

Edite o arquivo `.env`:

```env
GOOGLE_ADS_DEVELOPER_TOKEN=seu-developer-token
GOOGLE_ADS_CLIENT_ID=seu-client-id.apps.googleusercontent.com
GOOGLE_ADS_CLIENT_SECRET=seu-client-secret
GOOGLE_ADS_REFRESH_TOKEN=seu-refresh-token
GOOGLE_ADS_LOGIN_CUSTOMER_ID=seu-customer-id

OPENAI_API_KEY=sua-chave-openai

PORT=8080
HOST=0.0.0.0
```

### 4. Obtenha o Refresh Token

Antes de usar a API, você precisa obter um refresh token:

```bash
python index.py
```

Acesse `http://localhost:8080/auth/start` e siga as instruções para autorizar a aplicação.

## 🌐 Uso

### Iniciar o servidor

```bash
python index.py
```

A API estará disponível em `http://localhost:8080`

### Documentação interativa

Acesse `http://localhost:8080/docs` para ver a documentação Swagger interativa.

## 📊 Endpoints Principais

### Autenticação

#### Iniciar OAuth Flow
```
GET /auth/start
```

#### Callback OAuth
```
GET /oauth2callback?code=...&scope=...
```

### Informações da Conta

#### Obter informações do cliente
```
GET /api/customer/{customer_id}
```

#### Listar campanhas
```
GET /api/campaigns/{customer_id}?limit=10
```

### Gerenciamento de Campanhas

#### Criar campanha
```
POST /api/campaigns/create
Content-Type: application/json

{
  "customer_id": "123-456-7890",
  "campaign_name": "Minha Campanha",
  "budget_amount": 50.00,
  "start_date": "20251020",
  "end_date": "20251120"
}
```

#### Criar grupo de anúncios
```
POST /api/adgroups/create
Content-Type: application/json

{
  "customer_id": "123-456-7890",
  "campaign_id": "12345678",
  "ad_group_name": "Meu Grupo de Anúncios",
  "cpc_bid_micros": 1000000
}
```

#### Adicionar palavras-chave
```
POST /api/keywords/add
Content-Type: application/json

{
  "customer_id": "123-456-7890",
  "ad_group_id": "12345678",
  "keywords": [
    "marketing digital",
    "agência de publicidade",
    "google ads"
  ]
}
```

#### Criar anúncio responsivo
```
POST /api/ads/create/responsive
Content-Type: application/json

{
  "customer_id": "123-456-7890",
  "ad_group_id": "12345678",
  "headlines": [
    "Marketing Digital Profissional",
    "Aumente Suas Vendas Agora",
    "Resultados Comprovados"
  ],
  "descriptions": [
    "Especialistas em Google Ads com +10 anos de experiência",
    "Campanhas otimizadas para máximo ROI"
  ],
  "final_url": "https://www.titaniofilms.com"
}
```

### IA - Geração de Conteúdo

#### Gerar copy de anúncio com IA
```
POST /api/ai/generate-ad-copy
Content-Type: application/json

{
  "product_name": "Curso de Marketing Digital",
  "product_description": "Curso completo de marketing digital com certificado",
  "target_audience": "Empreendedores e profissionais de marketing",
  "keywords": ["marketing digital", "curso online", "certificado"],
  "num_headlines": 10,
  "num_descriptions": 4
}
```

#### Gerar palavras-chave com IA
```
POST /api/ai/generate-keywords
Content-Type: application/json

{
  "product_name": "Curso de Marketing Digital",
  "product_description": "Curso completo de marketing digital com certificado",
  "num_keywords": 20
}
```

### 🤖 Criação Automática de Campanha

#### Criar campanha completa automaticamente
```
POST /api/campaigns/auto-create
Content-Type: application/json

{
  "customer_id": "123-456-7890",
  "product_name": "Curso de Marketing Digital",
  "product_description": "Curso completo de marketing digital com certificado e suporte",
  "target_audience": "Empreendedores e profissionais de marketing",
  "budget_amount": 100.00,
  "final_url": "https://www.titaniofilms.com/curso",
  "start_date": "20251020",
  "end_date": "20251120"
}
```

Este endpoint faz tudo automaticamente:
1. Gera palavras-chave com IA
2. Gera headlines e descriptions com IA
3. Cria a campanha
4. Cria o grupo de anúncios
5. Adiciona as palavras-chave
6. Cria o anúncio responsivo

## 📁 Estrutura do Projeto

```
titanio-google-ads-api/
├── api/
│   ├── __init__.py
│   ├── google_ads_client.py    # Cliente Google Ads
│   ├── campaigns.py             # Gerenciamento de campanhas
│   ├── ads.py                   # Gerenciamento de anúncios
│   └── ai_generator.py          # Geração de conteúdo com IA
├── utils/
│   ├── __init__.py
│   ├── auth.py                  # Autenticação OAuth
│   └── response.py              # Respostas padronizadas
├── index.py                     # Servidor FastAPI principal
├── requirements.txt             # Dependências
├── .env                         # Variáveis de ambiente (não commitado)
├── .env.example                 # Exemplo de variáveis
├── .gitignore                   # Arquivos ignorados pelo Git
├── client_secret.json           # Credenciais OAuth (não commitado)
└── README.md                    # Este arquivo
```

## 🔒 Segurança

- **NUNCA** commite o arquivo `.env` ou `client_secret.json`
- Mantenha suas credenciais seguras
- Use variáveis de ambiente em produção
- O arquivo `.gitignore` já está configurado para proteger arquivos sensíveis

## 🚀 Deploy

### Railway.app (Recomendado)

1. Crie uma conta no [Railway.app](https://railway.app)
2. Conecte seu repositório GitHub
3. Configure as variáveis de ambiente no painel do Railway
4. Deploy automático!

### Outras opções

- Render.com
- Google Cloud Run
- Heroku
- AWS Elastic Beanstalk

## 📝 Notas Importantes

### Developer Token em Modo Test

Se seu Developer Token está em modo **Test Account**:
- Só funciona com contas de teste do Google Ads
- Não pode criar campanhas reais com gastos
- Solicite acesso **Basic** ou **Standard** na [Central de API](https://ads.google.com/aw/apicenter)

### Customer ID

- Use o formato `123-456-7890` ou `1234567890`
- Para contas MCC (Manager), use o ID da conta MCC
- Para contas individuais, use o ID da conta específica

### Limites da API

- Respeite os limites de taxa da Google Ads API
- Use paginação para grandes volumes de dados
- Implemente retry logic para erros temporários

## 🆘 Suporte

Para dúvidas ou problemas:
- Email: contact@titaniofilms.com
- Website: https://www.titaniofilms.com

## 📄 Licença

MIT License

## 👥 Autor

**Titanio Films**
- Website: https://www.titaniofilms.com
- Email: contact@titaniofilms.com

---

Desenvolvido com ❤️ por Titanio Studio

