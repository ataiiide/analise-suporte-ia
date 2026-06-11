import pandas as pd


def calcular_tempo_atendimento(df_mensagens, df_atendimentos):
    df = df_mensagens.copy()

    df["data_hora"] = pd.to_datetime(
        df["data"] + " " + df["hora"],
        format="%d/%m/%y %H:%M"
    )

    df_tempo = (
        df
        .groupby("protocolo")["data_hora"]
        .agg(inicio="min", fim="max")
        .reset_index()
    )

    df_tempo["tempo_minutos"] = (
        (df_tempo["fim"] - df_tempo["inicio"])
        .dt.total_seconds() / 60
    )

    df_tempo = df_tempo[
        df_tempo["tempo_minutos"] < 1440
    ]

    df_tempo = df_tempo.merge(
        df_atendimentos[
            ["protocolo", "empresa", "usuario", "atendente", "avaliacao"]
        ],
        on="protocolo",
        how="left"
    )

    return df_tempo


def calcular_interacoes(df_mensagens, df_atendimentos):
    df_qtd = (
        df_mensagens
        .groupby("protocolo")
        .size()
        .reset_index(name="qtd_mensagens")
    )

    def contar_falas(grupo):
        protocolo = grupo.name
        info = df_atendimentos[df_atendimentos["protocolo"] == protocolo]

        if info.empty:
            return pd.Series({
                "qtd_cliente": 0,
                "qtd_operador": 0,
                "quem_falou_mais": "desconhecido"
            })

        atendente = info["atendente"].values[0]

        qtd_cliente = grupo[grupo["autor"] != atendente].shape[0]
        qtd_operador = grupo[grupo["autor"] == atendente].shape[0]

        if qtd_cliente > qtd_operador:
            quem = "cliente"
        elif qtd_operador > qtd_cliente:
            quem = "operador"
        else:
            quem = "equilibrado"

        return pd.Series({
            "qtd_cliente": qtd_cliente,
            "qtd_operador": qtd_operador,
            "quem_falou_mais": quem
        })

    df_falas = (
        df_mensagens
        .groupby("protocolo")
        .apply(contar_falas)
        .reset_index()
    )

    df_interacoes = df_qtd.merge(
        df_falas,
        on="protocolo",
        how="left"
    )

    df_interacoes = df_interacoes.merge(
        df_atendimentos[
            ["protocolo", "empresa", "usuario", "atendente", "avaliacao"]
        ],
        on="protocolo",
        how="left"
    )

    return df_interacoes


def ranking_categoria(df):
    return (
        df["categoria"]
        .value_counts()
        .reset_index()
        .rename(columns={
            "categoria": "quantidade",
            "index": "categoria"
        })
    )