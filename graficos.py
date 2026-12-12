"""Gráficos do trabalho (Plotly)."""
import numpy as np
import plotly.graph_objects as go
from dados import ESTRATEGIAS
from parte3 import medidas_de_risco

CORES = {  # uma cor fixa por estratégia (paleta validada para daltonismo)
    "Estratégia 1": "#257de0",
    "Estratégia 2": "#f47230",
    "Estratégia 3": "#00b894",
}


def grafico_custos_ordenados(absorvido):
    """Custos não repassados em ordem crescente, com VaR e CVaR de 5% destacados."""
    fig = go.Figure()
    n = len(absorvido)
    posicoes = np.arange(1, n + 1)

    # Faixa dos 5% piores cenários (posições 96 a 100)
    fig.add_vrect(x0=95.5, x1=n + 0.5, fillcolor="#999999", opacity=0.15,
                  line_width=0)

    for est in ESTRATEGIAS:
        custos_mi = np.sort(absorvido[est].to_numpy()) / 1e6
        risco = medidas_de_risco(absorvido[est])
        cor = CORES[est]

        fig.add_trace(go.Scatter(
            x=posicoes, y=custos_mi, mode="lines+markers", name=est,
            line=dict(color=cor, width=2), marker=dict(size=5),
            hovertemplate="Posição %{x}<br>R$ %{y:.2f} mi<extra>" + est + "</extra>",
        ))
        # VaR: ponto na posição 95
        fig.add_trace(go.Scatter(
            x=[95], y=[risco["VaR_5%"] / 1e6], mode="markers",
            marker=dict(color=cor, size=11, symbol="diamond",
                        line=dict(color="white", width=2)),
            name=f"VaR – {est}", showlegend=False,
            hovertemplate="VaR 5%: R$ %{y:.2f} mi<extra>" + est + "</extra>",
        ))
        # CVaR: linha tracejada sobre a faixa dos 5% piores
        fig.add_trace(go.Scatter(
            x=[95.5, n + 0.5], y=[risco["CVaR_5%"] / 1e6] * 2, mode="lines",
            line=dict(color=cor, width=2, dash="dash"),
            name=f"CVaR – {est}", showlegend=False,
            hovertemplate="CVaR 5%: R$ %{y:.2f} mi<extra>" + est + "</extra>",
        ))

    fig.add_hline(y=0, line_color="#666666", line_width=1)
    fig.update_layout(
        title="Custo não repassado em ordem crescente (100 cenários)",
        xaxis_title="Posição do cenário (do menor para o maior custo)",
        yaxis_title="Custo absorvido nos 5 anos (R$ milhões)",
        template="plotly_white", hovermode="closest",
        legend=dict(orientation="h", yanchor="bottom", y=1.02, x=0),
        margin=dict(t=90, b=110),
        annotations=[dict(
            x=0, y=-0.18, xref="paper", yref="paper", showarrow=False,
            xanchor="left", font=dict(size=11, color="#666666"),
            text="Faixa cinza = 5% piores   ◆ = VaR 5% (posição 95)   "
                 "- - = CVaR 5% (média das posições 96 a 100)   "
                 "Valores negativos = ganho da distribuidora",
        )],
    )
    return fig


if __name__ == "__main__":
    from monte_carlo import gerar_cenarios
    from parte3 import custos_por_cenario

    absorvido, _ = custos_por_cenario(gerar_cenarios())
    fig = grafico_custos_ordenados(absorvido)
    fig.show()  # abre no navegador