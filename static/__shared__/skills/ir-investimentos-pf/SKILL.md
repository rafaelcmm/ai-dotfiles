---
name: ir-investimentos-pf
description: >-
  IR do investidor pessoa física no Brasil: ações, FII, ETF, renda fixa, dividendos,
  exterior, cripto, DARF e declaração anual. Use com "vendi ações, pago imposto?", "como
  gerar DARF", "como declarar ações/FII", "declarar conta no exterior", "prejuízo
  compensa?", "isenção de 20 mil", "dividendos vão ser tributados?", "LCI ainda é isenta?",
  "carnê-leão", "cripto paga IR?", "caí na malha". Não cobre escolher investimento
  (alocacao-de-carteira), plano de previdência (independencia-financeira), empresa/MEI
  (aumento-de-renda) nem os números vigentes (regras-financeiras-vigentes-br).
---

# IR do investidor pessoa física

Conteúdo educacional, não recomendação individual de investimento (CVM) nem consultoria
tributária. Esta skill traz o **método**; os números vivem em `regras-financeiras-vigentes-br`.

**REQUIRED BACKGROUND:** `regras-financeiras-vigentes-br` — carregue antes de afirmar
qualquer alíquota, isenção, limite, prazo ou tabela. Todo número abaixo foi verificado em
2026-12-27 — reverificar via `regras-financeiras-vigentes-br`.

## Quando usar

- A família vendeu ativos e quer saber se deve imposto, quanto e como pagar.
- Vai montar ou revisar a declaração anual com investimentos, aluguéis ou exterior.
- Quer entender o efeito das mudanças de 2026-2027 (dividendos, IRPFM, JCP, isentos a 5%).
- Esqueceu DARF, recebeu aviso de pendência ou caiu na malha.
- Quer saber se PGBL, modelo completo ou declaração conjunta reduzem o imposto.

Quando a pergunta é **qual investimento escolher**, o imposto é só um insumo: abra a skill
do produto e use esta para o líquido.

## Princípios centrais

1. **Compare sempre o retorno líquido**, nunca o bruto; o IR incide sobre o rendimento
   **nominal**, inclusive a parte que só repõe a inflação.
2. **Diferir, converter, antecipar** [S:hwQgDhq74kg][S:aja12kLTwiw]: adiar o imposto
   deixa o valor cheio rendendo; levar a renda para regimes mais leves reduz a alíquota;
   antecipar a sucessão evita que o inventário decida.
3. **Na renda variável, quem apura é o investidor.** Corretora informa; não calcula por
   você. Na renda fixa e nos fundos, a fonte retém.
4. **Cada natureza é uma caixa**: operações comuns (ações, ETF de renda variável,
   derivativos), day trade e FII/Fiagro compensam prejuízo só dentro da própria caixa
   (prática do P&R; **não verificado** na base). A isenção de R$ 20 mil é só das ações à
   vista. Exterior e cripto têm regimes próprios.
5. **O controle mensal é o ativo fiscal**: custo médio e prejuízo registrados no mês são o
   que sustenta a declaração e reduz imposto futuro.
6. **Declare tudo.** O cruzamento de dados (informes, B3, Pix, DeCripto) detecta omissão
   [S:LVmKHFUL3kY]; elisão é lícita, sonegação é crime.
7. **Regra nova não se presume pela notícia.** MP pode caducar (a MP 1.303 caducou em
   08/10/2025) [S:KFehtHINO34]; leia texto e vigência.

## Perguntas de diagnóstico (antes de aconselhar)

1. Que ativos a família tem e **onde** estão custodiados (corretora no Brasil, banco,
   exterior, exchange, autocustódia)? Quem é o titular de cada um?
2. Vende ações, FII ou ETF com que frequência? Mantém controle de custo médio, prejuízo
   acumulado por natureza e DARFs pagos? Faz day trade?
3. Há DARF esquecido, declaração não entregue ou aviso da Receita?
4. Recebe dividendos de alguma empresa acima de R$ 50 mil no mês? A renda total anual
   passa ou pode passar de R$ 600 mil? Recebe JCP?
5. Tem LCI/LCA/CRI/CRA? Emitidos e integralizados até 31/12/2026 ou depois?
6. Tem fundos abertos (come-cotas), previdência (PGBL ou VGBL, tabela escolhida)?
7. Tem conta, ações, ETFs ou cripto no exterior? Recebe em moeda estrangeira?
8. Recebe aluguel de pessoa física? Vai vender ou vendeu imóvel?
9. Usa o modelo completo ou o simplificado? Renda tributável anual acima de R$ 60 mil
   e de R$ 88,2 mil? Contribui para INSS/RPPS?
10. Dependentes, despesas de saúde e educação? O casal declara junto ou separado, e qual o
    regime de bens?
11. Há aposentado ou pensionista com 65 anos ou mais, ou portador de moléstia grave na
    família?

Os dados respondidos ficam com a família: sugira guardá-los fora de qualquer repositório
público (ex.: pasta privada `~/financas/`).

## Procedimento canônico

1. **Mapeie as caixas.** Liste cada ativo, onde está e a que regra pertence (renda
   variável mensal, retenção na fonte, come-cotas, exterior anual, cripto Brasil ou
   exterior, aluguel, ganho de capital). Critério: nenhum ativo sem caixa.
2. **Feche o mês da renda variável**
   ([apuracao-mensal-renda-variavel](references/apuracao-mensal-renda-variavel.md)):
   vendas por natureza; isenção de R$ 20 mil só para ações à vista (e ouro, à parte);
   resultado = venda líquida − custo médio; abata prejuízo da mesma natureza; 15% comum,
   20% day trade e FII; desconte IRRF; atualize custo médio e prejuízo. Critério: o
   controle responde custo, prejuízo e DARF sem recalcular.
3. **Pague o DARF** ([darf-prazos-e-calendario](references/darf-prazos-e-calendario.md))
   até o último dia útil do mês seguinte, pelo Sicalc. Atraso: pague já, com acréscimos;
   sem caixa, consulte o parcelamento no e-CAC antes de virar dívida ativa (não
   verificado na base).
4. **Acompanhe as retenções**: renda fixa pela regressiva, come-cotas em maio e novembro,
   JCP a 17,5%, dividendos acima de R$ 50 mil/mês a 10%
   ([renda-fixa-fundos-e-come-cotas](references/renda-fixa-fundos-e-come-cotas.md),
   [proventos-dividendos-jcp-alta-renda](references/proventos-dividendos-jcp-alta-renda.md)).
5. **Aluguel de PF**: carnê-leão mensal, lembrando que soma com o salário no ajuste
   ([imoveis-aluguel-e-ganho-de-capital](references/imoveis-aluguel-e-ganho-de-capital.md)).
6. **Antes de 31/12**: se não há dívida cara, a reserva de emergência está completa e a
   renda é estável, simule o PGBL e decida o aporte (`financas-diagnostico-familiar`
   define a ordem). Realize prejuízos ou ganhos se a carteira pedir
   ([deducoes-dependentes-educacao-pgbl](references/deducoes-dependentes-educacao-pgbl.md)).
7. **Na declaração anual** ([declaracao-anual](references/declaracao-anual.md)): junte
   informes, confira a pré-preenchida, lance bens pelo custo, isentos, exclusivos,
   demonstrativo de renda variável, exterior (15% anual,
   [exterior-lei-14754](references/exterior-lei-14754.md)), cripto
   ([criptoativos](references/criptoativos.md)), IRPFM se a renda total passar de
   R$ 600 mil; compare simplificado x completo e conjunta x separada.
8. **Arquive** memória de cálculo, notas e comprovantes **enquanto tiver o ativo** e por
   mais 5 anos depois da declaração do ano da venda (prazo usual de fiscalização; não
   verificado na base), fora de repositório público. Notas de compra e recibos de
   benfeitoria provam o custo.

## Regras de decisão mais importantes

- **Se** vendeu ações à vista por até R$ 20 mil no mês, **então** o ganho é isento — mas
  declare; **se** passou, o ganho do mês inteiro é tributado (limite de volume, não de lucro).
- **Se** vendeu FII ou ETF com lucro, **então** há DARF em qualquer volume: FII 20%, ETF
  de ações 15% (verificado em 2026-12-27 — reverificar via `regras-financeiras-vigentes-br`).
- **Se** teve prejuízo, **então** registre no mês: compensa só a mesma natureza e não expira.
- **Se** está acumulando, **então** não gire a carteira e rebalanceie pelo aporte [C:9.6].
- **Se** a LCI/LCA/CRI/CRA foi emitida **ou** integralizada a partir de 01/01/2027,
  **então** paga 5%; o estoque emitido e integralizado até 31/12/2026 segue isento
  (verificado em 2026-12-27 — reverificar via `regras-financeiras-vigentes-br`).
- **Se** compara isento com tributado, **então** use a alíquota do mesmo prazo: LCI a 85%
  do CDI ≡ CDB a 100% acima de 720 dias e ~110% até 180 dias.
- **Se** uma empresa paga à PF mais de R$ 50 mil no mês, **então** retém 10% do total;
  **se** a renda total anual passa de R$ 600 mil, **então** simule o IRPFM (até 10%),
  lembrando que dividendos entram, e FII elegível, LCI/LCA/CRI/CRA, LCD, poupança e os
  demais excluídos listados na reference ficam fora.
- **Se** recebe JCP, **então** 17,5% retido, definitivo (os vídeos citam 15%: desatualizado).
- **Se** tem aplicação no exterior, **então** 15% no ajuste anual, sem isenção mensal,
  com compensação de perdas; crédito do imposto de fora só com tratado ou reciprocidade.
- **Se** a cripto está em exchange estrangeira, **então** é exterior (15% anual, sem a
  isenção de R$ 35 mil, que vale só para cripto no Brasil).
- **Se** a renda tributável anual é de até R$ 60 mil, **então** o imposto já é zero pelo
  redutor e o PGBL não deduz; **se** está em 27,5% no modelo completo, contribui ao
  INSS/RPPS, não tem dívida cara e já tem reserva, **então** teste o PGBL até 12%; o
  dinheiro fica preso, e o resgate cedo custa caro.
- **Se** recebe aluguel de pessoa física, **então** carnê-leão todo mês; o ajuste anual
  soma com as demais rendas.
- **Se** é autônomo PF e recebe de pessoa física ou do exterior, **então** carnê-leão
  mensal também sobre esses rendimentos, com livro-caixa para as despesas da atividade
  (**não verificado** na base; contador). Sem INSS recolhido, o PGBL não deduz.
- **Se** sair notícia de "novo imposto", **então** leia norma e vigência antes de agir.

## Guardrails

- Educacional; não é recomendação individual (CVM) nem parecer tributário. Nunca indique
  ticker, fundo, emissor ou corretora como ordem; exemplos são ilustrativos.
- Número volátil sempre com a data de verificação e o ponteiro para
  `regras-financeiras-vigentes-br`; item **não verificado** é dito como tal (códigos de
  DARF, multas, regras de carnê-leão e de ganho de capital imobiliário, lei estrangeira).
- Dados da família (CPF, valores, extratos, declarações) nunca vão para repositório, issue
  ou gist; peça em tempo de execução e sugira pasta privada local.
- Nunca sugira omitir renda ou ativo, nem estrutura cujo único propósito seja esconder.
- Encaminhe a **contador**: exterior com entidades controladas ou crédito de imposto
  estrangeiro, IRPFM com várias fontes, derivativos, cripto em autocustódia/DeFi, holding,
  muitos meses de DARF em atraso, malha com valor relevante, espólio, mudança de residência
  fiscal. A **advogado tributarista ou de família**: holding, sucessão, ITCMD, regime de
  bens, autuação. A **planejador CFP**: plano integrado com acompanhamento.

## References — quando abrir cada uma

- [apuracao-mensal-renda-variavel](references/apuracao-mensal-renda-variavel.md) — ao
  apurar um mês de ações, FII, ETF, BDR, ouro ou day trade; custo médio; compensação.
- [darf-prazos-e-calendario](references/darf-prazos-e-calendario.md) — ao gerar ou
  atrasar DARF e para o calendário fiscal do ano.
- [renda-fixa-fundos-e-come-cotas](references/renda-fixa-fundos-e-come-cotas.md) — IR de
  CDB, Tesouro, isentos 2026/2027, LCD, incentivadas, fundos, ETF de renda fixa, IOF.
- [proventos-dividendos-jcp-alta-renda](references/proventos-dividendos-jcp-alta-renda.md)
  — dividendos, retenção de 10%, IRPFM, redutor 16-B, JCP, rendimentos de FII.
- [exterior-lei-14754](references/exterior-lei-14754.md) — conta e ativos no exterior,
  apuração anual, crédito de imposto, IOF de remessa.
- [criptoativos](references/criptoativos.md) — cripto no Brasil x exterior, DeCripto.
- [declaracao-anual](references/declaracao-anual.md) — obrigatoriedade, prazo, onde cada
  investimento entra, conjunta x separada, multa e malha.
- [deducoes-dependentes-educacao-pgbl](references/deducoes-dependentes-educacao-pgbl.md)
  — redutor, deduções, teste do PGBL, VGBL, ITCMD, idoso e moléstia grave.
- [imoveis-aluguel-e-ganho-de-capital](references/imoveis-aluguel-e-ganho-de-capital.md)
  — carnê-leão, holding de aluguel, venda de imóvel.
- [planejamento-tributario-legal](references/planejamento-tributario-legal.md) — elisão
  por situação, zonas cinzentas, como ler notícia de mudança.
- [modelos-de-calculo](references/modelos-de-calculo.md) — exemplos recalculados (DARF,
  retorno real líquido, taxa equivalente, PGBL, IRPFM, exterior, carnê-leão).
- [numeros-de-referencia](references/numeros-de-referencia.md) — todos os números com
  fonte e status antes de citar um.
- [divergencias-e-posicoes](references/divergencias-e-posicoes.md) — quando as fontes
  discordam ou a família cita frase forte de influenciador.
- [glossario](references/glossario.md) — termos fiscais.
- [fontes-e-leituras](references/fontes-e-leituras.md) — títulos das fontes e normas.

Related: `regras-financeiras-vigentes-br`, `financas-diagnostico-familiar`,
`renda-fixa-brasil`, `acoes-analise-fundamentalista`, `fiis-fundos-imobiliarios`,
`investimento-exterior-etf`, `alocacao-de-carteira`, `independencia-financeira`,
`moradia-e-financiamento`, `protecao-familiar-seguros`, `aumento-de-renda`,
`golpes-e-ofertas-suspeitas`.
