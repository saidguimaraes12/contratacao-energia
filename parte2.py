"""Parte 2: custos do consumidor e da distribuidora nos cenários dados."""
import pandas as pd
from dados import ANOS, VR, HORAS_ANO, DEMANDA_HISTORICA, ESTRATEGIAS, CENARIOS
from calculos import contratos_novos, carteira_por_ano


def nao_repasse_contratual(estrategia):
    """Custo (R$) que passa dos limites de repasse do A-0 e do A-3, em cada ano."""
    custo = {ano: 0.0 for ano in ANOS}
    for c in contratos_novos(estrategia):
        excesso_preco = max(0.0, c["preco"] - VR)
        if excesso_preco == 0:
            continue
        if c["leilao"] == "A-0":
            volume_penalizado = c["volume"]
        elif c["leilao"] == "A-3":
            limite = 0.02 * DEMANDA_HISTORICA[c["ano_leilao"] - 2]
            volume_penalizado = max(0.0, c["volume"] - limite)
        else:
            continue
        for ano in ANOS:
            if c["inicio"] <= ano <= c["fim"]:
                custo[ano] += volume_penalizado * excesso_preco * HORAS_ANO
    return custo


def avaliar(estrategia, demanda, pld):
    """Aplica as regras de sobra/falta e repasse ano a ano. Valores em R$."""
    carteira = carteira_por_ano(estrategia)
    nr = nao_repasse_contratual(estrategia)
    linhas = []
    for ano in ANOS:
        q = carteira.loc[ano, "volume_contratado"]
        mix = carteira.loc[ano, "preco_mix"]
        d = demanda[ano]
        p = pld[ano]
        h = HORAS_ANO

        custo_contratos = q * mix * h
        sobrecontratacao = 0.0
        subcontratacao = 0.0
        mercado_curto_prazo = 0.0  # compra (+) ou venda (-) no PLD
        multa = 0.0

        if q > d:  # sobra: tudo é vendido ao PLD
            mercado_curto_prazo = -(q - d) * h * p
            if q > 1.05 * d:
                sobrecontratacao = (q - 1.05 * d) * h * (mix - p)
        elif q < d:  # falta: compra ao PLD e paga multa
            falta = d - q
            mercado_curto_prazo = falta * h * p
            multa = falta * h * max(p, VR)
            subcontratacao = falta * h * (p - min(p, VR)) + multa

        absorvido = nr[ano] + sobrecontratacao + subcontratacao
        consumidor = custo_contratos + mercado_curto_prazo + multa - absorvido

        linhas.append({
            "ano": ano,
            "contratado_MWm": q,
            "demanda_MWm": d,
            "nivel_%": round(100 * q / d, 2),
            "mix": mix,
            "pld": p,
            "nao_repasse": nr[ano],
            "sobrecontratacao": sobrecontratacao,
            "subcontratacao": subcontratacao,
            "absorvido": absorvido,
            "consumidor": consumidor,
        })
    return pd.DataFrame(linhas).set_index("ano")


if __name__ == "__main__":
    pd.set_option("display.width", 250)
    pd.set_option("display.max_columns", None)
    pd.set_option("display.float_format", lambda x: f"{x:,.2f}")
    for cen, dados_cen in CENARIOS.items():
        for est in ESTRATEGIAS:
            r = avaliar(est, dados_cen["demanda"], dados_cen["pld"])
            print(f"\n=== {est} | {cen} ===")
            print(r)
            print(f"TOTAL absorvido: R$ {r['absorvido'].sum():,.2f} | "
                  f"TOTAL consumidor: R$ {r['consumidor'].sum():,.2f}")