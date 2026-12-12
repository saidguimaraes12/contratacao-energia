# Análise dos resultados – Parte 3

## Leitura do gráfico

Cada curva apresenta os 100 prejuízos de uma estratégia, ordenados do menor
para o maior. A região à esquerda corresponde aos cenários favoráveis
(valores negativos indicam ganho da distribuidora) e a faixa cinza à direita,
aos 5% piores cenários. A **inclinação** da curva reflete a dispersão dos
resultados: quanto mais inclinada, menos previsível é a estratégia.

## Perspectiva da distribuidora

**Estratégia 3** apresenta o **menor prejuízo esperado** (R$ 2,19 milhões),
mas também o **maior risco** em todas as medidas: desvio padrão de
R$ 4,72 milhões, VaR de R$ 10,10 milhões e CVaR de R$ 12,45 milhões. Por ser a
mais sobrecontratada, seu resultado depende fortemente do PLD: varia de um
ganho de R$ 11,27 milhões a um prejuízo de R$ 13,47 milhões.

**Estratégia 2** tem valor esperado praticamente igual ao da Estratégia 1
(R$ 2,83 milhões), mas o **menor risco** em todas as medidas: VaR de
R$ 6,96 milhões, CVaR de R$ 7,78 milhões e pior caso de R$ 8,52 milhões.
Embora carregue um custo fixo de não repasse contratual, sua carteira é a
menos exposta às variações de PLD e demanda.

**Estratégia 1** é **dominada** pela Estratégia 2 do ponto de vista da
distribuidora: apresenta valor esperado ligeiramente maior e risco maior em
todas as medidas.

Os resultados confirmam a ressalva da Parte 2: o bom desempenho da
Estratégia 3 nos dois cenários determinísticos não refletia um baixo risco.

## Perspectiva dos consumidores

| Pagamento médio (anos 0 a 5) | Estratégia 1 | Estratégia 2 | Estratégia 3 |
|------------------------------|--------------|--------------|--------------|
| R$ milhões                   | **565,37**   | 567,26       | 565,89       |

A **Estratégia 1** resulta no menor pagamento médio, em linha com seu menor
preço mix (Parte 1). A diferença entre as estratégias é de cerca de
R$ 1,9 milhão (0,3%). Nota-se um **conflito de interesses**: a estratégia de
menor risco para a distribuidora (Estratégia 2) é a de maior custo médio para
os consumidores.

## Conclusão

| Critério                                | Melhor estratégia |
|-----------------------------------------|-------------------|
| Menor prejuízo esperado da distribuidora | Estratégia 3      |
| Menor risco da distribuidora (VaR, CVaR, pior caso) | Estratégia 2 |
| Menor pagamento médio dos consumidores   | Estratégia 1      |

A escolha da distribuidora depende da sua atitude diante do risco. Trocar a
Estratégia 3 pela Estratégia 2 aumenta o prejuízo esperado em cerca de
**R$ 0,64 milhão**, mas reduz o CVaR em cerca de **R$ 4,67 milhões**.
Considerando que perdas extremas afetam diretamente o resultado da empresa,
que não pode repassá-las, a **Estratégia 2** é a recomendada para uma
distribuidora avessa ao risco. A Estratégia 3 só se justificaria para um
decisor neutro ao risco.

Para os consumidores, a **Estratégia 1** é a mais vantajosa, embora a
diferença entre as estratégias seja pequena diante do valor total pago.