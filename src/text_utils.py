import re


def limpar_texto_coluna(coluna):
    return (
        coluna
        .astype(str)
        .str.strip()
        .str.lower()
    )


def extrair_categoria(texto):
    match = re.search(r"Categoria:\s*(.*)", str(texto))

    if match:
        return match.group(1).strip().lower()

    return None


def extrair_resumo(texto):
    match = re.search(r"Resumo:\s*(.*)", str(texto), re.DOTALL)

    if match:
        return match.group(1).strip()

    return None


def identificar_assunto(resumo):
    texto = str(resumo).lower()

    regras = {
        "ficha técnica": ["ficha", "ficha tecnica", "ficha técnica"],
        "op": ["op", "ordem de produção", "ordem de producao"],
        "cf": ["cf", "cupom fiscal", "nota fiscal"],
        "saldo": ["saldo", "estoque", "quantidade disponível", "quantidade disponivel"],
        "integração": ["integração", "integracao", "api", "omie", "iapp"],
        "importação": ["importação", "importacao", "importar", "arquivo importado"],
        "sincronização": ["sincronização", "sincronizacao", "sincronizar", "sync"],
        "cadastro": ["cadastro", "cadastrar", "cliente", "produto", "material"],
        "erro sistema": ["erro", "falha", "bug", "travando", "não carrega", "nao carrega"],
        "financeiro": ["boleto", "pagamento", "financeiro", "cobrança", "cobranca"]
    }

    encontrados = []

    for assunto, palavras in regras.items():
        for palavra in palavras:
            padrao = r"\b" + re.escape(palavra) + r"\b"

            if re.search(padrao, texto):
                encontrados.append(assunto)
                break

    if encontrados:
        return ", ".join(encontrados)

    return "outro"