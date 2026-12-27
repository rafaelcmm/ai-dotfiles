# Números de referência da independência financeira, com status

Status confrontado com a base regulatória verificada em **2026-12-27**. Todo valor "volátil"
deve ser reverificado via `regras-financeiras-vigentes-br` antes de citar; o valor canônico
mora lá, não aqui.

## Conteúdo

- Mercado e juros
- Previdência privada e sucessão
- IR que afeta a renda da IF
- Premissas e réguas de método
- Dados históricos e ilustrativos

## Mercado e juros

| Valor | Contexto | Fonte | Status (2026-12-27) |
|---|---|---|---|
| Selic 14,25-15% citada | Vídeos recentes | [S:UrjqwiMLUSU][S:WtlAVPpdkc4] | **Superado:** Selic 13,75% (mantida em 09/12/2026), CDI 13,65%, IPCA 12m 4,82% (nov/2026) |
| Juro real ex-post | Selic/CDI × IPCA | cálculo | ~8,4% bruto; ~6,5% líquido de IR de 15% |
| Poupança TR + 0,5% a.m. | Selic > 8,5% | [S:UrjqwiMLUSU] | **Confere** (~0,67% no período de 23/12/2026); isenta de IR |
| Custódia Tesouro 0,20% a.a.; Selic isento até R$ 10 mil | Tesouro | [S:UrjqwiMLUSU] | **Confere**; cobrada também nos cupons |
| Renda+: custódia 0 até 6 salários mínimos na renda, 0,10% acima | Tesouro | base | **Confere**; salário mínimo R$ 1.743 em 2027 |
| NTN-B 2026 | Carteira rentista do curso | [C:9.7] | **Vencida** em 15/08/2026 |
| NTN-F ~10%; NTN-B ~IPCA + 4,8-5% | Carteira rentista | [C:9.7] | **Superado**: taxas de 2018-2019 |
| Calendário de cupons (mai/nov, fev/ago, jan/jul) | Carteira rentista | [C:9.7] | **Confere** (STN); "par/ímpar" é padrão observado |
| ~0,5% a.a. de taxa de banco no Tesouro | [C:Hangout 04] | — | Sem valor oficial; regulamento só permite taxa do agente informada antes |
| FGC R$ 250 mil | Por conglomerado | [S:UrjqwiMLUSU] | **Confere**; teto de R$ 1 milhão a cada 4 anos |

## Previdência privada e sucessão

| Valor | Contexto | Fonte | Status |
|---|---|---|---|
| 12% da renda tributável | Dedução PGBL | [S:Qg2zP2BN2E4] | **Confere**; modelo completo + RGPS/RPPS |
| 35% → 10% em 10 anos | Regressiva | [S:s8PNPj26AyY] | **Confere** (Lei 11.053) |
| Opção da tabela até o 1º resgate/benefício | Previdência | [S:s8PNPj26AyY] | **Confere** (Lei 14.803/2024); irretratável |
| Portabilidade preserva prazo | Previdência | [S:s8PNPj26AyY] | **Confere**; só entre planos do mesmo tipo; IR e prazo **não confirmados** |
| IOF 5% no VGBL acima de R$ 600 mil/ano por CPF | Aportes | — | **Vigente desde 01/01/2026**; fim em 2027 não confirmado |
| ITCMD sobre VGBL "em disputa" | Sucessão | [S:hwQgDhq74kg] | **Corrigido:** não incide sobre PGBL nem VGBL (STF Tema 1214; LC 227/2026, art. 150, III) |
| R$ 60 mil / R$ 88,2 mil | Redutor anual IRPF | — | **Confere** (Lei 15.270); afeta o PGBL |
| 0,10-0,23% a.a. | Planos de ETF | [S:Qg2zP2BN2E4] | Dado comercial, não verificado |
| ~R$ 312 mil em 30 anos por 0,45 p.p. | Custo de taxa | [S:Qg2zP2BN2E4] | Exemplo do autor |
| 72% do CDI; ~3% a.a. em cascata | Fundo de banco | [C:Hangout 03] | Exemplo de época |

## IR que afeta a renda da IF

Detalhe e uso em `ir-investimentos-pf`.

| Valor | Contexto | Fonte | Status |
|---|---|---|---|
| 22,5 / 20 / 17,5 / 15% | Renda fixa por prazo | [S:Iizot-cHbf4][C:Hangout 10] | **Confere** (Lei 11.033) |
| LCI/LCA/CRI/CRA isentos | Renda fixa incentivada | vários | **Mudou:** 5% para emitidos ou integralizados desde 01/01/2027 (Lei 15.588) |
| IRRF de 10% sobre o **total** do mês quando a mesma PJ paga > R$ 50 mil à mesma PF; dividendos entram na base do IRPFM | Retenção | [S:SwOTqL0Q6Lg] | **Confere** (Lei 15.270) |
| R$ 600 mil/ano; 10% a partir de R$ 1,2 mi | IRPFM | [S:SwOTqL0Q6Lg] | **Confere**; base é a renda **total** |
| JCP 15% | Retenção | [S:01glnuBawPk] | **Superado:** 17,5% desde 01/01/2026 |
| R$ 20 mil/mês de vendas; 15% / 20% | Ações à vista / day trade | [S:SbWukEU87QE] | **Confere** |
| ETF de ações sem isenção de R$ 20 mil | ETFs | [S:hwQgDhq74kg] | **Confirmado** (P&R 2026) |
| 20% no ganho de venda de FII | FIIs | [S:aja12kLTwiw] | **Confirmado** (Lei 8.668, art. 18) |
| Rendimento de FII isento | Distribuição | vários | **Confere** com condições |
| Debêntures incentivadas 0% | Infraestrutura | [S:hwQgDhq74kg] | **Confere**, emissões até 31/12/2030 |
| 15% exterior no ajuste anual | Lei 14.754 | [S:Uht-dK2xd0Q] | **Confere** |
| US$ 60 mil; 18-40% | Estate tax | [A:i-Rd2OGF3lA] | Lei estrangeira, não verificada |

## Premissas e réguas de método

| Valor | Contexto | Fonte | Status |
|---|---|---|---|
| Custo × 4 | Meta de receita | [C:2.4][C:2.6] | Regra do curso |
| Custo × 12 ÷ 0,06 ou ÷ 0,04 | Meta de patrimônio | [C:2.4] | Premissa; ver `numero-de-if.md` |
| Renda ÷ ((1 + t)^(1/12) − 1) | Perpetuidade | [C:9.7] | Fórmula; R$ 5 mil → ~R$ 1,03 mi a 6%, ~R$ 950 mil a 6,5% |
| 0,5% a.m. ≈ 6,2% a.a. (× 200) | Regra de bolso | [C:Hangout 05][S:vqpJm1hW59A] | Premissa |
| 4% / 5% / 5,75% / 8% | Taxas de retirada | ver `taxa-de-retirada.md` | Premissas |
| 20-25% | Margem sobre o gasto | [S:vqpJm1hW59A] | Método |
| 25% / 15% / 8% da renda | Taxa de poupança | [S:1s52GX25UKw][C:Hangout 04][S:l2ceA9ufqrg] | Método |
| 1,5x/4x/12x/29x | Régua por idade | [S:1s52GX25UKw] | Pressupõe 25% a 8% real desde os 20 |
| < 3% / 3-6% / > 6% | Rentabilidade real líquida | [C:Hangout 03] | Régua do curso |
| 6-8% real | Expectativa com RV | [C:Hangout 10] | Use como teto |
| 6,5% real líquido | Backtest 2006-2018 | [C:9.7][C:9.6] | Janela de juro real alto |
| 30% da receita | Teto de prestações | [C:2.6] | Regra do curso |
| ~10% | Colchão de liquidez no usufruto | [S:49qN6OBcjJs] | Método |
| 70-75% | Parcela gastável da renda gerada | [S:7ITJ1oDyuOQ] | Método |
| ~15 FIIs | Diversificação na carteira rentista | [C:9.7] | Valores por fundo de 2019 |
| R$ 200 mil/dia | Liquidez mínima de pagadoras | [C:9.7] | Valor nominal de 2019 |
| ~R$ 1 milhão | Custo de um filho até 18 anos | [A:VCTfEIErO4g] | Estimativa da fonte |
| 65/62 anos; 20/15 anos | INSS pós-EC 103 | [A:DlmogLszE3A] | **Não consta da base**; reverificar |

## Dados históricos e ilustrativos

| Valor | Contexto | Fonte | Status |
|---|---|---|---|
| R$ 1 mi de 1994/95 ≈ R$ 7,3-7,5 mi | Correção pelo IPCA | [S:HNPxqjOO1Xo] | Cálculo da fonte na data do vídeo; desatualizado, recalcular |
| 38,9% / 16,9% / 7% | Risco de esgotar a 4% (caixa / 60-40 / ações globais) | [S:pVyWAtaWd88] | Estudo de 39 países, 1890-2023 |
| −20% → +25%; −50% → +100% | Recuperação de queda | [C:9.1] | Aritmética: 1 ÷ (1 − queda) − 1 |
| 20% / 0% | Janelas de 5 / 10 anos com perda (Ibovespa 1996-2018) | [C:9.4] | Dado de época |
| R$ 100/mês por 45 anos | "Receita de guru" | [C:1.2] | ~R$ 262 mil a 6% real; ~R$ 481 mil a 8% |
