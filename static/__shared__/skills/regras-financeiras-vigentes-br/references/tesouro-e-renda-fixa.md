# Tesouro Direto, poupança e regras operacionais de renda fixa

Verificação: **2026-12-27**. Escolha de título por objetivo e comparação líquida ficam em
`renda-fixa-brasil`; IR de renda fixa em `tributacao-investimentos.md`.

## Sumário

1. [Taxa de custódia da B3](#1-taxa-de-custódia-da-b3)
2. [Títulos ofertados e vencimentos com preço](#2-títulos-ofertados-e-vencimentos-com-preço)
3. [Tesouro Reserva](#3-tesouro-reserva)
4. [Liquidez, recompra e janela de operação](#4-liquidez-recompra-e-janela-de-operação)
5. [Mínimo e máximo de aplicação](#5-mínimo-e-máximo-de-aplicação)
6. [Calendário de cupons](#6-calendário-de-cupons)
7. [Taxa do agente de custódia (banco ou corretora)](#7-taxa-do-agente-de-custódia-banco-ou-corretora)
8. [Poupança: regra de rendimento](#8-poupança-regra-de-rendimento)
9. [LCI e LCA: prazo mínimo de vencimento](#9-lci-e-lca-prazo-mínimo-de-vencimento)
10. [Fundos: divulgação da carteira](#10-fundos-divulgação-da-carteira)
11. [Afirmações antigas corrigidas](#11-afirmações-antigas-corrigidas)

## 1. Taxa de custódia da B3

- **0,20% a.a.** sobre o valor dos títulos, pro rata diária desde a liquidação (D+1); cobrada na venda
  antecipada, no vencimento ou no pagamento de cupom.
- **Isenções:**
  - Tesouro Selic: isento até R$ 10.000 por CPF; cobra só o excedente.
  - Educa+: 0% se levado ao vencimento; no resgate ou na renda, 0% até 4 salários mínimos e 0,10% no
    excedente.
  - Renda+: 0% se levado ao vencimento; no resgate ou na renda, 0% até 6 salários mínimos e 0,10% no
    excedente.
  - Tesouro Reserva: isenção até R$ 10 mil só na página educativa da B3, não na tabela oficial —
    **NÃO CONFIRMADO** (V64).
- A página não dá data de vigência; a redução de 0,25% para 0,20% foi em 01/01/2022 (imprensa).
- **Status:** CONFIRMADO.
- **Fonte:** https://b3.com.br/pt_br/produtos-e-servicos/tarifas/tarifas-de-tesouro-direto/
- **Reverificar:** B3 → Tarifas → Tesouro Direto. Faixas de Educa+ e Renda+ seguem o salário mínimo
  (R$ 1.743 a partir de 01/01/2027, ver `indicadores.md`).

## 2. Títulos ofertados e vencimentos com preço

- **Rol primário (B3):** Tesouro Selic, IPCA+, Prefixado, Educa+, Renda+ e, desde 2026, Tesouro Reserva.
- **Títulos com preço em 23/12/2026** no dataset oficial (CONFIRMADO, V67):
  - Tesouro Selic: 2027, 2028, 2029, 2031;
  - Prefixado: 2027 a 2032; Prefixado com juros semestrais: 2027 a 2037;
  - IPCA+: 2029 a 2050; IPCA+ com juros semestrais: 2030 a 2060;
  - IGPM+ com juros semestrais: 2031;
  - Educa+: 2030 a 2048; Renda+: 2049 a 2084.
  - O dataset não separa os títulos à venda dos que só aceitam resgate.
- **NÃO CONFIRMADO (V66):** "Tesouro Selic como opção única com prazo até 6 anos, revisão a cada 2 anos"
  no rol de 2026 (só snippet do blog oficial, 403).
- **Fonte:** https://www.tesourotransparente.gov.br — dataset "Preços e taxas dos títulos ofertados pelo
  Tesouro Direto" (PrecoTaxaTesouroDireto.csv).
- **Reverificar:** baixar o CSV e filtrar a data mais recente; tesourodireto.com.br → Títulos (no
  navegador; bloqueia robôs).
- **Status do item:** PARCIAL.

## 3. Tesouro Reserva

- **CONFIRMADO (V63):** lançado em **11/05/2026**; opera **24x7**; aplicação mínima de **R$ 1**; limite de
  **R$ 500 mil por mês**; sem marcação a mercado; no início só pelo app do BB, via Pix. As LFT-TD1 "serão
  colocadas e resgatadas ao par", rendendo pela Selic (Decreto 12.814/2026, art. 5º).
- **NÃO CONFIRMADO (V64):** isenção de custódia até R$ 10 mil, IR regressivo, IOF só nos primeiros 30
  dias, vencimento. Até reverificar, tratar como "regra provável segundo imprensa".
- **Fontes:** https://www.gov.br/fazenda/pt-br/assuntos/noticias/2026/maio/tesouro-nacional-b3-e-bb-lancam-tesouro-reserva-com-operacao-24h-nos-7-dias-da-semana;
  https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2026/decreto/D12814.htm
- **Reverificar:** Decreto 12.814, art. 5º; tesourodireto.com.br → Tesouro Reserva (no navegador); quais
  outras instituições já distribuem.

## 4. Liquidez, recompra e janela de operação

- "O Tesouro Nacional garante a recompra dos títulos, diariamente" (B3). Resgate em **D+0** para pedidos
  antes das 13h em dia útil e condições normais; depois, D+1. Vale para todos os títulos.
- Janela: das 9h30 de um dia até as 5h do seguinte; pedidos entre 18h e 5h, ou em fim de semana e
  feriado, usam o preço de abertura do dia útil seguinte.
- **CORRIGIDO (V62):** 24x7 confirmado só para o **Tesouro Reserva**; os ofícios B3 022 e 034/2026 que
  estenderiam o 24x7 aos demais não foram encontrados.
- Venda antes do vencimento recebe o preço de mercado (marcação a mercado), salvo Selic e Reserva, de
  variação pequena.
- **Status:** CONFIRMADO (V61).
- **Fontes:** https://www.gov.br/tesouronacional/pt-br/noticias/tesouro-direto-passa-a-ter-resgate-no-mesmo-dia;
  https://www.b3.com.br/pt_br/produtos-e-servicos/tesouro-direto/informacoes-tecnicas.htm

## 5. Mínimo e máximo de aplicação

- **CORRIGIDO (V65):** desde **18/11/2024** não há valor mínimo; a compra precisa ser múltipla do fator de
  divisibilidade do título (Regulamento, Portaria MF 650/2023). Limite de **R$ 2 milhões por mês**.
  Tesouro Reserva: mínimo de R$ 1 e máximo de R$ 500 mil/mês.
- A antiga regra "1% do título com piso de R$ 30" não vale mais. Atenção: a página de perguntas
  frequentes da B3 ainda mostra o mínimo antigo.
- **Fonte:** https://clientes.b3.com.br/w/tesouro-direto-tera-novos-limites-minimo-e-maximo-para-investimentos
  (aviso de 29/10/2024).

## 6. Calendário de cupons

- Datas de cupom contam-se seis meses para trás a partir do vencimento (STN, *Dívida Pública: a
  experiência brasileira*, parte 3, cap. 2).
- NTN-B com vencimento em 15/05 paga em maio e novembro; com vencimento em 15/08, em fevereiro e agosto.
  NTN-F vence em 01/01 e paga em janeiro e julho.
- A NTN-B 2026 **venceu em 15/08/2026** (último preço em 14/08/2026): carteiras-exemplo de material antigo
  que a usam precisam de outro título.
- "Ano ímpar/ano par" é padrão observado, não norma.
- **Status:** CONFIRMADO (V68).
- **Fontes:** https://thot-arquivos.tesouro.gov.br/comunicado/3308; CSV do Tesouro Transparente.

## 7. Taxa do agente de custódia (banco ou corretora)

- O Regulamento (Portaria MF 650/2023, item 106) só permite taxa do agente de custódia, pactuada
  livremente e informada antes. **Não há valor oficial.**
- A cifra "~0,5% a.a. cobrada por bancos" [C:Hangout 04] é dado de mercado de 2018-2019, fora do escopo
  normativo (V70). Conferir a tabela da instituição antes de comparar.

## 8. Poupança: regra de rendimento

- Depósitos desde 04/05/2012: Selic meta **acima de 8,5% a.a.** → TR + **0,5% ao mês**; Selic até 8,5% →
  TR + 70% da Selic meta, mensalizada. Depósitos até 03/05/2012: TR + 0,5% ao mês, sempre.
- Com a Selic em 13,75% (`indicadores.md`), vale TR + 0,5% a.m. (cerca de 0,67% no período de 23/12/2026).
- Isenta de IR para PF (`tributacao-investimentos.md`).
- **Norma:** Lei 8.177/1991, art. 12, redação da Lei 12.703/2012. **Status:** CONFIRMADO.
- **Fonte:** https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2012/lei/l12703.htm
- **Reverificar:** art. 12 da Lei 8.177 compilada; série SGS 195.

## 9. LCI e LCA: prazo mínimo de vencimento

- **CORRIGIDO (V39):** a "carência de 30, 60 ou 90 dias" [C:Hangout 10] não vale.
- **Regra atual:**
  - LCI: 6 meses em geral; 36 meses se atualizada mensalmente por índice de preços (Res. 4.410, art. 4º,
    redação das Res. CMN 5.119/2024 e 5.215/2025).
  - LCA: 6 meses em geral; 12 meses se atualizada por índice de preços (Res. CMN 5.006, art. 2º, redação
    da Res. 5.215/2025).
  - Antes da Res. 5.215, de 22/05/2025, o mínimo era 9 meses.
- LCD: vencimento mínimo de 12 meses (Lei 14.937, art. 2º, VI).
- Lembrete: LCI/LCA emitidas ou integralizadas desde 01/01/2027 pagam IRRF de 5%.
- **Fonte:** API BCB p2=5215 (também 5006, 5119, 5168; Res. 4410 com p1=Resolução).
- **Reverificar:** campo "Atualizacoes" das Res. 4.410 e 5.006.

## 10. Fundos: divulgação da carteira

- **CORRIGIDO (V56):** a ideia de que fundos podem esconder a carteira "por até 3 meses" está imprecisa.
- Carteira divulgada todo mês, em até 10 dias úteis (Res. CVM 175, Anexo I, art. 24, II). A identificação
  e a quantidade dos ativos podem ser omitidas por 30 dias improrrogáveis nas classes Renda Fixa Curto
  Prazo, Referenciada ou Simples (art. 22, § 4º, I); nos demais casos, por 90 dias após o fim do mês,
  prorrogáveis uma vez pela CVM até **180 dias** (art. 22, § 4º, II).
- **Fonte:** https://conteudo.cvm.gov.br/export/sites/cvm/legislacao/resolucoes/anexos/100/resol175consolid_Anexo01.pdf

## 11. Afirmações antigas corrigidas

| Afirmação antiga | Regra em 2026-12-27 |
|---|---|
| Custódia do Tesouro de 0,3% (ou 0,25%) | 0,20% a.a., Selic isento até R$ 10 mil |
| Mínimo de R$ 30 no Tesouro | Sem mínimo desde 18/11/2024; fator de divisibilidade |
| Tesouro Selic ≈ Selic + 0,01% | Spread atual não verificado; consultar o CSV |
| Todo o Tesouro opera 24x7 | Só o Tesouro Reserva |
| LCI/LCA com carência de 30-90 dias | 6, 12 ou 36 meses conforme tipo |
| LCI/LCA isentas para sempre | Só estoque até 31/12/2026; 5% depois |
| CDB mínimo de R$ 5 mil | Condição comercial do emissor, não norma |
| Selic de 6,5% (material 2018-2019) | 13,75% em dez/2026 |
