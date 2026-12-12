"""Gera o relatório em HTML com abas.

Uso:
    python relatorio.py
Gera dois arquivos:
    relatorio_completo.html  -> com as explicações (para estudo)
    relatorio_professor.html -> só resultados e análises (para salvar em PDF)
"""
from pathlib import Path
import markdown
from markdown.extensions.toc import slugify_unicode
import pandas as pd

from dados import ANOS, ESTRATEGIAS, CENARIOS
from calculos import carteira_por_ano
from parte2 import avaliar
from parte3 import custos_por_cenario, medidas_de_risco
from monte_carlo import gerar_cenarios, SEMENTE
import graficos

PASTA_EXPLICACAO = Path("explicacao")
PASTA_ANALISE = Path("analise")
CLASSE = {est: f"e{i}" for i, est in enumerate(ESTRATEGIAS, start=1)}  # e1, e2, e3


# ================================================================ formatação

def br(valor, casas=2):
    """1234567.891 -> '1.234.567,89'"""
    texto = f"{valor:,.{casas}f}"
    return texto.replace(",", "X").replace(".", ",").replace("X", ".")


def reais(valor):
    return f"R$ {br(valor)}"


def milhoes(valor):
    return f"R$ {br(valor / 1e6)} mi"


def tag(est):
    """Etiqueta colorida com o nome da estratégia."""
    return f'<span class="tag {CLASSE[est]}">{est}</span>'


def prejuizo(valor, formato=reais, vermelho=True):
    """Valor de prejuízo com cor: vermelho = perda, verde = ganho."""
    classe = ("perda" if vermelho else "") if valor > 0 else "ganho" if valor < 0 else ""
    extra = ' <small>(ganho)</small>' if valor < 0 else ""
    return f'<span class="{classe}">{formato(valor)}{extra}</span>'


def tabela(cabecalho, linhas, destaque_coluna=None):
    """Monta uma tabela HTML. cabecalho e linhas são listas de strings HTML."""
    th = "".join(f"<th>{c}</th>" for c in cabecalho)
    corpo = ""
    for linha in linhas:
        corpo += "<tr>" + "".join(f"<td>{c}</td>" for c in linha) + "</tr>"
    return f'<div class="tabela-wrap"><table class="tabela"><thead><tr>{th}</tr></thead><tbody>{corpo}</tbody></table></div>'


def cartao(rotulo, valor, detalhe, est=None):
    """Cartão de destaque (número grande)."""
    classe = CLASSE.get(est, "")
    return (f'<div class="kpi {classe}"><div class="kpi-rotulo">{rotulo}</div>'
            f'<div class="kpi-valor">{valor}</div><div class="kpi-detalhe">{detalhe}</div></div>')


def bloco(titulo, conteudo, classe=""):
    return f'<div class="bloco {classe}"><h3>{titulo}</h3>{conteudo}</div>'


def detalhes(titulo, conteudo):
    return f'<details><summary>{titulo}</summary><div class="det-corpo">{conteudo}</div></details>'


# ================================================================ gráficos

class Graficos:
    """Converte figuras Plotly em HTML. O plotly.js é embutido só no primeiro."""

    def __init__(self):
        self.primeiro = True

    def html(self, fig, altura=380, margem_inferior=50):
        fig.update_layout(
            title=None, height=altura, margin=dict(l=60, r=20, t=40, b=margem_inferior),
            font=dict(family="Segoe UI, system-ui, sans-serif", size=12, color="#3d3d3d"),
            paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
            legend=dict(orientation="h", yanchor="bottom", y=1.02, x=0, title=None),
        )
        trecho = fig.to_html(full_html=False, include_plotlyjs=self.primeiro,
                             config={"responsive": True, "displaylogo": False})
        self.primeiro = False
        return f'<div class="grafico">{trecho}</div>'


def ler_markdown(pasta, nome, marcacoes=None):
    """Lê um .md, converte para HTML e troca as marcações {{...}} pelos gráficos."""
    caminho = pasta / nome
    if not caminho.exists():
        return f'<p class="aviso">Arquivo <code>{caminho}</code> ainda não existe.</p>'
    html = markdown.markdown(caminho.read_text(encoding="utf-8"), extensions=["tables"])
    for chave, conteudo in (marcacoes or {}).items():
        html = html.replace(f"<p>{{{{{chave}}}}}</p>", conteudo)
        html = html.replace(f"{{{{{chave}}}}}", conteudo)
    return f'<div class="texto">{html}</div>'


def pagina_conceitos(nomes, marcacoes):
    """Aba de conceitos: índice fixo à esquerda + textos à direita."""
    cartoes, indice = "", ""
    for n, nome in enumerate(nomes, start=1):
        caminho = PASTA_EXPLICACAO / nome
        if not caminho.exists():
            cartoes += f'<p class="aviso">Arquivo <code>{caminho}</code> ainda não existe.</p>'
            continue
        md = markdown.Markdown(extensions=["tables", "toc"], extension_configs={"toc": {
            "slugify": lambda texto, sep, n=n: f"c{n}-" + slugify_unicode(texto, sep)}})
        html = md.convert(caminho.read_text(encoding="utf-8"))
        for chave, conteudo in marcacoes.items():
            html = html.replace(f"<p>{{{{{chave}}}}}</p>", conteudo).replace(f"{{{{{chave}}}}}", conteudo)
        cartoes += f'<div class="texto">{html}</div>'
        for h1 in md.toc_tokens:
            indice += f'<a class="i1" href="#{h1["id"]}"><span>{n}</span>{h1["name"]}</a>'
            for h2 in h1["children"]:
                indice += f'<a class="i2" href="#{h2["id"]}">{h2["name"]}</a>'
    return (f'<div class="conceitos"><aside class="indice"><div class="indice-titulo">Nesta aba</div>'
            f'{indice}</aside><div>{cartoes}</div></div>')


# ================================================================ Parte 1

def conteudo_parte1(g):
    carteiras = {est: carteira_por_ano(est) for est in ESTRATEGIAS}
    media_pond = {est: (c["volume_contratado"] * c["preco_mix"]).sum() / c["volume_contratado"].sum()
                  for est, c in carteiras.items()}
    melhor = min(media_pond, key=media_pond.get)

    cartoes = "".join(
        cartao("Mix médio ponderado (anos 0–5)", f"R$ {br(v)}/MWh",
               "✔ menor preço médio" if est == melhor else "&nbsp;", est)
        for est, v in media_pond.items())

    linhas = []
    for ano in ANOS:
        mixes = {est: carteiras[est].loc[ano, "preco_mix"] for est in ESTRATEGIAS}
        menor = min(mixes.values())
        linhas.append([f"Ano {ano}"] + [
            f'<b>{br(v)}</b>' if v == menor else br(v) for v in mixes.values()])
    linhas.append(["<b>Média ponderada</b>"] + [
        f"<b>{br(v)}</b>" if est == melhor else br(v) for est, v in media_pond.items()])
    tab_mix = tabela(["Ano"] + [tag(e) for e in ESTRATEGIAS], linhas)

    linhas_vol = [[f"Ano {ano}"] + [br(carteiras[e].loc[ano, "volume_contratado"])
                                    for e in ESTRATEGIAS] for ano in ANOS]
    tab_vol = tabela(["Ano"] + [tag(e) for e in ESTRATEGIAS], linhas_vol)

    return (
        '<h2>Parte 1 · Preço mix por estratégia</h2>'
        '<p class="lead">Preço médio ponderado (R$/MWh) de todos os contratos vigentes em cada ano: '
        'remanescentes + compras novas.</p>'
        f'<div class="kpis">{cartoes}</div>'
        '<div class="grade">'
        + bloco("Preço mix por ano (R$/MWh)", tab_mix + '<p class="nota">Em negrito: menor mix do ano.</p>')
        + bloco("Evolução do mix", g.html(graficos.grafico_mix(), 340))
        + '</div>'
        + detalhes("Volume contratado por ano (MWm)", tab_vol)
    )


# ================================================================ Parte 2

def conteudo_parte2(g):
    res = {(cen, est): avaliar(est, d["demanda"], d["pld"])
           for cen, d in CENARIOS.items() for est in ESTRATEGIAS}

    cartoes = ""
    for cen in CENARIOS:
        prej = {est: res[(cen, est)]["absorvido"].sum() for est in ESTRATEGIAS}
        cons = {est: res[(cen, est)]["consumidor"].sum() for est in ESTRATEGIAS}
        e_d = min(prej, key=prej.get)
        e_c = min(cons, key=cons.get)
        valor = milhoes(prej[e_d]) if prej[e_d] >= 0 else f'<span class="ganho">{milhoes(-prej[e_d])}</span>'
        detalhe = e_d if prej[e_d] >= 0 else f"{e_d} · ganho (prejuízo negativo)"
        cartoes += cartao(f"{cen} · melhor resultado da distribuidora", valor, detalhe, e_d)
        cartoes += cartao(f"{cen} · menor custo aos consumidores", milhoes(cons[e_c]), e_c, e_c)

    # Resumo: linhas = estratégias, colunas = cenários
    cab = ["Estratégia"]
    for cen in CENARIOS:
        cab += [f"{cen}<br><small>Prejuízo da distribuidora</small>",
                f"{cen}<br><small>Pago pelos consumidores</small>"]
    linhas = []
    for est in ESTRATEGIAS:
        linha = [tag(est)]
        for cen in CENARIOS:
            r = res[(cen, est)]
            linha += [prejuizo(r["absorvido"].sum()), reais(r["consumidor"].sum())]
        linhas.append(linha)
    resumo = tabela(cab, linhas)

    graficos_cen = "".join(
        bloco(f"Prejuízo da distribuidora por ano · {cen}",
              g.html(graficos.grafico_absorvido_por_ano(cen), 320))
        for cen in CENARIOS)

    # Detalhe ano a ano (recolhido)
    det = ""
    for cen in CENARIOS:
        for est in ESTRATEGIAS:
            r = res[(cen, est)]
            linhas = [[f"Ano {a}", br(r.loc[a, "contratado_MWm"]), br(r.loc[a, "demanda_MWm"]),
                       br(r.loc[a, "nivel_%"]), br(r.loc[a, "mix"]), br(r.loc[a, "pld"]),
                       reais(r.loc[a, "nao_repasse"]), reais(r.loc[a, "sobrecontratacao"]),
                       reais(r.loc[a, "subcontratacao"]), prejuizo(r.loc[a, "absorvido"]),
                       reais(r.loc[a, "consumidor"])] for a in ANOS]
            linhas.append(["<b>Total</b>", "", "", "", "", "",
                           reais(r["nao_repasse"].sum()), reais(r["sobrecontratacao"].sum()),
                           reais(r["subcontratacao"].sum()), f'<b>{prejuizo(r["absorvido"].sum())}</b>',
                           f'<b>{reais(r["consumidor"].sum())}</b>'])
            cab_det = ["Ano", "Contratado<br>(MWm)", "Demanda<br>(MWm)", "Nível<br>(%)",
                       "Mix<br>(R$/MWh)", "PLD<br>(R$/MWh)", "Não repasse<br>contratual",
                       "Sobre-<br>contratação", "Sub-<br>contratação",
                       "Prejuízo da<br>distribuidora", "Pago pelos<br>consumidores"]
            det += detalhes(f"{tag(est)} · {cen} · detalhe ano a ano", tabela(cab_det, linhas))

    return (
        '<h2>Parte 2 · Cenários determinísticos</h2>'
        '<p class="lead">Resultados das três estratégias nos dois cenários de demanda e PLD do enunciado '
        '(totais dos anos 0 a 5). Prejuízo negativo = ganho da distribuidora.</p>'
        f'<div class="kpis">{cartoes}</div>'
        + bloco("Resumo do período", resumo)
        + f'<div class="grade">{graficos_cen}</div>'
        + '<h3 class="sub">Detalhe ano a ano</h3>' + det
    )


# ================================================================ Parte 3

def conteudo_parte3(g, absorvido, consumidor):
    risco = {est: medidas_de_risco(absorvido[est]) for est in ESTRATEGIAS}
    cons_medio = consumidor.mean()

    def menor(chave):
        return min(ESTRATEGIAS, key=lambda e: risco[e][chave])

    e_media, e_var, e_cvar = menor("media"), menor("VaR_5%"), menor("CVaR_5%")
    e_cons = cons_medio.idxmin()
    cartoes = (
        cartao("Menor prejuízo esperado", milhoes(risco[e_media]["media"]), e_media, e_media)
        + cartao("Menor VaR 5%", milhoes(risco[e_var]["VaR_5%"]), e_var, e_var)
        + cartao("Menor CVaR 5%", milhoes(risco[e_cvar]["CVaR_5%"]), e_cvar, e_cvar)
        + cartao("Menor pagamento médio dos consumidores", milhoes(cons_medio[e_cons]), e_cons, e_cons)
    )

    medidas = [("Valor esperado", "media"), ("Desvio padrão", "desvio_padrao"),
               ("VaR 5%", "VaR_5%"), ("CVaR 5%", "CVaR_5%"),
               ("Melhor caso", "melhor_caso"), ("Pior caso", "pior_caso")]
    linhas = []
    for rotulo, chave in medidas:
        valores = {e: risco[e][chave] for e in ESTRATEGIAS}
        melhor = min(valores.values())
        linhas.append([rotulo] + [
            f"<b>{prejuizo(v, vermelho=False)}</b>" if v == melhor else prejuizo(v, vermelho=False)
            for v in valores.values()])
    linhas.append(["Variância (R$²)"] + [br(risco[e]["variancia"], 0) for e in ESTRATEGIAS])
    tab_risco = tabela(["Medida"] + [tag(e) for e in ESTRATEGIAS], linhas)

    menor_cons = cons_medio.min()
    tab_cons = tabela(["Estratégia", "Pagamento médio<br>(R$ milhões)"],
                      [[tag(e), f"<b>{br(cons_medio[e] / 1e6)}</b>" if cons_medio[e] == menor_cons
                        else br(cons_medio[e] / 1e6)] for e in ESTRATEGIAS])

    return (
        '<h2>Parte 3 · Simulação de Monte Carlo</h2>'
        f'<p class="lead">{len(absorvido)} cenários equiprováveis de PLD e demanda, os mesmos para as três '
        'estratégias. Valores do prejuízo da distribuidora somados nos anos 0 a 5.</p>'
        f'<div class="kpis">{cartoes}</div>'
        + bloco("Prejuízo da distribuidora em ordem crescente",
                g.html(graficos.grafico_custos_ordenados(absorvido), 480, 100))
        + '<div class="grade grade-2-1">'
        + bloco("Medidas de risco · prejuízo da distribuidora",
                tab_risco + '<p class="nota">Em negrito: melhor valor de cada medida.</p>')
        + bloco("Consumidores", tab_cons + '<p class="nota">Total dos anos 0 a 5, média dos 100 cenários.</p>')
        + '</div>'
    )


# ================================================================ página

CSS = """
:root {
  --azul: #257de0; --laranja: #f47230; --verde-e: #00b894;
  --texto: #1f2328; --suave: #656d76; --borda: #e4e7eb; --fundo: #f4f6f9; --cartao: #ffffff;
  --perda: #c93c37; --ganho: #1a7f37;
}
* { box-sizing: border-box; }
body { margin: 0; font-family: "Segoe UI", system-ui, -apple-system, sans-serif;
       color: var(--texto); background: var(--fundo); line-height: 1.55; font-size: 15px; }
header { background: #102a43; color: #fff; padding: 28px 0 0; position: sticky; top: 0; z-index: 10;
         box-shadow: 0 2px 8px rgba(0,0,0,.15); }
.topo { max-width: 1200px; margin: 0 auto; padding: 0 32px; }
header h1 { margin: 0; font-size: 1.5rem; font-weight: 600; }
header p { margin: 4px 0 18px; color: #9fb3c8; font-size: .9rem; }
nav { display: flex; gap: 2px; flex-wrap: wrap; }
nav button { border: none; background: none; color: #bcccdc; padding: 10px 18px; cursor: pointer;
             font: inherit; font-size: .92rem; border-radius: 8px 8px 0 0; }
nav button:hover { color: #fff; background: rgba(255,255,255,.06); }
nav button.ativa { background: var(--fundo); color: var(--texto); font-weight: 600; }
main { max-width: 1200px; margin: 0 auto; padding: 28px 32px 80px; }
section.aba { display: none; }
section.aba.ativa { display: block; }
h2 { font-size: 1.45rem; margin: 0 0 4px; }
h3 { font-size: 1.02rem; margin: 0 0 12px; }
h3.sub { margin: 32px 0 12px; }
.lead { color: var(--suave); margin: 0 0 22px; max-width: 820px; }
.kpis { display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 14px; margin-bottom: 22px; }
.kpi { background: var(--cartao); border: 1px solid var(--borda); border-left: 5px solid #9aa5b1;
       border-radius: 10px; padding: 14px 18px; }
.kpi.e1 { border-left-color: var(--azul); } .kpi.e2 { border-left-color: var(--laranja); }
.kpi.e3 { border-left-color: var(--verde-e); }
.kpi-rotulo { font-size: .8rem; color: var(--suave); text-transform: uppercase; letter-spacing: .03em; }
.kpi-valor { font-size: 1.55rem; font-weight: 700; margin: 4px 0 2px; }
.kpi-detalhe { font-size: .88rem; color: var(--suave); }
.bloco { background: var(--cartao); border: 1px solid var(--borda); border-radius: 10px;
         padding: 20px 22px; margin-bottom: 18px; min-width: 0; }
.grade { display: grid; grid-template-columns: 1fr 1fr; gap: 18px; }
.grade-2-1 { grid-template-columns: 5fr 2fr; }
.grade > .bloco { margin-bottom: 0; }
.grade + * { margin-top: 18px; }
.tabela-wrap { overflow-x: auto; }
table { border-collapse: collapse; width: 100%; font-size: .87rem; }
th, td { padding: 8px 10px; border-bottom: 1px solid var(--borda); text-align: right; white-space: nowrap; }
th { font-weight: 600; color: var(--suave); font-size: .8rem; vertical-align: bottom; }
th:first-child, td:first-child { text-align: left; }
tbody tr:hover { background: #f8fafc; }
tbody tr:last-child td { border-bottom: none; }
.texto table { margin: 12px 0 18px; border: 1px solid var(--borda); border-radius: 8px; }
.texto th { background: #f4f6f9; text-align: left; }
.texto td { text-align: left; white-space: normal; }
.tag { display: inline-block; padding: 2px 10px; border-radius: 999px; font-size: .8rem; font-weight: 600;
       color: #fff; white-space: nowrap; }
.tag.e1 { background: var(--azul); } .tag.e2 { background: var(--laranja); } .tag.e3 { background: #00977a; }
.perda { color: var(--perda); } .ganho { color: var(--ganho); }
.nota { font-size: .82rem; color: var(--suave); margin: 10px 0 0; }
details { background: var(--cartao); border: 1px solid var(--borda); border-radius: 10px; margin-bottom: 10px; }
summary { cursor: pointer; padding: 12px 18px; font-weight: 600; font-size: .92rem; }
summary:hover { background: #f8fafc; border-radius: 10px; }
.det-corpo { padding: 0 18px 16px; }
.texto { background: var(--cartao); border: 1px solid var(--borda); border-radius: 10px;
         padding: 22px 28px; margin-bottom: 18px; }
.texto h1 { font-size: 1.3rem; margin-top: 0; color: #102a43; }
.texto h2 { font-size: 1.1rem; margin-top: 26px; }
.texto h3 { font-size: 1rem; margin-top: 20px; }
.conceitos { display: grid; grid-template-columns: 250px 1fr; gap: 22px; align-items: start; }
.indice { position: sticky; top: 175px; background: var(--cartao); border: 1px solid var(--borda);
          border-radius: 10px; padding: 14px 10px; max-height: calc(100vh - 195px); overflow-y: auto; }
.indice-titulo { font-size: .75rem; text-transform: uppercase; letter-spacing: .05em; color: var(--suave);
                 padding: 0 10px 8px; }
.indice a { display: block; text-decoration: none; color: var(--texto); border-radius: 6px; }
.indice a:hover { background: #eef3fb; color: var(--azul); }
.indice a.i1 { font-weight: 600; font-size: .9rem; padding: 7px 10px; margin-top: 4px; }
.indice a.i1 span { display: inline-flex; width: 20px; height: 20px; border-radius: 50%; background: #102a43;
                    color: #fff; font-size: .72rem; align-items: center; justify-content: center; margin-right: 8px; }
.indice a.i2 { font-size: .84rem; color: var(--suave); padding: 4px 10px 4px 38px; }
.texto h1, .texto h2, .texto h3 { scroll-margin-top: 180px; }
.texto h2 { padding-top: 14px; border-top: 1px solid var(--borda); }
.texto h1 + h2, .texto h1 + p + h2 { border-top: none; }
.texto table { width: 100%; }
@media (max-width: 900px) { .conceitos { grid-template-columns: 1fr; } .indice { position: static; max-height: none; } }
.explicacao-titulo { margin: 34px 0 12px; font-size: 1.1rem; color: #102a43; }
.aviso { background: #fff8e6; border: 1px solid #f5d48a; padding: 10px 14px; border-radius: 8px; }
code { background: #eef1f4; padding: 1px 6px; border-radius: 4px; }
@media (max-width: 900px) { .grade, .grade-2-1 { grid-template-columns: 1fr; } }
@media print {
  body { background: #fff; font-size: 11pt; }
  header { position: static; background: #fff; color: #000; box-shadow: none; padding-top: 0; }
  header p { color: #555; }
  nav { display: none; }
  main { padding: 0; max-width: none; }
  section.aba { display: block !important; page-break-before: always; }
  section.aba:first-of-type { page-break-before: auto; }
  .bloco, .kpi, .texto, details { border-color: #ccc; break-inside: avoid; }
  .grade, .grade-2-1, .conceitos { grid-template-columns: 1fr; }
  .indice { display: none; }
  summary { list-style: none; }
}
"""

JS = """
function abrirAba(id) {
  document.querySelectorAll('section.aba').forEach(s => s.classList.toggle('ativa', s.id === id));
  document.querySelectorAll('nav button').forEach(b => b.classList.toggle('ativa', b.dataset.aba === id));
  window.scrollTo(0, 0);
  window.dispatchEvent(new Event('resize'));
}
document.querySelectorAll('nav button').forEach(b => b.onclick = () => abrirAba(b.dataset.aba));
document.querySelectorAll('details').forEach(d => d.addEventListener('toggle', () =>
  window.dispatchEvent(new Event('resize'))));
window.addEventListener('beforeprint', () => document.querySelectorAll('details').forEach(d => d.open = true));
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
<header><div class="topo">
  <h1>{titulo}</h1>
  <p>{subtitulo}</p>
  <nav>{botoes}</nav>
</div></header>
<main>{secoes}</main>
<script>{JS}</script>
</body>
</html>"""


def explicacao(nome, marcacoes=None):
    return ('<h3 class="explicacao-titulo">📘 Entendendo os resultados</h3>'
            + ler_markdown(PASTA_EXPLICACAO, nome, marcacoes))


def gerar():
    cenarios = gerar_cenarios()
    absorvido, consumidor = custos_por_cenario(cenarios)
    titulo = "Contratação de Energia de uma Distribuidora"
    subtitulo = f"Said Guimarães · Monte Carlo com {len(cenarios)} cenários (semente {SEMENTE})"

    # ---------- versão completa (estudo)
    g = Graficos()
    marcacoes = {
        "grafico_demanda_vs_remanescentes": g.html(graficos.grafico_demanda_vs_remanescentes(), 340),
    }
    conceitos = pagina_conceitos(
        ["01_contexto.md", "02_leiloes.md", "03_sobra_e_falta.md", "05_var_cvar.md"], marcacoes)
    abas_completo = [
        ("conceitos", "📘 Conceitos", conceitos),
        ("p1", "Parte 1 · Mix", conteudo_parte1(g) + explicacao("07_preco_mix.md")),
        ("p2", "Parte 2 · Cenários", conteudo_parte2(g) + explicacao("04_resultados_parte2.md")),
        ("p3", "Parte 3 · Monte Carlo", conteudo_parte3(g, absorvido, consumidor)
         + explicacao("06_resultados_parte3.md",
                      {"grafico_custos_ordenados": '<p class="nota">(gráfico no início desta aba)</p>'})),
    ]
    Path("relatorio_completo.html").write_text(
        montar_pagina(titulo, subtitulo, abas_completo), encoding="utf-8")

    # ---------- versão do professor (sem teoria)
    g = Graficos()
    abas_prof = [
        ("premissas", "Premissas", ler_markdown(PASTA_ANALISE, "00_premissas.md")),
        ("p1", "Parte 1 · Mix", conteudo_parte1(g) + ler_markdown(PASTA_ANALISE, "01_parte1.md")),
        ("p2", "Parte 2 · Cenários", conteudo_parte2(g) + ler_markdown(PASTA_ANALISE, "02_parte2.md")),
        ("p3", "Parte 3 · Monte Carlo", conteudo_parte3(g, absorvido, consumidor)
         + ler_markdown(PASTA_ANALISE, "03_parte3.md")),
    ]
    Path("relatorio_professor.html").write_text(
        montar_pagina(titulo, subtitulo, abas_prof), encoding="utf-8")

    print("Gerados: relatorio_completo.html e relatorio_professor.html")


if __name__ == "__main__":
    gerar()