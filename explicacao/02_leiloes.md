# Os leilões (Tabelas 2 e 3)

## O que significa "A-X"

**A** = ano em que a energia começa a ser entregue.
**X** = quantos anos antes disso acontece o leilão.

| Leilão | Começa a entregar | Dura    | Na vida real                                   |
|--------|-------------------|---------|------------------------------------------------|
| A-5    | 5 anos depois     | 30 anos | Usinas novas e grandes (hidrelétricas)         |
| A-3    | 3 anos depois     | 15 anos | Usinas novas de construção rápida (térmicas, eólicas) |
| A-1    | 1 ano depois      | 4 anos  | Energia de usinas que já existem               |
| A-0    | No mesmo ano      | 2 anos  | Ajuste fino de última hora                     |

## Linha do tempo (compras feitas no ano 0)

| Compra no ano 0 | Ano 0 | Ano 1 | Ano 2 | Ano 3 | Ano 4 | Ano 5 |
|-----------------|-------|-------|-------|-------|-------|-------|
| A-0             | ✅    | ✅    |       |       |       |       |
| A-1             |       | ✅    | ✅    | ✅    | ✅    |       |
| A-3             |       |       |       | ✅    | ✅    | ✅    |
| A-5             |       |       |       |       |       | ✅    |

No código: `inicio = ano_leilao + atraso` e `fim = inicio + duracao - 1`.

## Preços (Tabela 3, em R$/MWh)

| Leilão | Ano 0  | Ano 1  | Ano 2     | Ano 3  | Ano 4  | Ano 5  |
|--------|--------|--------|-----------|--------|--------|--------|
| A-0    | 113,00 | 98,00  | 103,00    | 89,00  | 104,00 | 104,00 |
| A-1    | 107,00 | 99,00  | 103,00    | 105,00 | 54,00  | —      |
| A-3    | 98,00  | 103,00 | **55,00** | —      | —      | —      |
| A-5    | **74,00** | —   | —         | —      | —      | —      |

"—" = o leilão entregaria só depois do ano 5 (fora do estudo).

**O dilema:**
- Comprar **cedo** (A-5, A-3) pode ser barato, mas arrisca errar a previsão
  de demanda e ficar preso por 15–30 anos.
- Comprar **perto** (A-1, A-0) é mais seguro, mas costuma ser mais caro.

## Limites de repasse

A distribuidora repassa o custo da energia ao consumidor pela tarifa, mas a
ANEEL limita esse repasse para ela não comprar caro sem se preocupar.
O que passa do limite é **custo de não repasse contratual** (sai do bolso dela).

**VR (Valor de Referência) = R$ 100/MWh**, constante no trabalho.

| Leilão | Repasse permitido                                                    |
|--------|----------------------------------------------------------------------|
| A-5    | Total                                                                |
| A-1    | Total                                                                |
| A-0    | Só até o VR                                                          |
| A-3    | Total até 2% da demanda de 2 anos antes do leilão; acima disso, até o VR |

### A-0: perda sempre que o preço passa de R$ 100

| A-0 no ano | Preço | Absorve por MWh | Por MWm no ano (× 8.760 h) |
|------------|-------|-----------------|----------------------------|
| 0          | 113   | R$ 13           | R$ 113.880                 |
| 1          | 98    | —               | —                          |
| 2          | 103   | R$ 3            | R$ 26.280                  |
| 3          | 89    | —               | —                          |
| 4          | 104   | R$ 4            | R$ 35.040                  |
| 5          | 104   | R$ 4            | R$ 35.040                  |

A perda acontece em **cada ano de entrega** (o A-0 entrega por 2 anos).

### A-3: só gera perda se o preço passar do VR

| A-3 no ano | Demanda 2 anos antes | Limite 2% | Preço | Passa do VR? |
|------------|----------------------|-----------|-------|--------------|
| 0          | 99 (ano −2)          | 1,98 MWm  | 98    | Não          |
| 1          | 97 (ano −1)          | 1,94 MWm  | 103   | **Sim**      |
| 2          | 100 (ano 0)          | 2,00 MWm  | 55    | Não          |

Só o A-3 do ano 1 gera perda: (volume − 1,94) × R$ 3 × 8.760 h por ano,
nos anos de entrega dentro do estudo (anos 4 e 5).

**Exemplo (Estratégia 1):** 5 MWm de A-3 no ano 1
→ (5 − 1,94) × 3 × 8.760 = **R$ 80.416 por ano** (anos 4 e 5).