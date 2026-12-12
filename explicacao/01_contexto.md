# Contexto do trabalho

## O problema

O trabalho analisa uma **distribuidora de energia elétrica** hipotética.
Uma distribuidora não produz energia: ela entrega energia aos consumidores
cativos (residências, comércio, pequenas indústrias). Pela regulação, ela
deve **comprar 100% da energia consumida pelo seu mercado**, por meio de
**leilões no Ambiente de Contratação Regulada (ACR)**, normalmente com anos
de antecedência.

A dificuldade está no fato de que essas compras são feitas **antes** de se
conhecer a demanda futura e o preço da energia no mercado de curto prazo
(PLD). O trabalho avalia como diferentes estratégias de compra lidam com
essa incerteza.

## Unidades utilizadas

- **MWm (megawatt médio):** energia equivalente a uma potência de 1 MW
  mantida durante todo o período. Em um ano, 1 MWm = 1 MW × 8.760 h =
  **8.760 MWh**.
- **R$/MWh:** preço por unidade de energia. Como 1 MWh = 1.000 kWh,
  R$ 102/MWh equivale a **R$ 0,102/kWh**. A tarifa paga pelo consumidor final
  é maior, pois inclui também o uso da rede, encargos e tributos.

**Exemplo (ano 0):** 100 MWm contratados a R$ 102/MWh correspondem a
100 × 8.760 = 876.000 MWh, com custo anual de 876.000 × 102 =
**R$ 89.352.000**.

## Contratos remanescentes

A distribuidora já possui contratos firmados em leilões anteriores, que
continuam entregando energia mas vencem ao longo do horizonte de estudo:

| Ano | Volume ativo (MWm) | Preço médio (R$/MWh) |
|-----|--------------------|----------------------|
| 0   | 100                | 102                  |
| 1   | 80                 | 112                  |
| 2   | 75                 | 98                   |
| 3   | 45                 | 107                  |
| 4   | 30                 | 89                   |
| 5   | 15                 | 91                   |

No ano 0, a distribuidora está 100% contratada. Ao longo dos anos, porém, os
contratos vencem enquanto a demanda cresce cerca de 2,8% ao ano:

{{grafico_demanda_vs_remanescentes}}

A diferença entre as barras representa a **necessidade de nova contratação**,
que parte de zero no ano 0 e chega a quase **100 MWm no ano 5**. As três
estratégias analisadas são formas diferentes de cobrir essa necessidade.

O preço médio dos remanescentes entra diretamente no cálculo do **preço mix**
de cada ano (Parte 1).