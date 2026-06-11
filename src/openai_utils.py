import time
from openai import OpenAI
from src.config import OPENAI_API_KEY


client = OpenAI(api_key=OPENAI_API_KEY)


def classificar_motivo_atendimento(conversa):
    conversa = str(conversa)

    prompt = f"""
Classifique o principal motivo do atendimento.

Retorne SOMENTE:

Categoria:
Resumo:

Categorias:
- integração
- erro no sistema
- explicação de campos
- má configuração
- financeiro
- lentidão
- cadastro
- sincronização
- acesso/login
- outro

Atendimento:
{conversa}
"""

    resposta = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0,
        max_tokens=100
    )

    return resposta.choices[0].message.content


def analisar_card_tecnico(conversa):
    conversa = str(conversa)

    prompt = f"""
Você é um analista de suporte técnico.

Analise o atendimento abaixo.

Identifique SOMENTE casos que envolvam:
- necessidade de análise técnica
- possível correção no sistema
- abertura de card
- investigação técnica
- erro sistêmico
- falha de integração
- problema de sincronização
- lentidão
- comportamento incorreto do sistema

IGNORE COMPLETAMENTE:
- dúvidas simples
- explicações operacionais
- treinamentos
- orientações de uso
- suporte básico
- explicações de campos
- atendimentos resolvidos rapidamente sem investigação

Retorne EXATAMENTE neste formato:

Categoria: <categoria>
Resumo: <resumo curto e objetivo>

Categorias permitidas:
- analise
- correcao
- integracao
- sincronizacao
- erro_sistema
- investigacao
- ignorar

Atendimento:
{conversa}
"""

    resposta = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0,
        max_tokens=120
    )

    return resposta.choices[0].message.content


def detalhar_problema(resumo):
    resumo = str(resumo)

    prompt = f"""
Você é um analista técnico.

Com base no resumo abaixo, identifique o problema principal específico.

Transforme categorias genéricas em problemas objetivos.

Exemplos de saída:
- saldo não sincronizado
- OP consumindo errado
- XML não importa
- integração travada
- produto não atualiza
- tela congelando
- saldo divergente
- erro ao gerar pedido
- falha no cadastro
- importação não finaliza

Retorne SOMENTE o nome curto do problema.

NÃO explique.
NÃO escreva frases.
NÃO use pontuação desnecessária.

Resumo:
{resumo}
"""

    resposta = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0,
        max_tokens=40
    )

    return resposta.choices[0].message.content.strip()


def processar_em_lote(df, coluna_texto, funcao_ia, pausa=1.5):
    resultados = []

    for i, texto in enumerate(df[coluna_texto]):
        try:
            resposta = funcao_ia(texto)
            resultados.append(resposta)

            print(f"Processado {i + 1}/{len(df)}")
            time.sleep(pausa)

        except Exception as e:
            print(f"Erro linha {i}: {e}")
            resultados.append(None)
            time.sleep(5)

    return resultados