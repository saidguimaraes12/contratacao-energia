"""Parte 3: sorteio dos cenários de PLD e demanda (Monte Carlo)."""
import numpy as np
import pandas as pd
from dados import (ANOS, CENARIOS, PLD_MEDIA, PLD_DESVIO,
                   CRESCIMENTO_DEMANDA, RUIDO_DEMANDA, N_CENARIOS)

SEMENTE = 42  # fixa: o sorteio sai igual em toda execução

# Ano 0 já é conhecido (igual aos cenários do professor)
DEMANDA_ANO0 = CENARIOS["Cenário 1"]["demanda"][0]  # 100
PLD_ANO0 = CENARIOS["Cenário 1"]["pld"][0]          # 135


def gerar_cenarios(n=N_CENARIOS, semente=SEMENTE):
    """Retorna uma lista de n cenários, cada um com 'demanda' e 'pld' para os anos 0 a 5."""
    rng = np.random.default_rng(semente)
    cenarios = []
    for _ in range(n):
        demanda = [DEMANDA_ANO0]
        pld = [PLD_ANO0]
        for _ano in ANOS[1:]:
            ruido = rng.uniform(-RUIDO_DEMANDA, RUIDO_DEMANDA)
            demanda.append(round(CRESCIMENTO_DEMANDA * demanda[-1] + ruido, 1))
            pld.append(round(rng.normal(PLD_MEDIA, PLD_DESVIO), 2))
        cenarios.append({"demanda": demanda, "pld": pld})
    return cenarios


if __name__ == "__main__":
    cenarios = gerar_cenarios()

    print("Primeiros 3 cenários:")
    for i, c in enumerate(cenarios[:3], start=1):
        print(f"  Cenário {i}: demanda = {c['demanda']}")
        print(f"              PLD     = {c['pld']}")

    demandas = pd.DataFrame([c["demanda"] for c in cenarios], columns=ANOS)
    plds = pd.DataFrame([c["pld"] for c in cenarios], columns=ANOS)

    print("\nDemanda por ano (MWm):")
    print(demandas.describe().loc[["mean", "min", "max"]].round(1))
    print("\nPLD por ano (R$/MWh):")
    print(plds.describe().loc[["mean", "std", "min", "max"]].round(2))