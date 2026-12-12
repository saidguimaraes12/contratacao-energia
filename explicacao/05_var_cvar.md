# Medidas de risco: média, variância, VaR e CVaR

## O problema da média

Com 100 cenários, cada estratégia tem **100 valores de custo absorvido**.
A média é o jeito óbvio de comparar, mas **esconde os desastres**: uma
estratégia pode ter média boa e, de vez em quando, um prejuízo enorme.

## Analogia: trânsito para o trabalho

Anotamos o tempo de ida ao trabalho em 100 dias e ordenamos do mais rápido
para o mais lento:

| Medida      | Pergunta que responde                                  | Exemplo  |
|-------------|--------------------------------------------------------|----------|
| **Média**   | Quanto eu levo normalmente?                            | 30 min   |
| **VaR 5%**  | Em 95 de 100 dias, chego em até quanto tempo?          | 45 min (95º dia) |
| **CVaR 5%** | Nos 5 piores dias, quanto levei em média?              | 70 min (média dos dias 96–100) |

- **VaR** diz **onde começa** a zona ruim.
- **CVaR** diz **o quão ruim** ela é.

Dois motoristas com o mesmo VaR (45 min) podem ter piores dias de 50 min ou
de 2 horas (ponte alagada). Só o CVaR enxerga essa diferença.

## No trabalho

1. Calcular o custo absorvido (total dos 5 anos) em cada um dos 100 cenários
2. Ordenar do **menor para o maior**
3. **VaR 5%** = valor na **posição 95**
4. **CVaR 5%** = **média das posições 96 a 100** (os 5 piores)

Mesma convenção do exemplo resolvido do professor (40 realizações:
VaR na posição 38, CVaR = média das posições 39 e 40).

## Lição do exemplo resolvido

| Critério               | Carteira A | Carteira B | Melhor |
|------------------------|------------|------------|--------|
| Perda esperada (média) | R$ 22.050  | R$ 24.418  | A      |
| VaR 95%                | R$ 22.000  | R$ 60.450  | A      |
| CVaR 95%               | R$ 375.000 | R$ 105.225 | **B**  |

A ganha na média e no VaR, mas **nos piores casos** perde muito mais.
**A escolha depende do critério**: um gestor avesso a risco prefere B.

## E a variância?

Mede o quanto os resultados se **espalham** em torno da média. Porém pune
igualmente desvios para cima (bons) e para baixo (ruins). Por isso o CVaR
é mais útil para falar de **risco**.