# Tributação de investimentos de pessoa física

Verificação de todos os itens: **2026-12-27**, salvo indicação. Status: CONFIRMADO (lido na
fonte primária), PARCIAL (núcleo primário, detalhe de imprensa), NÃO CONFIRMADO (não usar como
fato), CORRIGIDO (a afirmação que circulava estava errada; a regra certa segue). Os ids `Vnn`
remetem às verificações complementares do levantamento de 2026-12-27.

Como apurar, pagar DARF e declarar fica em `ir-investimentos-pf`; este arquivo só guarda a regra.

## Sumário

1. [Renda fixa: tabela regressiva](#1-renda-fixa-tabela-regressiva)
2. [LCI, LCA, CRI, CRA, LIG e afins: Lei 15.588/2026](#2-lci-lca-cri-cra-lig-e-afins-lei-155882026)
3. [Debêntures incentivadas e LCD](#3-debêntures-incentivadas-e-lcd)
4. [Ações: isenção de R$ 20 mil, swing e day trade](#4-ações-isenção-de-r-20-mil-swing-e-day-trade)
5. [FII e Fiagro](#5-fii-e-fiagro)
6. [Fundos: come-cotas](#6-fundos-come-cotas)
7. [JCP](#7-jcp)
8. [Dividendos e alta renda: Lei 15.270/2025](#8-dividendos-e-alta-renda-lei-152702025)
9. [ETFs](#9-etfs)
10. [Aplicações no exterior: Lei 14.754/2023](#10-aplicações-no-exterior-lei-147542023)
11. [Criptoativos](#11-criptoativos)
12. [Poupança](#12-poupança)
13. [IOF: resgate antes de 30 dias e remessa ao exterior](#13-iof-resgate-antes-de-30-dias-e-remessa-ao-exterior)
14. [Armadilhas de leitura](#14-armadilhas-de-leitura)

## 1. Renda fixa: tabela regressiva

- **Regra:** IRRF de 22,5% até 180 dias; 20% de 181 a 360; 17,5% de 361 a 720; 15% acima de 720
  dias. Vale para CDB, Tesouro, debêntures comuns e similares.
- **Norma:** Lei 11.033/2004, art. 1º. **Vigência:** aplicações desde 01/01/2005; sem mudança em 2026.
- **Fonte:** https://www.planalto.gov.br/ccivil_03/_ato2004-2006/2004/lei/l11033.htm
- **Status:** CONFIRMADO.
- **Reverificar:** art. 1º da Lei 11.033 no Planalto; procurar anotações "Vide" e "Redação dada".

## 2. LCI, LCA, CRI, CRA, LIG e afins: Lei 15.588/2026

- **Regra de estoque:** títulos emitidos **e** integralizados até 31/12/2026 seguem isentos para PF,
  inclusive revendidos no secundário (Lei 11.033, art. 3º, II e IV; Lei 15.588, art. 38). A mesma
  transição alcança CDA, WA, CDCA e Letra Hipotecária.
- **Regra nova:** emitidos **ou** integralizados a partir de 01/01/2027 pagam **IRRF de 5%** sobre o
  rendimento de PF em LCI, CRI, LCA, CRA e LIG (Lei 15.588, art. 36, I a IV).
  - Emitido em 2026 e integralizado em 2027 cai na regra nova: a exceção exige as duas condições.
  - **Conte dias úteis, não corridos.** No último dia útil do ano não há atendimento presencial e
    só se admitem operações entre instituições (Res. CMN 4.880/2020, art. 3º; não revogada em
    2026-12-27, API BCB p2=4880). Em 2026 o 31/12 cai numa quinta: na prática a janela da pessoa
    física fecha em **30/12/2026**, e o horário de corte é o da instituição. Se uma aplicação pelo
    app em 31/12 ainda liquida, **NÃO CONFIRMADO** — confirme com a instituição antes.
- **FII e Fiagro:** o que **o fundo** recebe desses títulos novos sofre IRRF definitivo de 5% (art. 36,
  parágrafo único). A isenção da distribuição ao cotista PF (Lei 11.033, art. 3º, III) não mudou.
- O art. 37 alterou os incisos II e IV do art. 3º da Lei 11.033 (LH, CDA, WA, CDCA).
- **Norma:** Lei 15.588, de 15/12/2026 (DOU 16/12/2026); sem vetos segundo a imprensa. A mesma lei
  cria a CIDE-Digital e eleva a CSLL dos bancos para 25%.
- **Vigência:** arts. 35 a 39 a partir de **01/01/2027** (art. 40, IV).
- **Contexto:** a MP 1.303/2025, que propunha 5% a partir de 2026, caducou em 08/10/2025.
- **Fonte:** https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2026/lei/l15588.htm
- **Status:** CONFIRMADO.
- **Reverificar:** Lei 15.588, arts. 36, 38 e 40; art. 3º compilado da Lei 11.033 ("Vide Lei 15.588").
- **Consequência prática:** a comparação "LCI 90% do CDI x CDB" muda de conta em 2027; o gross-up
  passa a usar 5% e não isenção. Prazo mínimo de LCI/LCA está em `tesouro-e-renda-fixa.md`.

## 3. Debêntures incentivadas e LCD

- **Debêntures incentivadas (infraestrutura):** alíquota **0% para PF** (Lei 12.431/2011, art. 2º, I);
  benefício limitado a emissões até 31/12/2030 (§ 1º). A Lei 15.588 não as menciona; a MP 1.303 só
  tocava PJ e caducou. CONFIRMADO.
- **LCD:** alíquota **0%** para PF residente (Lei 14.937/2024, art. 6º, I, "a") — tecnicamente
  alíquota zero, não isenção; vencimento mínimo de 12 meses (art. 2º, VI). A Lei 15.588 não a altera e
  a LCD fica fora da base do imposto mínimo da Lei 15.270. CONFIRMADO (V38).
- **Fontes:** https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2011/lei/l12431.htm;
  https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2024/lei/l14937.htm
- **Reverificar:** Lei 12.431, art. 2º; Lei 14.937, arts. 2º e 6º.

## 4. Ações: isenção de R$ 20 mil, swing e day trade

- **Isenção:** ganho líquido em ações à vista quando as **alienações do mês** somam até
  **R$ 20.000,00**; limite contado à parte para ações e para ouro ativo financeiro (Lei 11.033, art. 3º, I).
  - O limite é de **volume vendido**, não de lucro. Passou de R$ 20 mil no mês, o ganho do mês inteiro
    é tributado.
- **Alíquotas:** 15% em operações comuns; 20% em day trade (Lei 11.033, art. 2º).
- **IRRF "dedo-duro":** 0,005% sobre o valor das operações comuns (art. 2º, § 1º).
- **IRRF de day trade:** 1% sobre o resultado positivo (Lei 9.959/2000, art. 8º, não a Lei 11.033),
  compensável no imposto mensal (P&R IRPF 2026, pergunta 712). CONFIRMADO (V37).
- **Status:** CONFIRMADO; sem alteração em 2026.
- **Reverificar:** arts. 2º e 3º, I, da Lei 11.033; art. 8º da Lei 9.959
  (https://www.planalto.gov.br/ccivil_03/leis/l9959.htm).

## 5. FII e Fiagro

- **Rendimentos distribuídos isentos para PF** (Lei 11.033, art. 3º, III, redação da Lei 14.130/2021),
  desde que:
  - cotas negociadas só em bolsa ou balcão organizado;
  - fundo com **no mínimo 100 cotistas** (§ 1º, I, redação da Lei 14.754/2023);
  - o cotista PF tenha **menos de 10%** das cotas ou dos rendimentos;
  - o grupo de PFs ligadas tenha **menos de 30%**;
  - perdido o mínimo de cotistas, o fundo o recomponha em até 30 dias (§ 4º).
- **Ganho na venda de cotas:** **20%** (Lei 8.668/1993, art. 18, redação da Lei 9.779/1999). A Lei
  14.754 (art. 39, I) não alcança o FII. CONFIRMADO (V36). Não há isenção de R$ 20 mil para FII.
- **A partir de 2027:** IRRF definitivo de 5% sobre o que o fundo recebe de LCI, CRI, LCA etc. novos
  (seção 2) — reduz o rendimento de FIIs de papel, não a isenção do cotista.
- **Fontes:** Lei 11.033 (acima); https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2023/lei/l14754.htm;
  https://www.planalto.gov.br/ccivil_03/leis/l8668.htm
- **Reverificar:** art. 3º, III e §§ 1º a 4º, da Lei 11.033 compilada; Lei 8.668, art. 18.

## 6. Fundos: come-cotas

- **Regra:** IRRF periódico no último dia útil de **maio e novembro**, ou antes, na distribuição,
  amortização ou resgate.
- **Alíquotas:** 15% como regra geral; 20% para fundos de curto prazo (art. 6º da Lei 11.053), com
  complemento pela tabela regressiva no resgate.
- **Fora do come-cotas:** FIP, ETF (exceto de renda fixa) e FIDC que cumpram os requisitos pagam 15% só
  na distribuição, amortização ou resgate (arts. 18, 24 e 25). Fundos de ações: 15% só no resgate.
- **Norma:** Lei 14.754/2023, arts. 16 a 28. **Vigência:** desde 01/01/2024 (alcançou também fundos
  fechados).
- **Status:** CONFIRMADO. **Reverificar:** art. 17 da Lei 14.754 no Planalto.

## 7. JCP

- **Regra:** IRRF de **17,5%** (era 15%), na data do pagamento ou crédito.
- **Norma:** LC 224, de 26/12/2025, art. 8º, que alterou a Lei 9.249/1995, art. 9º, § 2º.
- **Vigência:** **01/01/2026**. O art. 8º não está entre os efeitos diferidos para abril/2026 do art. 14;
  vale a regra geral do art. 14, III. Uma fonte secundária fala em 01/04/2026 — a leitura do art. 14 dá
  01/01/2026.
- **Fonte:** https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp224.htm
- **Status:** CONFIRMADO. **Reverificar:** arts. 8º e 14 da LC 224.

## 8. Dividendos e alta renda: Lei 15.270/2025

- **Norma:** Lei 15.270, de 26/11/2025. **Vigência:** efeitos desde 01/01/2026; ajuste anual e imposto
  mínimo "a partir do exercício de 2027" (sobre o ano-calendário 2026).
- **Retenção mensal** (Lei 9.250, art. 6º-A): quando a **mesma PJ** paga à **mesma PF residente** mais de
  **R$ 50.000,00 no mês**, IRRF de **10% sobre o total** pago no mês, sem deduções; os pagamentos do mês
  se somam.
- **Exceção à retenção:** lucros apurados até o ano-calendário 2025, com distribuição aprovada até
  31/12/2025 e pagos nos termos originais do ato.
- **Imposto mínimo anual (IRPFM)** (Lei 9.250, art. 16-A):
  - alcança rendimentos totais acima de **R$ 600 mil/ano**;
  - alíquota = (REND/60.000) − 10, chegando a **10%** a partir de **R$ 1,2 milhão**;
  - abatem-se IRPF devido, retenções e o redutor do art. 16-B (quando carga PJ + PF passa da nominal);
  - **fora da base:** LCI, LCA, LIG, LCD, CRI, CRA, CDA, WA, CDCA, LH; CPR negociada no mercado;
    poupança; FII e Fiagro em bolsa com 100+ cotistas; fundos de infraestrutura (Lei 12.431, 85%+ em
    ativos elegíveis) e da Lei 11.478; indenizações; isentos e alíquota zero **exceto** ações e
    participações (dividendos entram); dividendos de lucros até 2025 aprovados até 31/12/2025.
- **Remessa de dividendos ao exterior:** IRRF de 10% (Lei 9.249, art. 10, § 4º), com exceções
  (governos com reciprocidade, fundos soberanos, previdência no exterior) e crédito opcional (art. 10-A).
- **Simples Nacional:** a Receita entende que a retenção de 10% se aplica a dividendos de empresa do
  Simples (P&R "Tributação de altas rendas", v2, dez/2025, questão 10). ADI 7.917: liminar indeferida em
  26/12/2025; AGU (04/11/2026) e PGR (23/11/2026) manifestaram-se; concluso ao relator em 23/11/2026;
  **mérito pendente**. IN definitiva ainda em minuta (nov/2026, NÃO CONFIRMADO). Ver `mei-e-simples.md`.
- **Fonte:** https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2025/lei/l15270.htm
- **Status:** CONFIRMADO.
- **Reverificar:** arts. 6º-A, 16-A e 16-B da Lei 9.250 compilada; P&R IRPF 2027 da Receita; aba
  "Andamentos" da ADI 7917 (https://portal.stf.jus.br/processos/detalhe.asp?incidente=7473716).

## 9. ETFs

- **ETF de ações (renda variável):** 15% sobre o ganho na venda em bolsa, 20% em day trade, apuração
  mensal, **sem** a isenção de R$ 20 mil (Lei 11.033, art. 2º; P&R IRPF 2026, pergunta 707).
- **ETF de renda fixa:** IRRF de 25% (prazo médio da carteira até 180 dias), 20% (181 a 720) e 15%
  (acima de 720) (Lei 13.043/2014, art. 2º; P&R 2026, pergunta 736).
- Os arts. 22 a 24 da Lei 14.754 tratam de enquadramento e de distribuição/resgate; não foram relidos.
- **Status:** CONFIRMADO (V35).
- **Fontes:** Lei 11.033 (acima); https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2014/lei/l13043.htm
- **Reverificar:** P&R IRPF do ano, seções "renda variável" e "fundos"; manual "Fundos de Investimento"
  da Receita.

## 10. Aplicações no exterior: Lei 14.754/2023

- **Regra:** rendimentos de aplicações financeiras no exterior vão em ficha própria da declaração anual;
  **15%** no ajuste anual, sem deduções, quando efetivamente percebidos (juros, resgate, alienação,
  vencimento).
- Perdas compensam ganhos do mesmo ano e de anos seguintes (art. 9º). Crédito do imposto pago lá fora
  quando há tratado ou reciprocidade (art. 4º).
- **Variação cambial isenta:** depósitos não remunerados no exterior; moeda em espécie até US$ 5.000/ano.
- Inclui "ativos virtuais, carteiras digitais ou contas-correntes com rendimentos" (art. 3º, § 1º, I) —
  CONFIRMADO (V45).
- **Vigência:** 01/01/2024 (art. 47). **Status:** CONFIRMADO.
- **Fonte:** https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2023/lei/l14754.htm
- **Reverificar:** arts. 2º a 9º da Lei 14.754.
- **Fora do escopo:** estate tax americano sobre ETF listado nos EUA, na B3 ou na Irlanda é lei
  estrangeira e não foi verificado; tratar em `investimento-exterior-etf` com ressalva.

## 11. Criptoativos

- **Status geral:** PARCIAL.
- **CORRIGIDO (V42):** a isenção para vendas de até **R$ 35 mil no mês** vale **só** para cripto
  custodiado ou negociado **no Brasil** (Lei 9.250, art. 22, II; IN SRF 84/2001). Acima disso, ganho de
  capital de 15% a 22,5%.
- **Cripto no exterior** (exchange estrangeira): aplicação no exterior pela Lei 14.754 — 15% no ajuste
  anual, "não há previsão legal de isenção" (P&R 2026, pergunta 653).
- **Autocustódia** (carteira própria): enquadramento **NÃO CONFIRMADO**.
- **DeCripto:** IN RFB 2.291, de 14/11/2025, em vigor desde 01/07/2026 (P&R 2026) — obrigação de
  reporte, alinhada ao CARF da OCDE, não cria tributo. CONFIRMADO (V43). Que ela revogou a IN 1.888/2019:
  **NÃO CONFIRMADO** (V44).
- A MP 1.303 (17,5% e fim da isenção) caducou.
- **Reverificar:** P&R IRPF do ano (pergunta sobre criptoativos); IN 2.291 em normas.receita.fazenda.gov.br.

## 12. Poupança

- Rendimento isento para PF (Lei 8.981/1995, art. 68, III; P&R 2026, pergunta 741). CONFIRMADO (V46).
- Fora da base do imposto mínimo da Lei 15.270. Regra de rendimento em `tesouro-e-renda-fixa.md`.
- **Fonte:** https://www.planalto.gov.br/ccivil_03/leis/l8981.htm

## 13. IOF: resgate antes de 30 dias e remessa ao exterior

- **IOF regressivo em resgate:** 1% ao dia sobre o valor do resgate, limitado ao rendimento, pela tabela
  do Anexo: 96% no 1º dia, 3% no 29º, zero a partir do 30º (Decreto 6.306/2007, art. 32). CONFIRMADO (V40).
- **IOF câmbio** (Decreto 6.306, art. 15-B, redação do Decreto 12.499/2025), CONFIRMADO quanto ao texto (V41):
  - transferência de disponibilidade de residente para o exterior: 3,5% (XXI);
  - transferência "com finalidade de investimento": 1,10% (XXI-A);
  - moeda em espécie e cartões: 3,5%;
  - residual: 0,38%.
  - **Ressalva:** o Planalto anota "Vide Decreto Legislativo 176/2025" e "Vide ADC 96"; a decisão do STF
    sobre quais efeitos prevalecem não foi lida. Antes de citar alíquota de câmbio, reverificar a ADC 96.
- **IOF em VGBL:** ver `previdencia-e-saude.md`.
- **Fonte:** https://www.planalto.gov.br/ccivil_03/_ato2007-2010/2007/decreto/d6306.htm
- **Reverificar:** Anexo e art. 15-B do Decreto 6.306 compilado; ADC 96 no portal do STF.

## 14. Armadilhas de leitura

- **"LCI/LCA é isenta"** sem data: verdade só para estoque emitido e integralizado até 31/12/2026.
  Material de 2018-2019 [C:Hangout 10] e muitos vídeos tratam a isenção como permanente.
- **Isenção de R$ 20 mil** é por volume vendido em ações à vista; não vale para FII, ETF, opções,
  day trade nem cripto.
- **R$ 35 mil de cripto** não vale para exchange estrangeira.
- **Dividendo isento** deixou de ser regra absoluta: retenção de 10% acima de R$ 50 mil/mês por fonte e
  imposto mínimo para renda acima de R$ 600 mil/ano.
- **JCP a 15%** está desatualizado desde 01/01/2026.
- **IOF de câmbio** depende de disputa judicial (ADC 96): não citar como definitivo.
