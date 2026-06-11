import re
import pandas as pd


PADRAO_CABECALHO = re.compile(
    r'Nome:\s*(.*?)\s*-\s*Protocolo:\s*(.*?)\s*'
    r'Email:\s*(.*?)\s*'
    r'Cliente:\s*(.*?)\s*'
    r'IP:\s*(.*?)\s*'
    r'Entrou na fila:\s*(.*?)\s*'
    r'Setor:\s*(.*?)\s*'
    r'Classificação:\s*(.*?)\s*'
    r'Avaliação:\s*(.*)',
    re.DOTALL
)


def carregar_linhas_excel(caminho_arquivo, skiprows=7):
    df_raw = pd.read_excel(caminho_arquivo, skiprows=skiprows)

    linhas = (
        df_raw.iloc[:, 0]
        .dropna()
        .astype(str)
        .str.replace('\xa0', ' ', regex=False)
        .str.strip()
        .tolist()
    )

    return linhas


def parsear_atendimentos(linhas):
    dados_atendimentos = []
    dados_mensagens = []

    id_atendimento = 0
    atual = {}

    for linha in linhas:

        linha = str(linha).strip()

        if linha.startswith("Operador:"):
            id_atendimento += 1

            atual = {
                "id_atendimento": id_atendimento,
                "atendente": linha.replace("Operador:", "").strip()
            }

        elif "Nome:" in linha and "Protocolo:" in linha:

            match = PADRAO_CABECALHO.search(linha)

            if match:
                (
                    usuario,
                    protocolo,
                    email,
                    empresa,
                    ip,
                    hora_fila,
                    setor,
                    classificacao,
                    avaliacao
                ) = match.groups()

                atual.update({
                    "usuario": usuario.strip(),
                    "protocolo": protocolo.strip(),
                    "email": email.strip(),
                    "empresa": empresa.strip(),
                    "ip": ip.strip(),
                    "hora_fila": hora_fila.strip(),
                    "setor": setor.strip(),
                    "classificacao": classificacao.strip(),
                    "avaliacao": avaliacao.strip()
                })

                if atual.get("protocolo"):
                    dados_atendimentos.append(atual.copy())

        elif re.match(r'\d{2}/\d{2}/\d{2}', linha):

            match = re.match(
                r'(\d{2}/\d{2}/\d{2}) (\d{2}:\d{2}) - (.*)',
                linha
            )

            if match:
                data, hora, resto = match.groups()

                autor = None
                mensagem = None

                if resto.startswith("[Operador:"):
                    match_op = re.match(
                        r'\[Operador:\s*(.*?)\]:\s*(.*)',
                        resto
                    )

                    if match_op:
                        autor, mensagem = match_op.groups()

                else:
                    match_user = re.match(
                        r'(.*?)\s*\[.*?\]:\s*(.*)',
                        resto
                    )

                    if match_user:
                        autor, mensagem = match_user.groups()
                    else:
                        partes = resto.split(":", 1)

                        if len(partes) == 2:
                            autor = partes[0].strip()
                            mensagem = partes[1].strip()
                        else:
                            autor = resto.strip()
                            mensagem = ""

                if autor and mensagem is not None:
                    dados_mensagens.append({
                        "id_atendimento": atual.get("id_atendimento"),
                        "protocolo": atual.get("protocolo"),
                        "data": data,
                        "hora": hora,
                        "autor": autor.strip(),
                        "mensagem": mensagem.strip(),
                        "avaliacao": atual.get("avaliacao")
                    })

    df_atendimentos = pd.DataFrame(dados_atendimentos)
    df_mensagens = pd.DataFrame(dados_mensagens)

    return df_atendimentos, df_mensagens


def filtrar_negativos(df_atendimentos, df_mensagens):
    avaliacoes_negativas = ["Ruim", "Péssimo"]

    df_atendimentos_negativo = df_atendimentos[
        df_atendimentos["avaliacao"].isin(avaliacoes_negativas)
    ].copy()

    df_mensagens_negativo = df_mensagens[
        df_mensagens["protocolo"].isin(
            df_atendimentos_negativo["protocolo"]
        )
    ].copy()

    return df_atendimentos_negativo, df_mensagens_negativo