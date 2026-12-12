"""Gera o relatório em HTML com abas.

Uso:
    python relatorio.py
Gera dois arquivos:
    relatorio_completo.html  -> com as abas de explicação (para estudo)
    relatorio_professor.html -> só resultados e análises (para salvar em PDF)
"""
from pathlib import Path
import markdown
import pandas as pd

from dados import ANOS, ESTRATEGIAS, CENARIOS
from calculos import carteira_por_ano
from parte2 import avaliar
from parte3 import custos_por_cenario, medidas_de_risco
from monte_carlo import gerar_cenarios, SEMENTE
import graficos

PASTA_EXPLICACAO = Path("explicacao")
PASTA_ANALISE = Path("analise")


# ---------------------------------------------------------------- formatação

def br(valor, casas=2):
    """Formata número no padrão brasileiro: 1.234.567,89"""
    texto = f"{valor:,.{casas}f}"
    return texto.replace(",", "X").replace(".", ",").replace("X", ".")


def tabela_html(df, formatos, indice=True):
    """Converte um DataFrame em tabela HTML com formatação brasileira por coluna."""
    df = df.copy()
    for coluna, casas in formatos.items():
        df[coluna] = df[coluna].map(lambda v: br(v, casas))
    return df.to_html(index=indice, classes="tabela", border=0, escape=False)


def md_para_html(texto):
    return markdown.markdown(texto, extensions=["tables"])


# ---------------------------------------------------------------- gráficos

class Graficos:
    """Converte figuras Plotly em HTML. O plotly.js é embutido só no primeiro."""

    def __init__(self):
        self.primeiro = True

    def html(self, fig):
        trecho = fig.to_html(full_html=False, include_plotlyjs=self.primeiro,
                             config={"responsive": True, "displaylogo": False})
        self.primeiro = False
        return f'<div class="grafico">{trecho}</div>'


def ler_markdown(pasta, nome, marcacoes):
    """Lê um .md, converte para HTML e troca as marcações {{...}} pelos gráficos."""
    caminho = pasta / nome
    if not caminho.exists():
        return f'<p class="aviso">Arquivo <code>{caminho}</code> ainda não existe.</p>'
    html = md_para_html(caminho.read_text(encoding="utf-8"))
    for chave, conteudo in marcacoes.items():
        html = html.replace(f"<p>{{{{{chave}}}}}</p>", conteudo)
        html = html.replace(f"{{{{{chave}}}}}", conteudo)
    return html


# ---------------------------------------------------------------- conteúdo das partes

def conteudo_parte1(g):
    colunas = {}
    for est in ESTRATEGIAS:
        c = carteira_por_ano(est)
        colunas[(est, "Contratado (MWm)")] = c["volume_contratado"]
        colunas[(est, "Mix (R$/MWh)")] = c["preco_mix"]
    df = pd.DataFrame(colunas)
    df.index.name = "Ano"
    df_fmt = df.apply(lambda col: col.map(lambda v: br(v, 2)))
    tabela = df_fmt.to_html(classes="tabela", border=0)
    return (
        "<h2>Parte 1 – Preço mix por estratégia</h2>"
        + tabela
        + g.html(graficos.grafico_mix())
    )


def conteudo_parte2(g):
    partes = ["<h2>Parte 2 – Cenários determinísticos</h2>"]

    # Resumo dos totais
    linhas = []
    for cen, d in CENARIOS.items():
        for est in ESTRATEGIAS:
            r = avaliar(est, d["demanda"], d["pld"])
            linhas.append({"Cenário": cen, "Estratégia": est,
                           "Absorvido pela distribuidora (R$)": r["absorvido"].sum(),
                           "Pago pelos consumidores (R$)": r["consumidor"].sum()})
    resumo = pd.DataFrame(linhas)
    partes.append("<h3>Totais do período (anos 0 a 5)</h3>")
    partes.append(tabela_html(resumo, {"Absorvido pela distribuidora (R$)": 2,
                                       "Pago pelos consumidores (R$)": 2}, indice=False))

    # Detalhe ano a ano
    nomes = {"contratado_MWm": "Contratado (MWm)", "demanda_MWm": "Demanda (MWm)",
             "nivel_%": "Nível (%)", "mix": "Mix (R$/MWh)", "pld": "PLD (R$/MWh)",
             "nao_repasse": "Não repasse (R$)", "sobrecontratacao": "Sobrecontratação (R$)",
             "subcontratacao": "Subcontratação (R$)", "absorvido": "Absorvido (R$)",
             "consumidor": "Consumidores (R$)"}
    for cen, d in CENARIOS.items():
        partes.append(f"<h3>{cen}</h3>")
        partes.append(g.html(graficos.grafico_absorvido_por_ano(cen)))
        for est in ESTRATEGIAS:
            r = avaliar(est, d["demanda"], d["pld"]).rename(columns=nomes)
            r.index.name = "Ano"
            partes.append(f"<h4>{est} – {cen}</h4>")
            partes.append(tabela_html(r, {c: 2 for c in r.columns}))
    return "".join(partes)


def conteudo_parte3(g, absorvido, consumidor):
    nomes = {"media": "Valor esperado", "variancia": "Variância (R$²)",
             "desvio_padrao": "Desvio padrão", "VaR_5%": "VaR 5%", "CVaR_5%": "CVaR 5%",
             "melhor_caso": "Melhor caso", "pior_caso": "Pior caso"}
    risco = pd.DataFrame({est: medidas_de_risco(absorvido[est]) for est in ESTRATEGIAS})
    risco = risco.rename(index=nomes)
    risco_fmt = risco.apply(lambda col: col.map(lambda v: br(v, 2)))

    cons = pd.DataFrame({"Pagamento médio dos consumidores (R$)": consumidor.mean()})

    return (
        "<h2>Parte 3 – Simulação de Monte Carlo (100 cenários)</h2>"
        "<h3>Custo não repassado pela distribuidora (total dos 5 anos, R$)</h3>"
        + risco_fmt.to_html(classes="tabela", border=0)
        + g.html(graficos.grafico_custos_ordenados(absorvido))
        + "<h3>Consumidores</h3>"
        + tabela_html(cons, {"Pagamento médio dos consumidores (R$)": 2})
    )


# ---------------------------------------------------------------- montagem da página

CSS = """
:root { --cor: #257de0; --texto: #191919; --suave: #666; --borda: #e3e3e3; --fundo: #fafafa; }
* { box-sizing: border-box; }
body { font-family: "Segoe UI", system-ui, sans-serif; color: var(--texto); margin: 0;
       background: var(--fundo); line-height: 1.55; }
header { background: #fff; border-bottom: 1px solid var(--borda); padding: 24px 40px 0; }
header h1 { margin: 0 0 4px; font-size: 1.6rem; }
header p { margin: 0 0 16px; color: var(--suave); }
nav { display: flex; gap: 4px; flex-wrap: wrap; }
nav button { border: none; background: none; padding: 10px 16px; cursor: pointer;
             font-size: 0.95rem; color: var(--suave); border-bottom: 3px solid transparent; }
nav button.ativa { color: var(--cor); border-bottom-color: var(--cor); font-weight: 600; }
main { max-width: 1150px; margin: 0 auto; padding: 24px 40px 60px; }
section.aba { display: none; background: #fff; border: 1px solid var(--borda);
              border-radius: 8px; padding: 24px 32px; }
section.aba.ativa { display: block; }
h2 { color: var(--cor); margin-top: 0; }
h3 { margin-top: 32px; }
table.tabela { border-collapse: collapse; margin: 12px 0 24px; font-size: 0.85rem;
               width: 100%; overflow-x: auto; display: block; }
table.tabela th, table.tabela td { padding: 6px 10px; border-bottom: 1px solid var(--borda);
                                   text-align: right; white-space: nowrap; }
table.tabela th { background: #f2f6fc; }
section table:not(.tabela) { border-collapse: collapse; margin: 12px 0; }
section table:not(.tabela) th, section table:not(.tabela) td {
    border: 1px solid var(--borda); padding: 6px 10px; }
section table:not(.tabela) th { background: #f2f6fc; }
.grafico { margin: 16px 0 28px; }
.aviso { background: #fff4e5; padding: 8px 12px; border-radius: 6px; }
code { background: #f0f0f0; padding: 1px 5px; border-radius: 4px; }
@media print {
    body { background: #fff; }
    nav { display: none; }
    main { padding: 0; max-width: none; }
    section.aba { display: block !important; border: none; padding: 0;
                  page-break-before: always; }
    section.aba:first-of-type { page-break-before: auto; }
    .grafico { page-break-inside: avoid; }
    table.tabela { display: table; font-size: 0.72rem; }
}
"""

JS = """
function abrirAba(id) {
    document.querySelectorAll('section.aba').forEach(s => s.classList.toggle('ativa', s.id === id));
    document.querySelectorAll('nav button').forEach(b => b.classList.toggle('ativa', b.dataset.aba === id));
    window.dispatchEvent(new Event('resize'));  // redesenha os gráficos da aba aberta
}
document.querySelectorAll('nav button').forEach(b => b.onclick = () => abrirAba(b.dataset.aba));
abrirAba(document.querySelector('nav button').dataset.aba);
"""


def montar_pagina(titulo, subtitulo, abas):
    """abas = lista de (id, rótulo, html)."""
    botoes = "".join(f'<button data-aba="{i}">{r}</button>' for i, r, _ in abas)
    secoes = "".join(f'<section class="aba" id="{i}">{h}</section>' for i, _, h in abas)
    return f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titulo}</title>
<style>{CSS}</style>
</head>
<body>
<header>
  <h1>{titulo}</h1>
  <p>{subtitulo}</p>
  <nav>{botoes}</nav>
</header>
<main>{secoes}</main>
<script>{JS}</script>
</body>
</html>"""


def gerar():
    cenarios = gerar_cenarios()
    absorvido, consumidor = custos_por_cenario(cenarios)
    titulo = "Contratação de Energia de uma Distribuidora"
    subtitulo = f"Said Guimarães · Monte Carlo com {len(cenarios)} cenários (semente {SEMENTE})"

    # ---------- versão completa (estudo)
    g = Graficos()
    marcacoes = {
        "grafico_demanda_vs_remanescentes": g.html(graficos.grafico_demanda_vs_remanescentes()),
        "grafico_custos_ordenados": g.html(graficos.grafico_custos_ordenados(absorvido)),
    }
    conceitos = "".join(ler_markdown(PASTA_EXPLICACAO, n, marcacoes) for n in
                        ["01_contexto.md", "02_leiloes.md", "03_sobra_e_falta.md", "05_var_cvar.md"])
    abas_completo = [
        ("conceitos", "📘 Conceitos", conceitos),
        ("p1", "Parte 1 – Mix", conteudo_parte1(g)
         + "<hr>" + ler_markdown(PASTA_EXPLICACAO, "07_preco_mix.md", marcacoes)),
        ("p2", "Parte 2 – Cenários", conteudo_parte2(g)
         + "<hr>" + ler_markdown(PASTA_EXPLICACAO, "04_resultados_parte2.md", marcacoes)),
        ("p3", "Parte 3 – Monte Carlo", conteudo_parte3(g, absorvido, consumidor)
         + "<hr>" + ler_markdown(PASTA_EXPLICACAO, "06_resultados_parte3.md", marcacoes)),
    ]
    Path("relatorio_completo.html").write_text(
        montar_pagina(titulo, subtitulo, abas_completo), encoding="utf-8")

    # ---------- versão do professor (sem teoria)
    g = Graficos()
    abas_prof = [
        ("premissas", "Premissas", ler_markdown(PASTA_ANALISE, "00_premissas.md", {})),
        ("p1", "Parte 1 – Mix", conteudo_parte1(g)
         + ler_markdown(PASTA_ANALISE, "01_parte1.md", {})),
        ("p2", "Parte 2 – Cenários", conteudo_parte2(g)
         + ler_markdown(PASTA_ANALISE, "02_parte2.md", {})),
        ("p3", "Parte 3 – Monte Carlo", conteudo_parte3(g, absorvido, consumidor)
         + ler_markdown(PASTA_ANALISE, "03_parte3.md", {})),
    ]
    Path("relatorio_professor.html").write_text(
        montar_pagina(titulo, subtitulo, abas_prof), encoding="utf-8")

    print("Gerados: relatorio_completo.html e relatorio_professor.html")


if __name__ == "__main__":
    gerar()