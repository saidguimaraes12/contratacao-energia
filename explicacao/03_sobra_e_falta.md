# Sobrecontratação e subcontratação

Na contabilização anual, o volume contratado pela distribuidora é comparado
com a demanda verificada. O enunciado define três situações:

| Nível de contratação | Situação                        | Tratamento                                          |
|----------------------|---------------------------------|-----------------------------------------------------|
| Abaixo de 100%       | Subcontratação                  | Perda para a distribuidora, acrescida de penalidade |
| Entre 100% e 105%    | Faixa de tolerância             | Custos integralmente repassados aos consumidores    |
| Acima de 105%        | Sobrecontratação além do limite | Resultado do excedente absorvido pela distribuidora |

A faixa de 5% reconhece que a demanda não pode ser prevista com exatidão:
admite-se uma margem de segurança, mas não uma contratação excessiva.

## Sobrecontratação acima de 105%

O volume que excede 105% da demanda é adquirido ao **preço mix** e liquidado
ao **PLD** do ano. O resultado pode ser **perda ou ganho** para a distribuidora:

- PLD **inferior** ao mix: perda (a energia é vendida abaixo do custo).
- PLD **superior** ao mix: ganho.

**Exemplo (Estratégia 1, Cenário 1, ano 2):**

- Volume contratado: 116 MWm. Demanda: 105,64 MWm.
- Limite de 105%: 1,05 × 105,64 = 110,92 MWm.
- Excedente acima do limite: 116 − 110,92 = **5,08 MWm**, ou 44.483 MWh.
- Mix de R$ 100,03/MWh e PLD de R$ 97,70/MWh: perda de R$ 2,33/MWh.
- **Perda absorvida: aproximadamente R$ 103.646.**

A sobra dentro da faixa de tolerância (de 105,64 a 110,92 MWm) também é
liquidada ao PLD, mas seu resultado é repassado aos consumidores.

## Subcontratação abaixo de 100%

A distribuidora sofre duas perdas:

1. Adquire o déficit ao **PLD**, mas só pode repassar aos consumidores
   **min(PLD, VR)** por MWh.
2. Paga uma **penalidade** equivalente ao déficit multiplicado por
   **max(PLD, VR)**.

**Exemplo (Estratégia 3, Cenário 1, ano 1):**

- Volume contratado: 102 MWm. Demanda: 102,78 MWm.
- Déficit: **0,78 MWm**, ou 6.833 MWh.
- PLD de R$ 102,92/MWh e VR de R$ 100/MWh.

| Parcela                      | Cálculo                  | Valor          |
|------------------------------|--------------------------|----------------|
| Compra no curto prazo        | 6.833 × 102,92           | R$ 703.232     |
| Repasse permitido            | 6.833 × 100 (menor valor) | R$ 683.280     |
| Diferença não repassada      |                          | R$ 19.952      |
| Penalidade                   | 6.833 × 102,92 (maior valor) | R$ 703.232 |
| **Perda total**              |                          | **R$ 723.184** |

## Assimetria entre sobra e falta

Um déficit de apenas 0,78 MWm gerou perda superior a R$ 700 mil, enquanto um
excedente de 5 MWm acima do limite gerou perda de cerca de R$ 100 mil. Essa
assimetria, causada principalmente pela penalidade, faz com que a
subcontratação seja muito mais onerosa. Isso incentiva as distribuidoras a
contratar com uma **margem acima da demanda esperada**.