# Modelos de cálculo: exemplos recalculados de IR do investidor

Referência de profundidade da skill `ir-investimentos-pf`. Valores e alíquotas **verificados em 2026-12-27 — reverificar via `regras-financeiras-vigentes-br`**. Os exemplos são ilustrativos, com números redondos e sem deduções salvo quando indicado; recalcule com os dados reais da família.

## Sumário
- 1. Ações: mês tributado e mês isento
- 2. FII e day trade
- 3. Renda fixa: regressiva e IOF
- 4. Retorno real líquido
- 5. Isento x tributado (taxa equivalente)
- 6. PGBL: imposto diferido
- 7. Redutor anual
- 8. Imposto mínimo (IRPFM)
- 9. Exterior: ajuste anual
- 10. Carnê-leão e ajuste
- 11. Modelos do curso

## 1. Ações: mês tributado e mês isento

- Vendas no mês: R$ 25.000; custo médio das ações vendidas: R$ 22.000 → lucro R$ 3.000.
- Prejuízo acumulado de ações (operações comuns): R$ 1.000 → base R$ 2.000.
- IR = 15% × 2.000 = R$ 300; IRRF retido = 0,005% × 25.000 = R$ 1,25 → **DARF de R$ 298,75**.
- Mesmo lucro com vendas de R$ 19.000: **isento**; o prejuízo de R$ 1.000 segue guardado e o lucro vai a "rendimentos isentos".

## 2. FII e day trade

- Venda de cotas de FII com lucro de R$ 2.000, qualquer volume: 20% → **R$ 400**.
- Day trade com lucro de R$ 1.000: 20% = R$ 200, menos IRRF de 1% (R$ 10) → **R$ 190**.

## 3. Renda fixa: regressiva e IOF

- Exemplo do curso: R$ 1.000 viram R$ 1.100 em menos de 180 dias → IR = 22,5% × 100 = R$ 22,50 → R$ 1.077,50 líquidos [C:Hangout 03].
- O mesmo rendimento acima de 720 dias pagaria R$ 15.
- Resgate antes de 30 dias: o IOF incide antes, sobre o rendimento (96% no 1º dia a 3% no 29º).

## 4. Retorno real líquido

Fórmula: (1 + nominal × (1 − IR)) ÷ (1 + IPCA) − 1.

- CDI 13,65%, IR 15%, IPCA 12m 4,82% (dez/2026): (1 + 0,116025) ÷ 1,0482 − 1 ≈ **6,5%**.
- Com IR de 22,5%: ≈ **5,5%**.
- O atalho (juro real × 0,75) daria 6,6% com 25% e 7,5% com 15%: superestima porque ignora que o IR incide sobre a inflação também.

## 5. Isento x tributado (taxa equivalente)

Taxa tributada equivalente = taxa isenta ÷ (1 − alíquota do prazo).

- LCI do estoque 2026 a 85% do CDI ≡ CDB a 100% do CDI acima de 720 dias; ≡ ~109,7% até 180 dias.
- LCI nova (2027+) a 85%, com 5%: líquido 80,75% ≡ CDB a ~95% do CDI acima de 720 dias.
- Gross-up completo e comparação de produtos: `renda-fixa-brasil`.

## 6. PGBL: imposto diferido

- Renda tributável R$ 300 mil; aporte de 12% = R$ 36 mil; alíquota marginal 27,5% → R$ 9.900 diferidos [S:Qg2zP2BN2E4][S:hwQgDhq74kg].
- Ordem de grandeza: 12% × 27,5% ≈ 3,3% da renda tributável por ano.
- No resgate, o IR (regressiva ou progressiva) incide sobre o total acumulado.

## 7. Redutor anual

- Rendimento tributável de R$ 70.000: redução = 8.429,73 − 0,095575 × 70.000 = **R$ 1.739,48**.
- Até R$ 60.000: imposto zero, e o PGBL não tem o que deduzir.

## 8. Imposto mínimo (IRPFM)

Alíquota = REND ÷ 60.000 − 10 (em %), teto de 10% a partir de R$ 1,2 milhão.

- **(a) R$ 900 mil, tudo dividendos de uma PJ, R$ 75 mil por mês.** Retenção: 10% × 75.000 × 12 = R$ 90.000. Alíquota: 900.000 ÷ 60.000 − 10 = 5% → IRPFM R$ 45.000. Saldo: 45.000 − 90.000 → **R$ 45.000 a compensar ou restituir** (antes do redutor do art. 16-B; mecânica no programa de 2027 a confirmar).
- **(b) Mesmos R$ 900 mil, sendo R$ 300 mil de salário e R$ 600 mil de dividendos pagos em 12 × R$ 50 mil.** Sem retenção (não passa de R$ 50 mil no mês). IRPF do salário ≈ 300.000 × 27,5% − 10.904,66 = R$ 71.595,34 (sem deduções). IRPFM R$ 45.000 − 71.595,34 < 0 → **nada a pagar de IRPFM**.
- **(c) R$ 1,5 milhão de renda total, sem salário, em dividendos**: alíquota 10% → R$ 150.000, menos retenções e redutor.

Leitura: quem já paga IRPF alto sobre renda do trabalho tende a não pagar IRPFM; quem vive de dividendos de empresa com carga baixa é o alvo.

## 9. Exterior: ajuste anual

- Ano com venda com ganho de R$ 10.000 e dividendos de R$ 2.000 (em reais), venda com perda de R$ 4.000 e perda de anos anteriores de R$ 1.000.
- Base = 10.000 + 2.000 − 4.000 − 1.000 = R$ 7.000 → 15% = **R$ 1.050** no ajuste; crédito do imposto retido lá fora só com tratado ou reciprocidade.

## 10. Carnê-leão e ajuste

- Aluguel de R$ 3.000/mês de PF, sem deduções: 15% × 3.000 − 394,16 = R$ 55,84 por mês antes do redutor (o Carnê-Leão Web aplica deduções e redutor) → R$ 670,08 no ano.
- Se o locador já está em 27,5% pelo salário, os R$ 36.000 de aluguel custam cerca de 27,5% × 36.000 = R$ 9.900 no ano; descontado o carnê-leão, ~**R$ 9.230 a pagar no ajuste** (sem deduções).

## 11. Modelos do curso

- **Planilha de backtest** [C:9.6]: rentabilidade líquida = retorno anual × (1 − 15% de IR), depois deflacionada pelo IPCA. O IR de 15% médio é coerente com a regressiva longa e com ações; a planilha ignora come-cotas, isenções e a data de cada imposto, então o real tende a ser pior.
- **Retorno real líquido do hangout** [C:Hangout 03]: (1 + nominal × (1 − IR) − taxas) ÷ (1 + inflação) − 1; régua do curso: abaixo de 3% ruim, 3-6% satisfatório, acima de 6% excelente. Com o juro de dez/2026, 6% é alcançável só com renda fixa, então a régua envelheceu.
- **Rolagem** [S:hwQgDhq74kg]: R$ 25 mil em 9 anos → R$ 71,2 mil rolando a cada 3 anos x R$ 74,2 mil sem resgatar (taxa não informada na fonte).
