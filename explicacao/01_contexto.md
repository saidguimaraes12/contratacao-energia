# Contexto do trabalho

## A história

Somos uma **distribuidora** (tipo a Amazonas Energia). Ela não produz energia,
só entrega aos consumidores cativos (casas, comércio). Pela lei, precisa
**comprar 100% da energia que seus clientes consomem**, por meio de
**leilões regulados** (ACR), geralmente com anos de antecedência.

O problema: ela compra **antes de saber** quanto os clientes vão consumir e
quanto a energia vai valer no mercado de curto prazo (PLD). O trabalho inteiro
gira em torno dessa aposta.

## Unidades

- **MWm (megawatt médio):** energia equivalente a 1 MW ligado o tempo todo.
  Em um ano, 1 MWm = 1 MW × 8.760 h = **8.760 MWh**.
- **R$/MWh:** preço por quantidade de energia (não por tempo).
  1 MWh = 1.000 kWh, então R$ 102/MWh = **R$ 0,102/kWh**.
  A conta de luz residencial é bem mais cara porque inclui rede, encargos e impostos.

**Exemplo (ano 0):** 100 MWm a R$ 102/MWh
→ 100 × 8.760 = 876.000 MWh
→ 876.000 × 102 = **R$ 89.352.000 por ano**.

## Tabela 1 – Contratos remanescentes

São contratos que a distribuidora **já assinou no passado** e que continuam
entregando energia, mas vão vencendo ao longo dos anos.

| Ano | Volume ativo (MWm) | Preço médio (R$/MWh) |
|-----|--------------------|----------------------|
| 0   | 100                | 102                  |
| 1   | 80                 | 112                  |
| 2   | 75                 | 98                   |
| 3   | 45                 | 107                  |
| 4   | 30                 | 89                   |
| 5   | 15                 | 91                   |

No ano 0 ela está 100% contratada. Mas os contratos vencem enquanto a demanda
**cresce** cerca de 2,8% ao ano:

{{grafico_demanda_vs_remanescentes}}

A distância entre as barras é o **buraco** que precisa ser tapado com compras
novas: começa em zero e chega a quase **100 MWm no ano 5**. As 3 estratégias
do professor são três formas diferentes de tapar esse buraco.

O preço médio da tabela é a média ponderada dos contratos antigos ainda ativos
naquele ano, e entra direto no cálculo do **preço mix**.