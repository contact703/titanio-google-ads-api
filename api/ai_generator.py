"""
AI-powered ad copy generation using OpenAI
"""
import os
from openai import OpenAI

class AIAdGenerator:
    """Generate ad copy using AI"""
    
    def __init__(self):
        self.client = OpenAI()
    
    def generate_ad_copy(
        self,
        product_name: str,
        product_description: str,
        target_audience: str,
        keywords: list,
        num_headlines: int = 10,
        num_descriptions: int = 4
    ):
        """Generate headlines and descriptions for Google Ads"""
        try:
            prompt = f"""
Você é um especialista em copywriting para Google Ads. Crie anúncios persuasivos e eficazes.

Produto: {product_name}
Descrição: {product_description}
Público-alvo: {target_audience}
Palavras-chave: {', '.join(keywords)}

Crie:
1. {num_headlines} headlines (máximo 30 caracteres cada)
2. {num_descriptions} descriptions (máximo 90 caracteres cada)

Requisitos:
- Headlines devem ser impactantes e incluir call-to-action
- Descriptions devem destacar benefícios e diferenciais
- Use as palavras-chave naturalmente
- Seja persuasivo mas honesto
- Foque em benefícios para o cliente

Formato de resposta (JSON):
{{
    "headlines": ["headline 1", "headline 2", ...],
    "descriptions": ["description 1", "description 2", ...]
}}
"""
            
            response = self.client.chat.completions.create(
                model="gpt-4.1-mini",
                messages=[
                    {"role": "system", "content": "Você é um especialista em marketing digital e copywriting para Google Ads."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.8,
                response_format={"type": "json_object"}
            )
            
            import json
            result = json.loads(response.choices[0].message.content)
            
            return {
                "headlines": result.get("headlines", [])[:num_headlines],
                "descriptions": result.get("descriptions", [])[:num_descriptions],
                "ai_model": "gpt-4.1-mini"
            }
            
        except Exception as e:
            print(f"Error generating ad copy with AI: {e}")
            raise
    
    def generate_keywords(
        self,
        product_name: str,
        product_description: str,
        num_keywords: int = 20
    ):
        """Generate keyword suggestions using AI"""
        try:
            prompt = f"""
Você é um especialista em SEO e Google Ads. Gere palavras-chave relevantes para campanhas de pesquisa.

Produto: {product_name}
Descrição: {product_description}

Gere {num_keywords} palavras-chave relevantes que pessoas usariam para buscar este produto/serviço no Google.

Requisitos:
- Misture palavras-chave de cauda curta e longa
- Inclua variações e sinônimos
- Considere intenção de compra
- Foque em termos com bom volume de busca

Formato de resposta (JSON):
{{
    "keywords": ["keyword 1", "keyword 2", ...]
}}
"""
            
            response = self.client.chat.completions.create(
                model="gpt-4.1-mini",
                messages=[
                    {"role": "system", "content": "Você é um especialista em SEO e marketing de busca."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7,
                response_format={"type": "json_object"}
            )
            
            import json
            result = json.loads(response.choices[0].message.content)
            
            return {
                "keywords": result.get("keywords", [])[:num_keywords],
                "ai_model": "gpt-4.1-mini"
            }
            
        except Exception as e:
            print(f"Error generating keywords with AI: {e}")
            raise

