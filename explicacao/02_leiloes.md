# Os leilões de energia

## Tipos de leilão

A nomenclatura **A-X** indica a antecedência do leilão: **A** é o ano de
início da entrega da energia e **X** é o número de anos entre o leilão e
esse início.

| Leilão | Início da entrega   | Duração | Aplicação típica                                   |
|--------|---------------------|---------|----------------------------------------------------|
| A-5    | 5 anos após o leilão | 30 anos | Novos empreendimentos de grande porte (hidrelétricas) |
| A-3    | 3 anos após o leilão | 15 anos | Novos empreendimentos de construção mais rápida (térmicas, eólicas) |
| A-1    | 1 ano após o leilão  | 4 anos  | Energia de empreendimentos já existentes           |
| A-0    | No ano do leilão     | 2 anos  | Ajuste de curto prazo                              |

## Período de entrega

O quadro abaixo ilustra os anos de entrega de contratos adquiridos no ano 0:

| Compra no ano 0 | Ano 0 | Ano 1 | Ano 2 | Ano 3 | Ano 4 | Ano 5 |
|-----------------|-------|-------|-------|-------|-------|-------|
| A-0             | ✅    | ✅    |       |       |       |       |
| A-1             |       | ✅    | ✅    | ✅    | ✅    |       |
| A-3             |       |       |       | ✅    | ✅    | ✅    |
| A-5             |       |       |       |       |       | ✅    |

De forma geral, um contrato adquirido no ano *t* entrega energia do ano
*t + atraso* até o ano *t + atraso + duração − 1*.

## Preços dos leilões (R$/MWh)

| Leilão | Ano 0     | Ano 1  | Ano 2     | Ano 3  | Ano 4     | Ano 5  |
|--------|-----------|--------|-----------|--------|-----------|--------|
| A-0    | 113,00    | 98,00  | 103,00    | 89,00  | 104,00    | 104,00 |
| A-1    | 107,00    | 99,00  | 103,00    | 105,00 | **54,00** | —      |
| A-3    | 98,00     | 103,00 | **55,00** | —      | —         | —      |
| A-5    | **74,00** | —      | —         | —      | —         | —      |

"—" indica leilões cuja entrega começaria após o ano 5, fora do horizonte
de estudo. Conforme o enunciado, os preços são tratados como estimativas
precisas, embora na prática não sejam conhecidos antes da realização dos leilões.

Os preços evidenciam um **compromisso entre antecedência e risco**:

- **Contratar com antecedência** (A-5, A-3) permite acessar preços mais
  baixos, mas exige prever a demanda com anos de antecedência e compromete a
  distribuidora com contratos de 15 a 30 anos.
- **Contratar próximo à entrega** (A-1, A-0) reduz o erro de previsão, mas
  tende a apresentar preços mais altos, como o A-0 de R$ 113,00 no ano 0.

## Limites de repasse

O custo da energia contratada é repassado aos consumidores pela tarifa, mas
a regulação impõe **limites a esse repasse**, para incentivar a contratação
eficiente. O montante que excede o limite constitui o **custo de não repasse
contratual**, absorvido pela distribuidora.

O limite é definido pelo **Valor de Referência (VR)**, considerado constante
e igual a **R$ 100/MWh** em todo o período.

| Leilão | Repasse permitido                                                         |
|--------|---------------------------------------------------------------------------|
| A-5    | Integral                                                                  |
| A-1    | Integral                                                                  |
| A-0    | Até o VR                                                                  |
| A-3    | Integral até 2% da demanda de dois anos antes do leilão; acima disso, até o VR |

### Leilões A-0

Sempre que o preço do A-0 supera o VR, a diferença é absorvida pela
distribuidora em **cada ano de entrega**:

| A-0 no ano | Preço (R$/MWh) | Parcela não repassada (R$/MWh) | Por MWm por ano (× 8.760 h) |
|------------|----------------|--------------------------------|-----------------------------|
| 0          | 113,00         | 13,00                          | R$ 113.880                  |
| 1          | 98,00          | —                              | —                           |
| 2          | 103,00         | 3,00                           | R$ 26.280                   |
| 3          | 89,00          | —                              | —                           |
| 4          | 104,00         | 4,00                           | R$ 35.040                   |
| 5          | 104,00         | 4,00                           | R$ 35.040                   |

### Leilões A-3

O limite de repasse integral corresponde a 2% da demanda verificada dois anos
antes do leilão:

| A-3 no ano | Demanda de referência | Limite de 2% | Preço (R$/MWh) | Supera o VR? |
|------------|-----------------------|--------------|----------------|--------------|
| 0          | 99 MWm (ano −2)       | 1,98 MWm     | 98,00          | Não          |
| 1          | 97 MWm (ano −1)       | 1,94 MWm     | 103,00         | **Sim**      |
| 2          | 100 MWm (ano 0)       | 2,00 MWm     | 55,00          | Não          |

Quando o preço é inferior ao VR, o repasse é integral independentemente do
volume. Assim, **apenas o A-3 do ano 1 pode gerar custo de não repasse**:
(volume − 1,94 MWm) × R$ 3,00/MWh × 8.760 h por ano, nos anos 4 e 5.

**Exemplo (Estratégia 1):** a aquisição de 5 MWm no A-3 do ano 1 resulta em
(5 − 1,94) × 3 × 8.760 = **R$ 80.416 por ano** não repassados.