# Modelos de cálculo do diagnóstico

Fórmulas usadas no diagnóstico, reconstruídas das aulas e sínteses: entradas, fórmula em
palavras, saída e exemplo. Os exemplos do curso são nominais de 2017-2019. Modelos de outros
escopos (backtest, rebalanceamento, amortização SAC/Price, ponto de equilíbrio da empresa,
divisão de tempo pela Done List) ficam nas skills donas, esta última em `aumento-de-renda`.

## Conteúdo

- [1. Fôlego e reserva-alvo](#1-fôlego-e-reserva-alvo)
- [2. Comprometimento e CET ponderado](#2-comprometimento-e-cet-ponderado)
- [3. Patrimônio líquido](#3-patrimônio-líquido)
- [4. Metas de receita e de patrimônio](#4-metas-de-receita-e-de-patrimônio)
- [5. Coerência do aporte](#5-coerência-do-aporte)
- [6. Taxa de aporte e anos de sobrevivência](#6-taxa-de-aporte-e-anos-de-sobrevivência)
- [7. Valor da hora e preço em tempo](#7-valor-da-hora-e-preço-em-tempo)
- [8. Retorno real](#8-retorno-real)
- [9. Assimetria de perda e recuperação](#9-assimetria-de-perda-e-recuperação)
- [10. Teste da promessa composta](#10-teste-da-promessa-composta)
- [11. Custo de oportunidade de um gasto](#11-custo-de-oportunidade-de-um-gasto)

## 1. Fôlego e reserva-alvo

[C:9.1][C:Hangout 01][C:Hangout 07]

- **Entradas:** custo essencial (ou despesa média) mensal, multiplicador pela estabilidade
  da renda, valor já guardado, aporte mensal destinado à reserva.
- **Fórmulas:**
  - reserva-alvo = custo essencial × multiplicador (6 estável, 12 variável; escala de 3 a 12
    no curso);
  - fôlego em meses = reserva atual ÷ custo essencial mensal;
  - prazo para formar = (alvo − atual) ÷ aporte mensal à reserva.
- **Exemplo:** R$ 30 mil ÷ custo essencial de R$ 4 mil = 7,5 meses de fôlego.
- **Cuidado:** no caso do aluno com renda de R$ 1.200, a aula diz que 30% da renda montam 6
  meses de reserva em 7-8 meses [C:Hangout 12]. Com R$ 360 por mês, seis meses de gastos de
  cerca de R$ 840 levam cerca de 14 meses; só dos essenciais (R$ 660), cerca de 11. Refaça
  sempre com os números da família. Dimensionamento completo: `reserva-emergencia`.

## 2. Comprometimento e CET ponderado

[C:2.1][C:2.6]

- **Entradas, por dívida:** valor atualizado, CET anual, prestação, prestações restantes;
  receita média mensal.
- **Fórmulas:**
  - endividamento total = soma dos valores atualizados;
  - CET ponderado = soma de (CET × valor atualizado) ÷ endividamento total;
  - comprometimento = soma das prestações ÷ receita média;
  - diagnóstico: comprometimento acima de 30% = alerta; fora de controle quando as parcelas
    não cabem no fluxo (déficit, atraso, rolagem) ou só se paga o mínimo do cartão.
- **Ordem de ataque:** dívidas essenciais ou com consequência grave (pensão, aluguel e
  condomínio, contas de consumo, bem em garantia usado para morar ou trabalhar) ficam em dia
  antes de ordenar o resto pelo CET.
- **Critério de renegociação:** exigir queda do CET; do total atualizado também, salvo
  quando alongar o prazo evita inadimplência ou nova rolagem no rotativo.
- **Juro mensal efetivo de uma parcela** (para conferir o que o banco informa) = (parcela −
  amortização do mês) ÷ saldo devedor; a Calculadora do Cidadão do BCB também serve
  [A:x34UK8AcKD0].
- **Exemplo:** dívidas de R$ 10 mil a 120% a.a. e R$ 40 mil a 12% a.a. → CET ponderado =
  (1,2 × 10 + 0,12 × 40) ÷ 50 = 33,6% a.a. A primeira tem 20% do saldo e mais da metade do
  custo.

## 3. Patrimônio líquido

[C:2.3][C:2.6]

- **Fórmula:** patrimônio líquido = ativos a valor de mercado − passivos pelo saldo total
  (cartão pelo acumulado, financiamento pelo que falta pagar).
- **Leitura conservadora:** zerar os bens de uso que só geram despesa e olhar o patrimônio
  que trabalha.
- **Regra:** patrimônio líquido negativo → nada de renda variável antes de dívidas e
  reserva.

## 4. Metas de receita e de patrimônio

[C:2.4][C:2.6][C:Hangout 05]

- **Entradas:** custo de vida mensal atual (do registro de 3 meses) + custo mensal de
  manutenção de cada sonho; taxa real (6% base, 4% conservador).
- **Fórmulas:**
  - custo total mensal = custo de vida + soma das manutenções;
  - receita-alvo = 4 × custo total mensal;
  - patrimônio-alvo = custo total mensal × 12 ÷ taxa real;
  - variante: patrimônio-alvo = renda passiva mensal desejada ÷ 0,005.
- **Exemplo:** custo de R$ 25 mil → receita de R$ 100 mil; patrimônio de R$ 5 milhões (6%)
  ou R$ 7,5 milhões (4%).

## 5. Coerência do aporte

- **Fórmula (valor futuro de aportes constantes, em reais de hoje):** VF = A × ((1 + i)^n −
  1) ÷ i, com i = taxa real mensal = (1 + taxa anual real)^(1/12) − 1 e n = número de meses.
- **Aporte necessário** para um patrimônio P: A = P × i ÷ ((1 + i)^n − 1).
- **Atalho:** a 6% real por 20 anos, VF ≈ 450 × A.
- **Exemplo:** R$ 2 milhões em 20 anos a 6% real pedem cerca de R$ 4.400 por mês.
- **Cuidados:** use taxa real e reais de hoje; simulações com 10-12% nominais e sem inflação
  exageram o resultado [S:WaejigKLf-g][S:buQETiJthQ4]. A regra rápida do canal ("X por mês
  por cerca de 10 anos a 8% vira cerca de X por mês de renda") é aproximação que depende da
  taxa real [S:3VW3RQy0zQc].

## 6. Taxa de aporte e anos de sobrevivência

- **Taxa de aporte** = aporte mensal ÷ renda líquida mensal (piso 15%, alvo 25%).
- **Anos de sobrevivência** = patrimônio ÷ gasto anual; serve de motivação e de régua de
  riqueza, no lugar do salário [S:2z302tTrq6k][S:akBtohs1BoQ].
- **Teste de custo fixo** = custo que não pode ser desligado ÷ renda: até ~50% saudável;
  acima de ~60%, a família está a um imprevisto da dívida [S:17M_jUr4PvM].

## 7. Valor da hora e preço em tempo

[C:2.2][C:4.5]

- **Valor da hora do empregado** = renda mensal ÷ (dias úteis × horas por dia). Exemplo:
  R$ 2.000 ÷ (21 × 8) ≈ R$ 11,90.
- **Valor real da hora:** some ao tempo trabalhado o tempo ligado ao trabalho
  (deslocamento, e-mail fora de hora, recuperação); o valor real é menor.
- **Preço em tempo** = preço ÷ valor da hora. Uma compra de R$ 1.000 custa cerca de 84 horas,
  metade do mês, nesse exemplo.
- **Troca de tempo por desconto:** compare o ganho por hora implícito com o valor da sua
  hora. Meia hora de fila por um chope de R$ 10 paga seu tempo a R$ 20 por hora e ainda
  custa o lazer perdido.
- **Valor da hora do autônomo e teto de renda:** em `aumento-de-renda`.

## 8. Retorno real

[C:Hangout 07]

- **Fórmula:** real = (1 + nominal) ÷ (1 + inflação) − 1, nunca a subtração.
- **Exemplo com dados de 2026-12-27:** CDI de 13,65% e IPCA de 4,82% em 12 meses → (1,1365 ÷
  1,0482) − 1 ≈ 8,4% real bruto, antes de IR (verificado em 2026-12-27 — reverificar via
  regras-financeiras-vigentes-br).
- **Régua do curso para a carteira:** retorno real líquido acima de 6% excelente, 3-6%
  satisfatório, abaixo de 3% ruim; segundo o curso, a maioria fica em 3-4% [C:Hangout 03].

## 9. Assimetria de perda e recuperação

[C:9.1][S:J3b-PXE2OL4]

- **Fórmula:** alta necessária = 1 ÷ (1 − queda) − 1.
- **Valores:** quedas de 10%, 20%, 50% e 90% pedem altas de 11,1%, 25%, 100% e 900%.
- **Uso:** é o argumento para manter reserva e dinheiro com data fora de ativos que oscilam,
  e para gerir a carteira "olhando para baixo".

## 10. Teste da promessa composta

[A:BF8Ubzf_6vQ][C:5.3]

- **Fórmula:** valor final = valor inicial × (1 + taxa prometida)^n.
- **Exemplo:** 10% ao mês por 5 anos transformam R$ 10 mil em cerca de R$ 3,0 milhões
  (1,1^60 ≈ 304). 1% ao dia composto por alguns anos passaria o PIB mundial.
- **Leitura:** se a conta dá absurdo, a promessa não fecha. Régua atual: com CDI de 13,65%
  a.a., o teto bruto razoável de baixo risco fica perto de 1,1% ao mês (verificado em
  2026-12-27 — reverificar via regras-financeiras-vigentes-br). Checklist completo:
  `golpes-e-ofertas-suspeitas`.

## 11. Custo de oportunidade de um gasto

- **Fórmula:** valor futuro do gasto = gasto × (1 + taxa real)^anos; para gasto recorrente,
  use a fórmula do item 5.
- **Exemplo do canal:** investir metade do custo fixo do carro (R$ 400 por mês) dos 18 aos
  30 anos daria cerca de R$ 115 mil a ~11% a.a. nominal [S:Wg68TAyNkT8]; a 6% real, cerca
  de R$ 83 mil em reais de hoje.
- **Uso:** comparar um custo fixo novo (carro, bairro, escola) com o que ele tira do plano.
  O caso dos primeiros R$ 50 mil gastos em carro ou entrada de imóvel custa centenas de
  milhares em 20 anos [S:K2rNovY72ck].
