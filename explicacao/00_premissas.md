# Premissas e convenções adotadas

Além dos dados do enunciado, as seguintes premissas foram adotadas na
modelagem. Elas são explicitadas para permitir a reprodução e a conferência dos resultados.

## Conversão de unidades

- Cada ano tem **8.760 horas**. Volumes em MWm são convertidos em MWh
  multiplicando-se por 8.760.
- O **VR** é constante e igual a **R$ 100/MWh** em todo o período, conforme
  o enunciado.

## Regras de contabilização

- A distribuidora é avaliada nos **anos 0 a 5**. Os totais apresentados
  somam todos esses anos.
- Um contrato adquirido no ano *t* entrega energia do ano *t + atraso* até o
  ano *t + atraso + duração − 1*. Contratos cuja entrega começaria após o
  ano 5 não foram considerados.
- O **custo de não repasse contratual** é aplicado em **cada ano de entrega**
  do contrato: no A-0, sobre todo o volume, quando o preço supera o VR; no
  A-3, sobre o volume acima de 2% da demanda de dois anos antes do leilão,
  quando o preço supera o VR. Esse custo é calculado sobre o volume contratual,
  independentemente de parte dele ser liquidada como sobra.
- O **pagamento dos consumidores** é calculado como: custo dos contratos +
  compra (ou − venda) no mercado de curto prazo + penalidade − prejuízo
  absorvido pela distribuidora. É a mesma lógica do exemplo resolvido da
  disciplina.
- Quando o volume contratado supera a demanda, **toda a sobra** é liquidada
  ao PLD. O resultado da parcela até 105% é repassado aos consumidores; o da
  parcela acima de 105%, absorvido pela distribuidora.

## Simulação de Monte Carlo

- Foram gerados **100 cenários equiprováveis**, os mesmos para as três
  estratégias.
- O **ano 0 é determinístico** (demanda de 100 MWm e PLD de R$ 135/MWh,
  iguais aos cenários do enunciado), pois o sorteio é definido apenas para
  t > 0.
- **PLD:** distribuição normal com média de R$ 100/MWh e desvio padrão de
  R$ 33/MWh, sorteada de forma independente em cada ano e arredondada com
  duas casas decimais. Nenhum valor negativo foi sorteado.
- **Demanda:** Dₜ = 1,028 · Dₜ₋₁ + ξₜ, com ξₜ uniforme entre −1,5 e 1,5,
  arredondada com uma casa decimal. O valor arredondado é usado como base
  para o ano seguinte.
- Foi utilizada uma **semente fixa (42)** no gerador de números aleatórios,
  o que torna os resultados reproduzíveis.
- **VaR 5%:** valor na posição 95 dos prejuízos ordenados de forma
  crescente. **CVaR 5%:** média das posições 96 a 100. Mesma convenção do
  exemplo resolvido da disciplina.
- A **variância** foi calculada com peso 1/N para cada cenário, por serem
  equiprováveis.