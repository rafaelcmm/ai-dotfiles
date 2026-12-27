# MEI, Simples Nacional, tributos da PJ e INSS do autônomo

Verificação: **2026-12-27**. Escolher regime, separar PF de PJ e precificar ficam em
`aumento-de-renda`; este arquivo só guarda limites e alíquotas. Regime tributário de empresa real
sempre passa por contador.

## Sumário

1. [MEI: teto de receita](#1-mei-teto-de-receita)
2. [MEI: DAS mensal](#2-mei-das-mensal)
3. [MEI: quem pode ser](#3-mei-quem-pode-ser)
4. [ME, EPP e teto do Simples](#4-me-epp-e-teto-do-simples)
5. [Alíquotas do Simples por anexo](#5-alíquotas-do-simples-por-anexo)
6. [Lucro Presumido](#6-lucro-presumido)
7. [IRPJ, CSLL, PIS/COFINS e ISS](#7-irpj-csll-piscofins-e-iss)
8. [INSS: patronal e pró-labore](#8-inss-patronal-e-pró-labore)
9. [Dividendos de empresa do Simples](#9-dividendos-de-empresa-do-simples)
10. [Reforma tributária: CBS/IBS](#10-reforma-tributária-cbsibs)
11. [MEI e seguro-desemprego](#11-mei-e-seguro-desemprego)
12. [Cálculos do material antigo que precisam ser refeitos](#12-cálculos-do-material-antigo-que-precisam-ser-refeitos)

## 1. MEI: teto de receita

- **CORRIGIDO (V20):** R$ 81.000 vale só para a receita de **2026**.
- **LC 238, de 21/10/2026:**
  - **R$ 110.000 em 2027** (art. 2º; R$ 9.166,67 por mês no ano de início);
  - **R$ 140.000 a partir de 2028** (nova redação do art. 18-A, § 1º, da LC 123; R$ 11.666,67 por mês no
    ano de início);
  - art. 18-C passa a permitir **até 2 empregados**.
- **Vigência:** LC 238, art. 10 — §§ 1º e 2º a partir de 01/01/2028; o resto a partir de 01/01/2027.
- **Fontes:** https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp238.htm;
  https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp123.htm
- **Reverificar:** LC 238, arts. 1º, 2º e 10.

### Excesso sobre o teto do MEI: CONFIRMADO (2026-12-27)
- **Regra:** quem passa do teto anual (§ 1º) tem de comunicar o desenquadramento até o **último dia
  útil do mês seguinte** ao do excesso. O efeito depende do tamanho do excesso:
  - **até 20% acima do teto:** desenquadramento a partir de 1º de janeiro do ano seguinte; no ano do
    excesso segue o DAS fixo, e a diferença sobre o excesso é paga "sem acréscimos, em parcela única"
    com a apuração de janeiro do ano seguinte (art. 18-A, § 10; na prática, DAS de excesso gerado na
    DASN-SIMEI);
  - **mais de 20% acima do teto:** desenquadramento **retroativo a 1º de janeiro** do ano do excesso
    (ou à abertura, no ano de início); a partir daí os tributos são os da regra geral do Simples sobre
    o ano todo (§ 9º); se o DAS já pago como MEI é abatido, **NÃO CONFIRMADO**. A DASN-SIMEI desse ano não é aceita com
    receita acima de 20% do limite.
  - Sem comunicação, o desenquadramento é feito de ofício (§ 8º).
- **Gatilho para as outras skills:** receita do ano > teto × 1,2 → avise que há provável débito
  retroativo do Simples desde janeiro e recomende não comprometer o caixa (nem formar reserva com ele)
  antes de o contador estimar o passivo.
- **Norma:** LC 123, art. 18-A, §§ 7º, III, "a" e "b", 8º, 9º e 10.
- **Vigência:** texto compilado sem nota de alteração nesses dispositivos; o teto em si muda pela LC 238
  (acima), a regra de excesso não.
- **Fontes:** https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp123.htm; Manual da DASN-SIMEI, itens
  4.7 e 4.8: https://www8.receita.fazenda.gov.br/SimplesNacional/Arquivos/manual/Manual_DASN-SIMEI.pdf
- **Status:** CONFIRMADO (2026-12-27).
- **Reverificar:** LC 123 compilada → buscar "quando o MEI exceder, no ano-calendário"; manual da
  DASN-SIMEI, item 4.8 "Comunicação de Desenquadramento do Simei".

## 2. MEI: DAS mensal

- 5% do salário mínimo (INSS) + R$ 1 de ICMS e/ou R$ 5 de ISS (LC 123, art. 18-A, § 3º, V).
- **2026:** INSS R$ 81,05; total R$ 82,05 (comércio/indústria), R$ 86,05 (serviços), R$ 87,05 (ambos).
  Transportador autônomo de cargas: 12% (R$ 194,52).
- **2027:** com o mínimo de R$ 1.743, o INSS daria **R$ 87,15** — cálculo; aviso oficial ainda não saiu.
- **Status:** CONFIRMADO (V21) para 2026.
- **Fonte:** https://www8.receita.fazenda.gov.br/simplesnacional/Noticias/NoticiaCompleta.aspx?id=c3b2044c-ff97-432a-b33c-ecf2a3df6dc3
- **Reverificar:** aviso "MEI: valores devidos em 2027" no portal do Simples Nacional.

### DASN-SIMEI: prazo e multa: CONFIRMADO (2026-12-27)
- **Regra:** declaração normal até o **último dia de maio** do ano seguinte. Na extinção do CNPJ,
  declaração de situação especial até o último dia de junho (extinção no 1º quadrimestre) ou do mês
  seguinte à extinção (demais casos). Quem foi desenquadrado e manteve o CNPJ entrega a normal.
- **Multa por atraso (MAED):** 2% ao mês-calendário de atraso sobre os tributos declarados (DAS do ano
  e DAS de excesso), limitada a 20%; redução de 50% na entrega espontânea; mínimo de R$ 50.
- **Norma:** Res. CGSN 140/2018, art. 109 (citada pela Receita; texto do artigo não lido — o portal
  normas.receita.fazenda.gov.br não carregou em 2026-12-27).
- **Fonte:** Manual da DASN-SIMEI, itens 2.2 e 4.9:
  https://www8.receita.fazenda.gov.br/SimplesNacional/Arquivos/manual/Manual_DASN-SIMEI.pdf
- **Status:** CONFIRMADO (2026-12-27) pelo manual da Receita; o número do artigo vem de índice
  secundário.
- **Reverificar:** manual acima, item 2.2 "Prazo de Entrega"; Res. CGSN 140 consolidada, art. 109.

### Benefício do INSS pelo DAS: CONFIRMADO (2026-12-27)
- **Regra:** o MEI contribui com 5% do salário mínimo, "no caso de opção pela exclusão do direito ao
  benefício de aposentadoria por tempo de contribuição" (Lei 8.212, art. 21, § 2º, II, "a"); os
  benefícios ficam no valor de 1 salário mínimo. Leitura do texto: só a aposentadoria por tempo
  fica excluída, então a aposentadoria programada (por idade) continua acessível. Para contar esse tempo para aposentadoria por tempo de
  contribuição ou contagem recíproca, o segurado complementa a diferença entre 5% e **20%** sobre o
  salário mínimo da competência, com juros de mora (§ 3º).
- **Depois da EC 103/2019:** a aposentadoria programada do RGPS passou a exigir idade (65 anos homem,
  62 mulher) mais tempo mínimo de contribuição (CF, art. 201, § 7º, I); a aposentadoria por tempo de
  contribuição sobrevive só nas regras de transição para quem já era filiado na entrada em vigor da
  EC (arts. 15 a 17 e 20). Para MEI filiado depois, o complemento do § 3º serve à contagem recíproca
  e às transições, não a uma aposentadoria por tempo que não existe mais.
- **Benefício acima do mínimo:** exige contribuir sobre valor maior fora do DAS (contribuinte
  individual); alíquota e base desse caso **NÃO CONFIRMADAS** aqui.
- **Norma:** Lei 8.212, art. 21, §§ 2º e 3º (redação da Lei 12.470/2011); EC 103/2019.
- **Fontes:** https://www.planalto.gov.br/ccivil_03/leis/l8212cons.htm;
  https://www.planalto.gov.br/ccivil_03/constituicao/emendas/emc/emc103.htm
- **Reverificar:** Lei 8.212 compilada, art. 21; CF, art. 201, § 7º, compilada.

## 3. MEI: quem pode ser

- Não pode ser MEI quem tem mais de um estabelecimento ou participa de outra empresa como titular, sócio
  ou administrador (LC 123, art. 18-A, § 4º, II e III) — daí o limite de um MEI por pessoa.
- **EIRELI não existe mais:** transformadas em sociedades limitadas unipessoais (Lei 14.195/2021, art. 41);
  art. 980-A do Código Civil revogado pela Lei 14.382/2022. CONFIRMADO (V22).
- **Fonte:** https://www.planalto.gov.br/ccivil_03/_ato2019-2022/2021/lei/l14195.htm

## 4. ME, EPP e teto do Simples

- **CORRIGIDO (V23):** ME vai até **R$ 360.000** de receita bruta anual (LC 123, art. 3º, I), não
  R$ 900 mil. A LC 238 não mudou esse limite.
- **EPP:** de R$ 360.000,01 a **R$ 4.800.000,00** (art. 3º, II, redação da LC 155/2016), desde 01/01/2018 —
  também o teto do Simples. CONFIRMADO (V24).

## 5. Alíquotas do Simples por anexo

- **CORRIGIDO (V25):** as faixas "6,5% a 18%" [C:7.4] e "~9% a ~25%" [C:Hangout 10] estão erradas e
  inconsistentes entre si.
- Alíquotas **nominais** da 1ª à 6ª faixa (LC 123, Anexos, redação da LC 155/2016):
  - Anexo I (comércio): 4% a 19%;
  - Anexo II (indústria): 4,5% a 30%;
  - Anexo III (serviços): 6% a 33%;
  - Anexo IV: 4,5% a 33%;
  - Anexo V: 15,5% a 30,5%.
- A alíquota **efetiva** é menor por causa da parcela a deduzir: efetiva = (RBT12 × nominal − parcela a
  deduzir) / RBT12.
- **Reverificar:** buscar "Valor a Deduzir" na LC 123 compilada.

## 6. Lucro Presumido

- Limite: receita "igual ou inferior a R$ 78.000.000,00" (Lei 9.718, art. 13).
- **Presunção do IRPJ** (Lei 9.249, art. 15): 8% regra; 1,6% revenda de combustíveis; 16% transporte que
  não seja de carga; 32% serviços em geral; 38,4% operações de crédito.
- **Presunção da CSLL** (art. 20): 12% regra; 32% serviços; 38,4% crédito.
- **Acréscimo para receita acima de R$ 5 milhões:**
  - 2026: +10% nos percentuais, só sobre a parcela da receita que excede R$ 5.000.000 (LC 224, art. 4º,
    § 4º, VII, e § 5º);
  - **LC 239, de 24/11/2026, art. 4º:** o acréscimo sobe para **20%** — IRPJ a partir de 01/01/2027; CSLL a
    partir do 1º dia do 4º mês após a publicação (pela contagem, 01/03/2027).
- **Status:** CONFIRMADO (V26, V27).
- **Fontes:** https://www.planalto.gov.br/ccivil_03/leis/l9718compilada.htm;
  https://www.planalto.gov.br/ccivil_03/leis/l9249.htm;
  https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp224.htm;
  https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp239.htm
- **Reverificar:** Lei 9.249, arts. 15 e 20; LC 224, art. 4º, compilado; LC 239, art. 15.

## 7. IRPJ, CSLL, PIS/COFINS e ISS

- IRPJ 15% + adicional de 10% sobre lucro acima de R$ 20 mil/mês (Lei 9.249, art. 3º).
- CSLL 9% para as demais PJ (Lei 7.689, art. 3º, III).
- PIS cumulativo 0,65% (Lei 9.715, art. 8º, I) e COFINS cumulativa 3% (Lei 9.718, art. 8º).
- Não cumulativo: PIS 1,65% (Lei 10.637) e COFINS 7,6% (Lei 10.833).
- ISS de 2% a 5% (LC 116, arts. 8º-A e 8º, II).
- **PIS e COFINS se extinguem em 2027** (seção 10).
- **Status:** CONFIRMADO (V28).

## 8. INSS: patronal e pró-labore

- Empresa paga 20% sobre folha e sobre o que paga a contribuinte individual, pró-labore incluído (Lei
  8.212, art. 22, I e III).
- Sócio paga **11%**: alíquota de 20% (art. 21) menos a dedução do art. 30, § 4º (45% da contribuição da
  empresa, limitada a 9%). A empresa retém (Lei 10.666, art. 4º).
- Regras próprias do Simples **não verificadas** aqui.
- **Status:** CONFIRMADO (V29).
- **Fontes:** https://www.planalto.gov.br/ccivil_03/leis/l8212cons.htm;
  https://www.planalto.gov.br/ccivil_03/leis/2003/l10.666.htm

## 9. Dividendos de empresa do Simples

- A Receita entende que a retenção de 10% sobre dividendos acima de R$ 50 mil/mês se aplica também ao
  Simples: "a isenção prevista no art. 14 da LC 123/06 deixou de ser aplicada" (P&R "Tributação de altas
  rendas", v2, dez/2025, questão 10).
- **ADI 7.917** (CFOAB, rel. Nunes Marques): liminar indeferida em 26/12/2025; AGU em 04/11/2026, PGR em
  23/11/2026; concluso ao relator; **mérito pendente**.
- **NÃO CONFIRMADO:** IN definitiva (minuta em consulta pública em nov/2026) e soluções de consulta.
- **Status:** CONFIRMADO (V32) quanto à posição da Receita e ao andamento.
- **Consequência:** a escolha pró-labore x distribuição de lucro precisa ser refeita com contador.
- **Reverificar:** https://portal.stf.jus.br/processos/detalhe.asp?incidente=7473716 (aba "Andamentos").

## 10. Reforma tributária: CBS/IBS

- **2026:** teste com CBS de 0,9% e IBS de 0,1%, compensáveis com PIS/COFINS; o Simples não participa
  (ADCT, art. 125; LC 214, arts. 343, 346 e 348).
- **2027:** CBS e Imposto Seletivo passam a ser cobrados; PIS/COFINS extintos (ADCT, art. 126). Em 2027 e
  2028, IBS de 0,1% (art. 127).
- **2029 a 2032:** ICMS e ISS caem para 9/10, 8/10, 7/10 e 6/10 (art. 128). **2033:** extintos (art. 129).
- **Status:** CONFIRMADO (V31).
- **Fontes:** https://www.planalto.gov.br/ccivil_03/constituicao/emendas/emc/emc132.htm;
  https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp214.htm

## 11. MEI e seguro-desemprego

- **CORRIGIDO (V33):** há regra expressa. Requisito: não ter renda própria suficiente à manutenção da
  família (Lei 7.998, art. 3º, V). Pelo § 4º (LC 155/2016), o registro como MEI **não** comprova renda
  suficiente, salvo se demonstrado na DASN-SIMEI. Benefício negado: recurso administrativo online (gov.br).
- **Fontes:** https://www.planalto.gov.br/ccivil_03/leis/l7998.htm;
  https://www.gov.br/pt-br/temas/perguntas-frequentes-seguro-desemprego
- Aposentadoria por invalidez e volta ao trabalho: `previdencia-e-saude.md`, seção 8.

## 12. Cálculos do material antigo que precisam ser refeitos

- **Custo patronal CLT de ~R$ 3.700** e exemplo **CLT x PJ** (R$ 77,8 mil/ano com Simples de 9,30%) são
  cálculos de 2018-2019, fora do escopo normativo (V70). Refazer com: seção 5 (Simples), seção 8 (INSS),
  salário mínimo de `indicadores.md` e tabela e redutor de `irpf-tabela-e-declaracao.md`.
- **Mortalidade de empresas** (>60% em 5 anos ou 70-80% em 2 anos): fontes conflitantes, sem primária lida.
