# Medidas de risco

Na Parte 3, cada estratégia é avaliada em 100 cenários, o que gera **100
valores de prejuízo** para cada uma. Para compará-las, são utilizadas as
medidas descritas a seguir.

## Valor esperado e variância

- **Valor esperado:** média dos prejuízos nos 100 cenários. Como os cenários
  são equiprováveis, cada um tem peso 1/100.
- **Variância e desvio padrão:** medem a dispersão dos resultados em torno da
  média. Têm a limitação de penalizar igualmente os desvios favoráveis
  (prejuízos menores que a média) e os desfavoráveis (prejuízos maiores).

O valor esperado, isoladamente, não revela a ocorrência de resultados
extremos: duas estratégias com médias semelhantes podem ter perdas muito
diferentes nos cenários mais adversos.

## VaR e CVaR

As medidas de cauda concentram-se justamente nos cenários adversos:

| Medida      | Definição                                                         |
|-------------|-------------------------------------------------------------------|
| **VaR 5%**  | Prejuízo que só é superado em 5% dos cenários                     |
| **CVaR 5%** | Prejuízo médio nos 5% piores cenários                             |

- O **VaR** indica **onde começa** a região de resultados adversos.
- O **CVaR** indica **a severidade** desses resultados.

Duas estratégias podem ter o mesmo VaR e, ainda assim, CVaR muito diferentes,
caso uma delas apresente perdas extremas nos piores cenários. Por isso o CVaR
é considerado uma medida de risco mais completa.

## Cálculo empírico

Com 100 cenários equiprováveis:

1. Os prejuízos de cada estratégia (total dos anos 0 a 5) são ordenados do
   menor para o maior.
2. **VaR 5%** = valor na **posição 95**.
3. **CVaR 5%** = **média das posições 96 a 100**.

Essa convenção é a mesma adotada no exemplo resolvido da disciplina (40
realizações: VaR na posição 38 e CVaR igual à média das posições 39 e 40).

## Relevância para a decisão

O exemplo resolvido da disciplina ilustra como o critério adotado altera a
decisão:

| Critério                 | Carteira A | Carteira B | Melhor |
|--------------------------|------------|------------|--------|
| Perda esperada           | R$ 22.050  | R$ 24.418  | A      |
| VaR 95%                  | R$ 22.000  | R$ 60.450  | A      |
| CVaR 95%                 | R$ 375.000 | R$ 105.225 | **B**  |

A carteira A é preferível pelo valor esperado e pelo VaR, mas apresenta
perdas muito maiores nos piores cenários. Um decisor **neutro ao risco**
escolheria A; um decisor **avesso ao risco** escolheria B. A mesma lógica é
aplicada na análise da Parte 3.