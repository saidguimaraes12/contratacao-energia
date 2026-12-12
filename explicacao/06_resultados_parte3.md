# Resultados da Parte 3 (100 cenários de Monte Carlo)

## Custo não repassado (distribuidora), total dos 5 anos

| Medida (R$ milhões) | Estratégia 1 | Estratégia 2 | Estratégia 3 |
|---------------------|--------------|--------------|--------------|
| Média               | 2,84         | 2,83         | **2,19** ✅  |
| Desvio padrão       | 3,09         | **2,68** ✅  | 4,72         |
| VaR 5%              | 7,94         | **6,96** ✅  | 10,10        |
| CVaR 5%             | 10,48        | **7,78** ✅  | 12,45        |
| Melhor caso         | −3,04        | −5,84        | **−11,27**   |
| Pior caso           | 11,87        | **8,52** ✅  | 13,47        |

Valores negativos = a distribuidora **ganhou** dinheiro naquele cenário.

{{grafico_custos_ordenados}}

## Como ler o gráfico

- Cada linha = os 100 custos de uma estratégia, do menor para o maior.
- **Esquerda:** cenários bons (abaixo de zero = ganho).
- **Direita (faixa cinza):** os 5% piores.
- **Losango** = VaR | **Tracejado** = CVaR.
- A **inclinação** mostra o risco: linha "torta" = resultado imprevisível;
  linha plana = resultado previsível.

## O que os números contam

### Estratégia 3: a aposta
- **Menor média** (R$ 2,19 mi), mas **pior risco** em todos os critérios.
- É a mais sobrecontratada: quando o PLD vem alto, vende a sobra caro e lucra
  até R$ 11 mi; quando vem baixo, perde até R$ 13 mi.
- Só vale para um gestor **neutro ao risco**, que olha só a média.

### Estratégia 2: a mais segura
- Média praticamente igual à da Estratégia 1, mas **menor VaR, CVaR e pior caso**.
- Mesmo carregando o custo fixo de não repasse (A-0 caros e A-3 acima de 2%),
  é a mais **previsível**.
- Melhor escolha para um gestor **avesso ao risco**.

### Estratégia 1: dominada
- Para a distribuidora, perde para a Estratégia 2 em **todos** os critérios
  (média um pouco maior e risco maior). Não há motivo para escolhê-la
  olhando só o lado da distribuidora.

## E o consumidor?

| Pagamento médio (5 anos) | Estratégia 1 | Estratégia 2 | Estratégia 3 |
|--------------------------|--------------|--------------|--------------|
| R$ milhões               | **565,37** ✅ | 567,26      | 565,89       |

- A diferença entre as estratégias é de **~R$ 1,9 mi em ~R$ 566 mi (~0,3%)**.
- Curiosamente, a Estratégia 1, pior para a distribuidora, é a **mais barata
  para o consumidor** em média, e a Estratégia 2, a mais segura para a
  distribuidora, é a **mais cara** para o consumidor.
- **Conflito de interesses:** o que protege a distribuidora não é
  necessariamente o que barateia a tarifa.

## Conclusão

Assim como no exemplo resolvido do professor, **a escolha depende do critério**:

| Critério                         | Melhor        |
|----------------------------------|---------------|
| Menor custo esperado (média)     | Estratégia 3  |
| Menor risco (VaR, CVaR, pior caso) | Estratégia 2 |
| Menor pagamento médio do consumidor | Estratégia 1 |