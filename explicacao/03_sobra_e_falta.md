# Sobra e falta de energia

No fim do ano, a CCEE compara o que a distribuidora **contratou** com o que
os clientes **consumiram**.

| Contratado vs. demanda | Situação                         | Quem paga                         |
|------------------------|----------------------------------|-----------------------------------|
| Abaixo de 100%         | Falta (subcontratação)           | Distribuidora perde + multa       |
| Entre 100% e 105%      | Faixa de tolerância              | Tudo repassado ao consumidor      |
| Acima de 105%          | Sobra demais (sobrecontratação)  | Distribuidora assume o excesso    |

Os 5% de folga existem porque ninguém acerta a demanda exatamente: a ANEEL
aceita comprar **um pouco a mais** por segurança, mas não **muito a mais**.

## Sobra acima de 105%

O que passa de 105% foi comprado ao **preço mix** e é vendido ao **PLD**.
A diferença fica com a distribuidora e **pode ser ganho ou perda**:

- PLD **menor** que o mix → perde
- PLD **maior** que o mix → ganha

**Exemplo (Estratégia 1, Cenário 1, ano 2):**

- Contratado: 116 MWm | Demanda: 105,64 MWm
- Limite 105%: 1,05 × 105,64 = 110,92 MWm
- Sobra acima do limite: 116 − 110,92 = **5,08 MWm** → × 8.760 h = 44.483 MWh
- Mix R$ 100,03 − PLD R$ 97,70 = R$ 2,33/MWh de perda
- **Perda ≈ R$ 103.646**

A sobra **dentro** da faixa (de 105,64 a 110,92) também é vendida ao PLD,
mas o resultado vai para o consumidor.

## Falta abaixo de 100%

Duas perdas:

1. Compra a falta ao **PLD**, mas só repassa **min(PLD, VR)**
2. Paga multa de falta × **max(PLD, VR)**

**Exemplo (Estratégia 3, Cenário 1, ano 1):**

- Contratado: 102 MWm | Demanda: 102,78 MWm → falta **0,78 MWm** = 6.833 MWh
- PLD R$ 102,92 | VR R$ 100

| Parcela                 | Conta                 | Valor          |
|-------------------------|-----------------------|----------------|
| Compra no curto prazo   | 6.833 × 102,92        | R$ 703.232     |
| Repasse permitido       | 6.833 × 100 (menor)   | R$ 683.280     |
| Diferença absorvida     |                       | R$ 19.952      |
| Multa                   | 6.833 × 102,92 (maior)| R$ 703.232     |
| **Perda total**         |                       | **R$ 723.184** |

**Conclusão:** faltar 0,78 MWm custou mais de R$ 700 mil, enquanto sobrar
5 MWm custou cerca de R$ 100 mil. Por isso as distribuidoras preferem
errar **para mais**: a multa de falta pesa muito mais.