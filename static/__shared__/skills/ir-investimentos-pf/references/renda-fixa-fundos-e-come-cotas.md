# Renda fixa, fundos, come-cotas e IOF: regras de IR

Referência de profundidade da skill `ir-investimentos-pf`. Números **verificados em 2026-12-27 — reverificar via `regras-financeiras-vigentes-br`**. Comparar produtos, gross-up completo, FGC e escolha de título ficam em `renda-fixa-brasil`; aqui está só o imposto e a declaração.

## Sumário
- Regras vigentes
- Isentos até 2026 e 5% a partir de 2027
- Fundos e come-cotas
- Método: quanto de IR esta aplicação vai pagar
- Diferimento na renda fixa
- Regras de decisão
- Erros comuns e correções às fontes

## Regras vigentes

| Produto | IR para PF | Norma | Status |
|---|---|---|---|
| CDB, RDB, LC, Tesouro Direto, debêntures comuns, compromissadas | Regressiva retida na fonte: 22,5% até 180 dias; 20% de 181 a 360; 17,5% de 361 a 720; 15% acima de 720 | Lei 11.033, art. 1º | CONFIRMADO |
| Cupons de NTN-B / NTN-F e de debêntures | Regressiva contada da **compra** até cada cupom | Lei 11.033 | CONFIRMADO [S:K2Y_4jkfTCg] |
| LCI, LCA, CRI, CRA, LIG, CDA, WA, CDCA, LH emitidos **e** integralizados até 31/12/2026 | Isentos, inclusive no secundário | Lei 11.033, art. 3º; Lei 15.588, art. 38 | CONFIRMADO |
| Os mesmos emitidos **ou** integralizados a partir de 01/01/2027 | IRRF de **5%** | Lei 15.588, art. 36 | CONFIRMADO |
| LCD | Alíquota 0% para PF residente; vencimento mínimo 12 meses | Lei 14.937/2024, art. 6º | CONFIRMADO |
| Debêntures incentivadas (infraestrutura) | 0% para PF, emissões até 31/12/2030 | Lei 12.431, art. 2º | CONFIRMADO |
| Poupança | Isenta | Lei 8.981, art. 68, III | CONFIRMADO |
| IOF em resgate antes de 30 dias | Regressivo de 96% (1º dia) a 3% (29º), limitado ao rendimento; zero a partir do 30º | Decreto 6.306, art. 32 | CONFIRMADO |
| Fundos abertos e fechados | Come-cotas em maio e novembro: 15% (geral) ou 20% (curto prazo), complemento no resgate pela regressiva | Lei 14.754, arts. 16-28 | CONFIRMADO |
| Fundos de ações | 15% só no resgate, sem come-cotas | Lei 14.754 | CONFIRMADO |
| ETF de renda fixa | IRRF 25% (prazo médio até 180 dias), 20% (181-720), 15% (acima de 720) | Lei 13.043, art. 2º | CONFIRMADO |
| FIP, ETF de renda variável, FIDC que cumprem requisitos | 15% só na distribuição, amortização ou resgate | Lei 14.754, arts. 18, 24, 25 | CONFIRMADO |
| Tesouro Reserva | IR, IOF e custódia citados pela imprensa (regressiva; IOF nos 30 primeiros dias) | — | **NÃO CONFIRMADO** |

## Isentos até 2026 e 5% a partir de 2027

- A exceção exige **as duas** condições: emitido e integralizado até 31/12/2026. Título emitido em 2026 e integralizado em 2027 paga 5%.
- O estoque de 2026 continua isento até o vencimento, inclusive se for vendido no secundário.
- Compra na virada do ano: confira a **data de liquidação** na nota. Ordem que liquida em 2027 cai na regra de 5%, mesmo que o título tenha sido emitido em 2026 (liquidação e dias úteis bancários: **não verificado**; confirme com a instituição).
- A partir de 2027, a vantagem do isento diminui: refaça a taxa equivalente (ver o método e `renda-fixa-brasil`).
- FII e Fiagro passam a sofrer 5% definitivo sobre esses papéis novos dentro do fundo; a distribuição ao cotista segue isenta.
- Propostas que não vingaram: 15% sobre LCA/CRA (PL 5369) [S:hrolGHLBLP0]; 17,5% único e 5% em 2026 pela MP 1.303, que caducou em 08/10/2025 [S:KFehtHINO34].

## Fundos e come-cotas

- O come-cotas antecipa IR no último dia útil de maio e novembro, reduzindo a quantidade de cotas; no resgate cobra-se a diferença até a alíquota da regressiva.
- Fundos de curto prazo antecipam a 20%.
- A rentabilidade divulgada do fundo já vem líquida da taxa de administração, mas não do IR [C:Hangout 13].
- Fundos de previdência (PGBL/VGBL) não têm come-cotas: o IR vem no resgate pela tabela escolhida (`independencia-financeira`).

## Método: quanto de IR esta aplicação vai pagar

1. Identifique o produto e a data de **emissão e integralização** (para isentos) ou de compra (para regressiva).
2. Conte o prazo até o resgate, vencimento ou cupom e leia a alíquota.
3. IR = alíquota × rendimento **nominal** (o IR incide também sobre a parte que só repõe a inflação).
4. Se o resgate for antes de 30 dias, aplique primeiro o IOF sobre o rendimento.
5. Retorno real líquido = (1 + nominal × (1 − IR)) ÷ (1 + IPCA) − 1. O atalho "juro real × (1 − IR)" está **errado**: superestima o retorno, porque o IR incide também sobre a parte nominal que repõe a inflação (ver `modelos-de-calculo.md`, item 4).
6. Para comparar isento e tributado, compare taxas líquidas **no mesmo prazo** [S:LVmKHFUL3kY][S:aja12kLTwiw][S:KFehtHINO34].

Exemplo do curso, recalculado: R$ 1.000 que viram R$ 1.100 em menos de 6 meses pagam R$ 22,50 e entregam R$ 1.077,50 [C:Hangout 03]. Mais exemplos em `modelos-de-calculo.md`.

## Diferimento na renda fixa

- Cada vencimento curto antecipa o IR e reinicia a regressiva. No exemplo da fonte, R$ 25 mil em 9 anos chegam a R$ 71,2 mil rolando a cada 3 anos e a R$ 74,2 mil sem resgatar [S:hwQgDhq74kg] (taxa do exemplo não informada; use como ordem de grandeza).
- Ao montar carteira de renda com títulos de cupom, compre antes de parar de trabalhar, para que os primeiros cupons já saiam a alíquotas menores [S:K2Y_4jkfTCg][C:9.7].

## Regras de decisão

- **Se** compara LCI/LCA com CDB, **então** converta pela alíquota do prazo, **porque** a equivalência muda: LCI isenta a 85% do CDI equivale a CDB de 100% acima de 720 dias e de ~110% até 180 dias. A fonte que diz "~110% em prazos longos" [S:LVmKHFUL3kY] inverte o prazo.
- **Se** o isento é novo (2027 em diante), **então** desconte os 5%: 85% do CDI viram ~80,75% líquidos, equivalentes a ~95% do CDI num CDB acima de 720 dias.
- **Se** pode precisar do dinheiro antes de 30 dias, **então** conte com IOF.
- **Se** tem fundo aberto de renda fixa caro, **então** compare com ETF de renda fixa ou título direto, **porque** o come-cotas e a taxa reduzem o efeito dos juros compostos [A:9ZBL46pilFo].
- **Se** recebeu cupom ou vencimento, **então** não há DARF: o IR já foi retido; a declaração só registra.

## Erros comuns e correções às fontes

| Afirmação | Fonte | Situação em 2026-12-27 |
|---|---|---|
| "LCI e LCA são isentas" | [C:Hangout 03] | Só o estoque emitido e integralizado até 31/12/2026; novos pagam 5% |
| Carência de LCI/LCA de 60 ou 90 dias | [C:Hangout 10] | **Corrigido**: prazo mínimo de 6 meses em geral; LCA com índice de preços 12 meses; LCI com índice de preços 36 meses (Res. CMN 5.215/2025) |
| 17,5% único na renda fixa | [S:KFehtHINO34] | Não vigente (MP 1.303 caducou) |
| Atalho (juro real) × 0,75 | vídeo do método de retirada | Errado: IR incide sobre o nominal |
| ETF de renda fixa "15% fixo" | [A:9ZBL46pilFo] | Só com prazo médio acima de 720 dias; 25% e 20% abaixo |
| Debêntures cobertas pelo FGC | erro comum [C:9.7] | Não têm FGC; isenção só nas incentivadas |
