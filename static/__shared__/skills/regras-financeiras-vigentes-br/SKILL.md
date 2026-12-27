---
name: regras-financeiras-vigentes-br
description: >-
  Fonte única, datada e com fonte primária, dos números e normas voláteis de finanças
  pessoais no Brasil: alíquotas de IR, FGC, tetos de juros, MEI, Selic, CDI, IPCA, salário
  mínimo. Use quando alguém pergunta "qual a alíquota hoje?", "LCI ainda é isenta?", "o FGC
  cobre quanto?", "qual o teto do MEI?", "quanto está a Selic?", "isso mudou?", quando outra
  skill do pacote precisar de um número, ou quando sair lei, MP ou resolução nova. Não
  ensina a declarar imposto (ir-investimentos-pf), escolher título (renda-fixa-brasil) nem
  quitar dívida (quitacao-dividas).
---

# Regras financeiras vigentes no Brasil

Alíquota, isenção, limite, teto e taxa mudam por lei, MP, resolução, decisão judicial e reunião
do Copom — várias vezes por ano. Esta skill não é autoridade sobre o que vale hoje. É o registro
do que foi **medido na fonte primária**, em que data, e de como medir de novo.

Levantamento de **2026-12-27**. Cada item traz o seu status: só CONFIRMADO pode ser dito como vigente.

## A regra única

> Todo número desta skill é uma medição datada. Antes de dizê-lo ao usuário como vigente,
> confira se ele ainda está dentro da validade (seção "Quando o número não pode ser usado").
> Se a reverificação discordar da reference, a fonte primária vence e a reference é corrigida
> no mesmo change.

Só entre 2025-06 e 2026-12, sem ninguém mexer no pacote: LCI/LCA perderam a isenção para títulos
novos (Lei 15.588/2026), o IRPF zerou até R$ 5 mil/mês (Lei 15.270/2025), dividendos passaram a
ter retenção, o JCP subiu para 17,5%, o VGBL ganhou IOF acima de R$ 600 mil/ano, o teto do MEI
foi a R$ 110 mil para 2027 (LC 238/2026) e o caso Master mostrou que o FGC é por conglomerado.
Material de 2018-2019 erra quase todos esses pontos.

## Quando usar

- Antes de dizer qualquer alíquota, isenção, limite do FGC, teto de juros, limite do MEI/Simples,
  valor de indicador ou prazo legal.
- Quando outra skill do pacote aponta para cá: ela traz o número com data; aqui está a regra
  completa, a norma e o caminho para reverificar.
- Quando o usuário cita notícia, vídeo ou curso com número diferente.
- Quando sai norma nova, começa ano fiscal ou temporada de declaração, ou passa uma data do
  calendário de vencimentos.
- Antes de decisão grande ou irreversível que dependa de regra tributária ou de crédito.

## Princípios centrais

1. **Fonte primária ou nada.** Planalto, Receita, BCB, CVM, B3, Tesouro, FGC, Susep, ANS, STF e STJ.
   Imprensa só localiza a norma; nunca atualiza número.
2. **Data junto do número, sempre.** "15% (verificado em 2026-12-27)" é informação; "15%" sozinho é
   palpite com cara de fato.
3. **Status manda no discurso.** CONFIRMADO se diz como vigente; PARCIAL, só o núcleo; NÃO
   CONFIRMADO, nunca como fato; CORRIGIDO, só a regra nova.
4. **Transição importa tanto quanto a regra.** Quem comprou LCI em 2026 segue isento; quem
   integralizar em 2027 paga 5%. Pergunte a data da aplicação, não só o produto.
5. **Uma fonte de verdade.** O número volátil mora aqui; as outras skills citam com data e apontam
   para cá. Divergência entre duas skills é bug: corrija as duas no mesmo change.
6. **Na dúvida, o status mais fraco.** Lacuna vira NÃO CONFIRMADO com o motivo, nunca memória.

## Procedimento canônico

### A. Responder com um número

1. **Identifique o item** e abra a reference do tema (índice abaixo).
2. **Leia o status e a data.** CONFIRMADO dentro da validade → use, citando a data. Qualquer outro
   caso → passo 3.
3. **Cheque a validade** pelos gatilhos da próxima seção. Disparou um → reverifique (B) antes de usar,
   ou diga explicitamente que o número é de 2026-12-27 e pode ter mudado.
4. **Cheque a transição.** A regra depende de data de emissão, integralização, contratação, opção ou
   ano-calendário? Pergunte.
5. **Responda com:** número, norma, data de verificação, status e, se houver, a pendência ("sanção até
   11/01/2027", "ADI pendente").

### B. Reverificar e atualizar

1. Abra a fonte primária indicada em "Reverificar" no item.
2. Confira número, vigência, transição e se a norma foi revogada, alterada, suspensa ou caducou.
3. Classifique (CONFIRMADO, CORRIGIDO, PARCIAL, NÃO CONFIRMADO).
4. Atualize a reference **no mesmo change**: regra, norma, vigência, URL, data, status. Preserve a
   regra antiga enquanto houver posição viva sob ela.
5. Procure nas outras skills o número antigo e corrija-as com a nova data; se o número alimentava
   uma decisão, revise a decisão.
6. Registre o que não fechou como NÃO CONFIRMADO.

Diretório de fontes, armadilhas de acesso (403, erro 500), modelo de item e comandos de busca:
[references/protocolo-de-reverificacao.md](references/protocolo-de-reverificacao.md).

## Quando o número não pode ser usado sem reverificar

Reverifique antes de usar quando **qualquer** destes for verdadeiro:

- passou uma data do calendário de vencimentos (próximas: **01/01/2027**, **11/01/2027**,
  **26-27/01/2027**, mar/2027);
- o item é **indicador** (Selic, CDI, IPCA, TR) e já houve Copom ou divulgação nova desde a data de
  referência;
- o status é PARCIAL ou NÃO CONFIRMADO e a resposta depende do detalhe não confirmado;
- o ano-calendário mudou (tabela do IRPF, salário mínimo, DAS, teto do MEI, critérios de declaração);
- o usuário trouxe norma, notícia ou número diferente;
- a decisão é grande ou irreversível (resgate antecipado, aporte acima de R$ 600 mil em VGBL, opção de
  tabela de previdência, troca de regime de empresa, renegociação judicial);
- passaram mais de 90 dias desde a verificação, para qualquer item.

Sem poder reverificar (sem rede, fonte fora do ar), diga a data da medição e que o número pode ter
mudado. Nunca o apresente como vigente sem essa ressalva.

## Ledger por tema

| Tema | Itens | Verificado | Itens frágeis | Reference |
|---|---|---|---|---|
| IR de investimentos | renda fixa, LCI/LCA 2027, ações, FII, fundos, JCP, dividendos, ETF, exterior, cripto, IOF | 2026-12-27 | cripto (PARCIAL), IOF câmbio (ADC 96) | [tributacao-investimentos](references/tributacao-investimentos.md) |
| IRPF | tabelas 2026, redutor, deduções, obrigatoriedade, prazo, lucro isento do MEI | 2026-12-27 | tabela 2027 e IN 2027 (NÃO CONFIRMADO) | [irpf-tabela-e-declaracao](references/irpf-tabela-e-declaracao.md) |
| Crédito e dívidas | rotativo, cheque especial, portabilidade, consignado CLT, mínimo existencial, Desenrola, prescrição | 2026-12-27 | Desenrola 3.0 (PARCIAL, sanção) | [credito-e-dividas](references/credito-e-dividas.md) |
| FGC e proteção | limites, cobertura, caso Master, Res. 5.295, impenhorabilidade, bem de família | 2026-12-27 | total pago no Master (NÃO CONFIRMADO) | [fgc-e-protecao](references/fgc-e-protecao.md) |
| Tesouro e renda fixa | custódia, títulos, Reserva, liquidez, mínimo, cupons, poupança, prazo de LCI/LCA, carteira de fundos | 2026-12-27 | Tesouro Reserva: IR, IOF, custódia (NÃO CONFIRMADO) | [tesouro-e-renda-fixa](references/tesouro-e-renda-fixa.md) |
| Previdência e saúde | PGBL, VGBL, tabelas, portabilidade, IOF VGBL, ITCMD, ANS (reajuste e faixas etárias), invalidez | 2026-12-27 | portabilidade sem IR e prazo (NÃO CONFIRMADO) | [previdencia-e-saude](references/previdencia-e-saude.md) |
| MEI e Simples | teto MEI e excesso, DAS, DASN-SIMEI, INSS do MEI, ME/EPP, anexos, Presumido, IRPJ/CSLL/PIS/COFINS, INSS, CBS/IBS, seguro-desemprego | 2026-12-27 | DAS 2027, dividendos do Simples (ADI) | [mei-e-simples](references/mei-e-simples.md) |
| Indicadores | Selic, CDI, IPCA, TR, poupança, salário mínimo, Copom | 2026-12-27 | todos (envelhecem rápido) | [indicadores](references/indicadores.md) |
| Societário | dividendo obrigatório, tag along | 2026-12-27 | revisão do Novo Mercado | [regras-societarias-acoes](references/regras-societarias-acoes.md) |

## Números que mais aparecem (verificados em 2026-12-27)

Atalho para as perguntas frequentes. Regra completa, norma e transição na reference.

- Renda fixa: IR 22,5% / 20% / 17,5% / 15% por prazo; LCI/LCA/CRI/CRA/LIG isentas só se emitidas e
  integralizadas até 31/12/2026, 5% depois; LCD e debênture incentivada 0%; poupança isenta.
- Ações: isenção se vendas do mês até R$ 20 mil; 15% swing, 20% day trade. FII: rendimento isento com
  condições, 20% no ganho de capital. ETF de ações: 15%, sem isenção.
- Dividendos: IRRF 10% acima de R$ 50 mil/mês da mesma PJ; JCP 17,5%; imposto mínimo acima de
  R$ 600 mil/ano.
- IRPF: imposto zero até R$ 5 mil/mês de renda tributável; redutor até R$ 7.350.
- FGC: R$ 250 mil por CPF por conglomerado; R$ 1 milhão a cada 4 anos; LIG fora.
- Crédito: rotativo com juros e encargos limitados a 100% do valor original; cheque especial até 8%
  a.m.; mínimo existencial R$ 600; negativação até 5 anos (CDC, art. 43); prescrição de 5 anos só para
  dívida líquida em instrumento (CC, art. 206, § 5º, I), com contagem e interrupção decididas no caso
  concreto; prescrita, a dívida não pode ser cobrada, mas continua no Serasa Limpa Nome.
- Tesouro: custódia 0,20% a.a. (Selic isento até R$ 10 mil); sem mínimo de R$ 30; Reserva 24x7.
- MEI: R$ 81 mil (2026), R$ 110 mil (2027), R$ 140 mil (2028). Simples/EPP: R$ 4,8 milhões.
- Selic 13,75% a.a.; CDI 13,65%; IPCA 12 meses 4,82% (nov/2026); salário mínimo R$ 1.621 (2026) e
  R$ 1.743 (2027).

## Afirmações comuns que estão erradas

Material de curso de 2018-2019 e muito vídeo repetem estas. A regra certa está na reference.

| Afirmação | Correção | Reference |
|---|---|---|
| "LCI/LCA são isentas" (sem data) [C:Hangout 10] | só estoque até 31/12/2026 | tributacao-investimentos |
| "Carência de LCI/LCA de 30-90 dias" [C:Hangout 10] | 6, 12 ou 36 meses | tesouro-e-renda-fixa |
| "Banco para os juros após 180 dias" [C:2.1] | regra contábil de 90 dias; dívida segue | credito-e-dividas |
| "Depositário infiel pode ser preso" [C:2.1] | vedado pela SV 25 | credito-e-dividas |
| "FGC por instituição" / "LIG tem FGC" | por conglomerado; LIG fora | fgc-e-protecao |
| "Custódia do Tesouro 0,3%", "mínimo R$ 30" | 0,20%; sem mínimo | tesouro-e-renda-fixa |
| "Todo o Tesouro é 24x7" | só o Tesouro Reserva | tesouro-e-renda-fixa |
| "Cripto isento até R$ 35 mil" em exchange estrangeira | isenção só no Brasil | tributacao-investimentos |
| "Dividendo mínimo obrigatório de 25%" | o do estatuto; omisso, metade do lucro ajustado | regras-societarias-acoes |
| "MEI até R$ 81 mil", "ME até R$ 900 mil" | MEI R$ 110 mil em 2027; ME R$ 360 mil | mei-e-simples |
| "Simples de 6,5% a 18%" [C:7.4] ou "~9% a ~25%" [C:Hangout 10] | nominais por anexo, de 4% a 33% | mei-e-simples |
| "Declaração até o fim de abril" | 2026: até 29/05 | irpf-tabela-e-declaracao |
| "MEI e seguro-desemprego sem regra" | Lei 7.998, art. 3º, § 4º | mei-e-simples |
| "Escolho a tabela da previdência na contratação" | até o primeiro resgate ou benefício | previdencia-e-saude |
| "Res. 5.238 reforçou o FGC" | revogada antes de vigorar; vale a 5.295 | fgc-e-protecao |

## Perguntas antes de aplicar uma regra

- **Quando** o investimento foi feito (emissão e integralização) ou o contrato assinado?
- **Onde** está o ativo: Brasil ou exterior; custódia própria ou corretora?
- **Qual o ano-calendário** do fato: 2026 ou 2027?
- A pessoa é **PF residente**? Há PJ envolvida (MEI, Simples, Presumido)?
- Qual o **valor** envolvido em relação aos limites (R$ 20 mil, R$ 35 mil, R$ 50 mil/mês, R$ 250 mil,
  R$ 600 mil)?
- O banco ou emissor pertence a qual **conglomerado**?
- A pessoa já fez **opção irretratável** (tabela de previdência) ou tem processo judicial em curso?
- O número que ela trouxe veio de **qual fonte e de quando**?

## Guardrails

- Conteúdo educacional, não recomendação individual de investimento nos termos da CVM. Nunca
  apresente ticker, fundo, emissor ou banco como ordem de compra; exemplos são ilustrativos.
- Dados da família (rendas, saldos, dívidas, CPF) nunca vão para repositório, issue, gist ou PR.
  Peça em runtime e sugira guardá-los fora de git público (ex.: `~/financas/`, privado).
- Encaminhe a **contador** apuração complexa, escolha de regime de empresa, pró-labore x lucro e
  exterior com tratado; a **advogado ou Defensoria** execução, penhora, superendividamento judicial,
  prescrição no caso concreto e sucessão; a **planejador CFP** planos que dependam de várias regras.
- Atualizar esta skill não autoriza push, PR ou publicação: isso exige autorização explícita do
  usuário.

## Índice das references

- [references/protocolo-de-reverificacao.md](references/protocolo-de-reverificacao.md) — abra **antes
  de reverificar ou atualizar** qualquer número: legenda de status, fontes e armadilhas de acesso,
  modelo de item, propagação, calendário de vencimentos, glossário de siglas.
- [references/tributacao-investimentos.md](references/tributacao-investimentos.md) — quando a pergunta
  é **quanto de IR ou IOF** incide sobre renda fixa, LCI/LCA, ações, FII, fundos, JCP, dividendos, ETF,
  exterior, cripto ou poupança.
- [references/irpf-tabela-e-declaracao.md](references/irpf-tabela-e-declaracao.md) — para **tabela
  mensal e anual, redutor de R$ 5 mil, deduções, obrigatoriedade e prazo** da declaração.
- [references/credito-e-dividas.md](references/credito-e-dividas.md) — para **teto de juros,
  portabilidade, consignado, superendividamento, Desenrola, prescrição e negativação**.
- [references/fgc-e-protecao.md](references/fgc-e-protecao.md) — para **limite e cobertura do FGC,
  banco liquidado, impenhorabilidade da reserva e bem de família**.
- [references/tesouro-e-renda-fixa.md](references/tesouro-e-renda-fixa.md) — para **custódia,
  títulos disponíveis, Tesouro Reserva, liquidez, cupons, poupança e prazo mínimo de LCI/LCA**.
- [references/previdencia-e-saude.md](references/previdencia-e-saude.md) — para **PGBL, VGBL,
  tabelas, portabilidade, IOF de VGBL, ITCMD, reajuste ANS e invalidez do INSS**.
- [references/mei-e-simples.md](references/mei-e-simples.md) — para **limites e alíquotas de MEI,
  Simples, Presumido, INSS do sócio e transição CBS/IBS**.
- [references/indicadores.md](references/indicadores.md) — para **Selic, CDI, IPCA, TR, salário
  mínimo, calendário do Copom** e o comando `curl` das séries.
- [references/regras-societarias-acoes.md](references/regras-societarias-acoes.md) — para **dividendo
  obrigatório e tag along**.

Related: `ir-investimentos-pf` (apurar, DARF, declarar), `renda-fixa-brasil` (escolher título e
comparar líquido), `quitacao-dividas` (estratégia de quitação), `reserva-emergencia` (onde e quanto),
`independencia-financeira` (PGBL x VGBL no plano), `aumento-de-renda` (MEI e regime da PJ),
`protecao-familiar-seguros`, `golpes-e-ofertas-suspeitas`, `financas-diagnostico-familiar`.
