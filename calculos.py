"""Parte 1: contratos ativos em cada ano e preço mix."""
import pandas as pd
from dados import ANOS, REMANESCENTES, LEILOES, PRECOS_LEILAO, ESTRATEGIAS


def contratos_novos(estrategia):
    """Lista todos os contratos novos de uma estratégia, com os anos em que entregam."""
    contratos = []
    for leilao, volumes in ESTRATEGIAS[estrategia].items():
        for ano_leilao, volume in enumerate(volumes):
            if volume == 0:
                continue
            inicio = ano_leilao + LEILOES[leilao]["atraso"]
            fim = inicio + LEILOES[leilao]["duracao"] - 1
            contratos.append({
                "leilao": leilao,
                "ano_leilao": ano_leilao,
                "volume": volume,
                "preco": PRECOS_LEILAO[leilao][ano_leilao],
                "inicio": inicio,
                "fim": fim,
            })
    return contratos


def carteira_por_ano(estrategia):
    """Tabela com volume e preço mix da carteira em cada ano."""
    novos = contratos_novos(estrategia)
    linhas = []
    for ano in ANOS:
        rem = REMANESCENTES[ano]
        volume = rem["volume"]
        custo = rem["volume"] * rem["preco"]
        for c in novos:
            if c["inicio"] <= ano <= c["fim"]:
                volume += c["volume"]
                custo += c["volume"] * c["preco"]
        linhas.append({
            "ano": ano,
            "volume_contratado": round(volume, 2),
            "preco_mix": round(custo / volume, 2),
        })
    return pd.DataFrame(linhas).set_index("ano")


if __name__ == "__main__":
    for nome in ESTRATEGIAS:
        print(f"\n{nome}")
        print(carteira_por_ano(nome))