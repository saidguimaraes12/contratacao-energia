"""Parte 3: custos não repassados nos 100 cenários e medidas de risco."""
import numpy as np
import pandas as pd
from dados import ESTRATEGIAS
from parte2 import avaliar
from monte_carlo import gerar_cenarios


def custos_por_cenario(cenarios):
    """Tabela: uma linha por cenário, uma coluna por estratégia (absorvido e consumidor, 5 anos)."""
    absorvido = {est: [] for est in ESTRATEGIAS}
    consumidor = {est: [] for est in ESTRATEGIAS}
    for c in cenarios:
        for est in ESTRATEGIAS:
            r = avaliar(est, c["demanda"], c["pld"])
            absorvido[est].append(r["absorvido"].sum())
            consumidor[est].append(r["consumidor"].sum())
    return pd.DataFrame(absorvido), pd.DataFrame(consumidor)


def medidas_de_risco(custos, alfa=0.05):
    """Média, variância, desvio, VaR e CVaR de uma lista de custos (perda = valor alto)."""
    ordenados = np.sort(np.asarray(custos))      # do menor para o maior
    n = len(ordenados)
    n_cauda = int(round(alfa * n))               # 5 piores de 100
    var = ordenados[n - n_cauda - 1]             # posição 95 (índice 94)
    cvar = ordenados[n - n_cauda:].mean()        # média das posições 96 a 100
    return {
        "media": ordenados.mean(),
        "variancia": ordenados.var(),            # cenários equiprováveis (1/N)
        "desvio_padrao": ordenados.std(),
        "VaR_5%": var,
        "CVaR_5%": cvar,
        "melhor_caso": ordenados[0],
        "pior_caso": ordenados[-1],
    }


if __name__ == "__main__":
    pd.set_option("display.width", 250)
    pd.set_option("display.float_format", lambda x: f"{x:,.2f}")

    cenarios = gerar_cenarios()
    absorvido, consumidor = custos_por_cenario(cenarios)

    print("Custo NÃO repassado (distribuidora), total dos 5 anos, em R$:")
    print(pd.DataFrame({est: medidas_de_risco(absorvido[est]) for est in ESTRATEGIAS}))

    print("\nPagamento dos consumidores, total dos 5 anos, em R$ (média):")
    print(consumidor.mean())