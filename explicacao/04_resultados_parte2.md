# Resultados da Parte 2 (cenários determinísticos)

## Totais dos 5 anos

| Cenário   | Estratégia   | Absorvido pela distribuidora | Pago pelo consumidor |
|-----------|--------------|------------------------------|----------------------|
| Cenário 1 | Estratégia 1 | R$ 1.402.557,86              | R$ 564.875.729,41    |
| Cenário 1 | Estratégia 2 | R$ 2.248.766,11              | R$ 566.550.932,99    |
| Cenário 1 | Estratégia 3 | R$ 1.271.310,07              | R$ 565.964.094,81    |
| Cenário 2 | Estratégia 1 | R$ 1.749.687,97              | R$ 551.708.934,98    |
| Cenário 2 | Estratégia 2 | R$ 2.656.363,00              | R$ 553.290.142,01    |
| Cenário 2 | Estratégia 3 | **R$ −1.184.531,45** (lucro) | R$ 553.916.817,25    |

Absorvido **negativo** = a distribuidora **ganhou** dinheiro.

## Como ler a saída do `parte2.py`

| Coluna             | Significado                                                        |
|--------------------|--------------------------------------------------------------------|
| `nivel_%`          | Contratado ÷ demanda. Abaixo de 100 = falta; acima de 105 = sobra demais |
| `nao_repasse`      | Perda por A-0 e A-3 acima dos limites de repasse                   |
| `sobrecontratacao` | Resultado da sobra acima de 105% (positivo = perda, negativo = ganho) |
| `subcontratacao`   | Perda por falta: diferença não repassada + multa                   |
| `absorvido`        | Soma das três colunas anteriores (sai do bolso da distribuidora)   |
| `consumidor`       | Contratos + compra/venda no PLD + multa − absorvido                |

## O que os números contam

### 1. O consumidor quase não muda entre as estratégias

No Cenário 1, a diferença entre a mais barata e a mais cara é de cerca de
**R$ 1,7 milhão em R$ 565 milhões (0,3%)**. O que pesa para o consumidor é o
**cenário**: no Cenário 2 ele paga uns **R$ 13 milhões a menos**.
O consumidor é mais afetado pelo **mundo** do que pela **estratégia**.

### 2. A Estratégia 2 perde para si mesma

A coluna `nao_repasse` dela chega a **R$ 754 mil no ano 5**: compra muito A-0
em anos caros (15 MWm a R$ 104 no ano 4) e A-3 do ano 1 acima do limite de 2%.
Essa perda acontece **em qualquer cenário**, porque não depende de PLD nem de demanda.

### 3. A Estratégia 3 é uma aposta

É a mais sobrecontratada (chega a **120%** no ano 3):

- **Cenário 1:** toma a multa de falta no ano 1 (R$ 723 mil), mas ainda termina
  com o menor custo absorvido.
- **Cenário 2:** vende a sobra com PLD alto e **lucra R$ 1,18 milhão**.

Mas ela ganhou **porque o PLD ajudou**. Se o PLD tivesse vindo baixo nos anos
de muita sobra, teria perdido muito. Com só 2 cenários não dá para saber se
foi sorte ou estratégia boa.

**→ Por isso existe a Parte 3 (Monte Carlo):** testar 100 cenários e olhar
o **risco** (VaR e CVaR), não só um resultado.