# Números de referência da renda fixa, com fonte e status

Todos os números regulatórios e de mercado abaixo foram **verificados em 2026-12-27** e são
voláteis: **reverificar via `regras-financeiras-vigentes-br`** antes de usar. Números do curso
são de 2018–2019. "Heurística" = convenção de uma fonte, não norma.

## Sumário

1. Tributação
2. FGC e emissores
3. Tesouro Direto
4. Mercado e poupança
5. Heurísticas de prazo, reserva e alocação
6. Custos e intermediários
7. Retorno esperado e históricos

## 1. Tributação

| Valor | Contexto | Fonte | Status |
|---|---|---|---|
| 22,5% / 20% / 17,5% / 15% | IR regressivo até 180 d / 181–360 / 361–720 / > 720, só sobre o rendimento | [S:FFKGBZc6G_A] [S:NInSiDEi_Y4] [S:xkBj0dGy92E] [C:Hangout 10] | Confere (Lei 11.033, art. 1º). Curso conta em meses; a lei em dias |
| Isenção PF em LCI/LCA/CRI/CRA/LIG | Emitidos **e** integralizados até 31/12/2026 | [S:tKMe-Fa_fcg] [S:3Z9m_b5NJUs] [C:Hangout 03] | Só para o estoque de 2026; curso trata como permanente: **desatualizado** |
| IRRF 5% em LCI/LCA/CRI/CRA/LIG | Emitidos ou integralizados desde 01/01/2027 | [S:pSIieqthQ2Q] | Confere (Lei 15.588/2026). "5% a partir de 2026" [A:6JK77rbLwHc] era a MP 1.303, caducada |
| 0% PF em debênture incentivada | Emissões até 31/12/2030 | [S:9uuwH4YUEZg] [S:cPw7F_IJze0] [S:2d8RUQPeDKg] [C:9.7] | Confere (Lei 12.431) |
| 0% PF em LCD; vencimento mínimo 12 meses | Letra de Crédito do Desenvolvimento | fatos | Confere (Lei 14.937/2024) |
| IOF 96% (1º dia) → 0% (30º dia) | Resgates curtos, limitado ao rendimento | [S:NInSiDEi_Y4] [S:piCLfWcA1JU] [C:Hangout 10] | **Confere** (Decreto 6.306, art. 32). "98%" [S:FFKGBZc6G_A] diverge da tabela |
| Come-cotas 15% / 20% em maio e novembro | Fundos de longo / curto prazo | [S:BG8-hYS8XzQ] | Confere (Lei 14.754) |
| ETF de RF: 25% / 20% / 15% pelo prazo médio | ≤ 180 d / 181–720 / > 720 | [S:9xBlNRecQ2U] (dizia "15% desde o 1º dia") | **Confere a regra por prazo médio** (Lei 13.043); a fala do vídeo diverge |
| 20% sobre ganho na venda de FII | Comparação fiscal | [S:Wd8166gz4Bk] | Confere (Lei 8.668, art. 18). FI-Infra isento na venda [S:xwoq0m66tb8]: **não confirmado** |
| Imposto mínimo: renda > R$ 600 mil/ano; 10% a partir de R$ 1,2 mi; 10% retido em dividendos > R$ 50 mil/mês por fonte | Alta renda; LCI/LCA/LIG/LCD/CRI/CRA/poupança fora da base | [S:pSIieqthQ2Q] | Confere (Lei 15.270/2025; 1º ajuste na declaração de 2027) |
| PGBL até 12% da renda tributável | Declaração completa | [S:4pWt49P4RtU] [S:pSIieqthQ2Q] [C:Hangout 03] | Confere (Lei 9.532, art. 11) |
| 15% (comum) / 20% (day trade) | IR em renda variável citado no curso | [C:Hangout 03] | Confere (Lei 11.033, art. 2º) |

## 2. FGC e emissores

| Valor | Contexto | Fonte | Status |
|---|---|---|---|
| R$ 250 mil por CPF por instituição **ou conglomerado**; R$ 1 milhão a cada 4 anos | Inclui rendimentos | [S:1i92Sn4fCg0] [S:gb01p_axVSs] [S:bx-sTOSteRA] [S:pVyWAtaWd88] [C:9.2] | Confere. "Por título/instituição" do curso: **desatualizado** |
| LIG fora do FGC; LCD, LCI, LCA, LC, LH dentro | Cobertura | fatos | **Corrigido** (LIG não coberta) |
| ~45 dias / 30–60 dias | Prazo para o FGC pagar | [S:7OROKjIO4fY] [S:dezLFSuiZaM] [S:sUF31PQQdfE] | No caso Master: ~2 meses (18/11/2025 → 17/01/2026) |
| Liquidação do Master em 11/11/2025 | Data citada | [A:gt76tbspLXo] | **Diverge**: oficial 18/11/2025 |
| ~R$ 41–50 bi em CDBs do Master | Exposição | [S:gb01p_axVSs] [A:gt76tbspLXo] | Estimativa do FGC: ~R$ 40,6 bi para ~800 mil credores |
| 110%–120% do CDI | Teto "saudável" de captação | [S:dezLFSuiZaM] [A:gt76tbspLXo] | Heurística; Master captava a 130%–150%; curso exibia 106%–115% em 2019 |
| Basileia mínimo ~11%–12%; imobilização ≤ 50% | Saúde bancária | [S:dlkqTvoUBLs] | Não reverificado; depende dos adicionais de capital |
| Dívida líquida/EBITDA > 3x | Alavancagem alta, conforme setor | [A:6JK77rbLwHc] | Heurística de mercado |

## 3. Tesouro Direto

| Valor | Contexto | Fonte | Status |
|---|---|---|---|
| 0,20% a.a.; Selic isento até R$ 10 mil | Custódia B3 | [S:FFKGBZc6G_A] [S:gb01p_axVSs] | Confere (B3) |
| 0,3% a.a. | Custódia citada no curso | [C:Hangout 07] | **Desatualizado** |
| ~0,5% a.a. | Taxa extra de bancos | [C:Hangout 04] | Não reverificado; regulamento permite taxa do agente pactuada e informada |
| Tesouro Selic ≈ Selic + 0,01% | Taxa de compra na gravação | [C:9.2] | Dado de 2019; hoje há ágio ou deságio variável |
| Renda+ sem custódia até 6 SM; Educa+ até 4 SM; 0,10% acima; 0% no vencimento | Custódia | [S:5PBRui9AHR0] | Confere. SM R$ 1.621 (2026), R$ 1.743 (2027) |
| Tesouro Reserva: R$ 1 mínimo, 24x7, R$ 500 mil/mês, sem marcação, só BB | Lançado em 11/05/2026 | [S:FFKGBZc6G_A] | **Confirmado** (Decreto 12.814/2026). Custódia, IR/IOF e vencimento "~10 anos": **não confirmados** |
| Sem mínimo desde 18/11/2024; limite R$ 2 mi/mês | Aplicação | [C:Hangout 12] (citava dezenas de reais) | **Corrigido** |
| D+0 antes das 13h; janela 9h30–5h | Liquidez | fatos | Confere; 24x7 só no Reserva |
| 240 / 60 parcelas mensais | Renda+ / Educa+ | [S:FFKGBZc6G_A] [S:5PBRui9AHR0] | Confere com o desenho oficial |
| Cupons fev/ago, mai/nov, jan/jul | Calendário semestral | [C:9.7] | Confere (seis meses retroativos ao vencimento) |
| IPCA + 8% | Taxa "excepcional" de 2026 | [A:EnRfg7tKHLQ] | Taxa de momento |
| IPCA + 7,72% (2016) → 5,23% (2018); NTN-B ~IPCA + 5% (2019) | Exemplos do curso | [C:Hangout 06] [C:9.7] [C:9.2] | Datados; só ilustram |

## 4. Mercado e poupança

| Valor | Contexto | Fonte | Status |
|---|---|---|---|
| Selic 13,75% / CDI 13,65% a.a. | Taxas correntes | [S:gb01p_axVSs] | Confere (Copom de 04/11/2026, mantida em 09/12/2026). Vídeos com 15%, 14,25%, 11,75%, 2% são de outros momentos; curso usa 6,5%: **desatualizado** |
| CDI ≈ Selic − 0,10 p.p. | Relação de mercado | [S:afL8cMpcI30] [S:TLmowvoBFvI] | Confere |
| IPCA 12 meses 4,82% | nov/2026 | [S:gb01p_axVSs] | Confere (SGS 13522) |
| ~6,45% real | CDI 13,65% com IR 15% e IPCA 4,82%, por divisão | cálculo com [C:Hangout 07] | Pontual; com IR 22,5%, ~5,5% |
| Poupança: TR + 0,5% a.m. com Selic > 8,5%; senão 70% da Selic + TR | Depósitos desde 05/2012 | [S:piCLfWcA1JU] | Confere; 0,6694% no aniversário de 23/12/2026 |
| Poupança impenhorável até 40 SM | Com exceções; STJ Tema 1.285 estende a outras reservas | [S:7OROKjIO4fY] [S:piCLfWcA1JU] [S:umeZqmTh0c8] | **Confirmado** (CPC, art. 833, X) |
| ~411% a.a. | Rotativo do cartão em 2023 | [S:SpyWH9U15Ek] | Encargos com teto de 100% do valor original desde 2024 (Lei 14.690) |
| Prazo mínimo LCI 6 meses (36 com índice de preços); LCA 6 (12 com índice) | Res. CMN 5.215/2025 | fatos | **Corrigido**: "carência 30–90 dias" do curso [C:Bônus 9] [C:Hangout 10] não vale |

## 5. Heurísticas de prazo, reserva e alocação

| Valor | Contexto | Fonte | Status |
|---|---|---|---|
| 6 meses de custo fixo; 1 mês em poupança + 1 mês em espécie | Reserva | [S:tB5U_PCRCXk] | Heurística |
| 3 a 12 × despesa mensal | Reserva pela estabilidade da renda | [C:9.1] [C:Hangout 07] [C:Hangout 08] [C:Hangout 09] | Heurística |
| até 1 ano / 1–5 anos / > 5 anos | Fórmula 1-5-5+ | [C:9.1] [C:9.3] [C:Hangout 04] | Heurística; alguns hangouts usam limites mais largos |
| 15% da renda | "Pague-se primeiro" para o longo prazo | [C:9.3] [C:Bônus 9] [C:Hangout 04] | Heurística |
| 10%–15% mínimo; 20%–25% recomendável | Fatia de renda fixa com renda variável | [S:xkBj0dGy92E] | Heurística |
| −10% → +11,1%; −20% → +25%; −50% → +100%; −90% → ×10 | Alta para recuperar queda | [C:9.1] [C:Hangout 12] | Aritmética |
| ~20% das janelas de 5 anos com perda; 0% nas de 10 | Ibovespa 1996–2018 | [C:9.4] | Histórico; não garante o futuro |

## 6. Custos e intermediários

| Valor | Contexto | Fonte | Status |
|---|---|---|---|
| ~0,4% / 1% / 2,5% a.a. | Taxa de fundo pós adequada / cara / abusiva | [C:Hangout 13] | Heurística; multimercado 1,5%–2%, ações 2,5% [C:Hangout 12] |
| 1%–13,5% de comissão; 2%–5% sobre o aplicado | COE ao distribuidor | [C:9.1] [C:Hangout 02] [C:Hangout 12] | Não reverificado |
| ~2% a.a. | Assessor + corretora sobre patrimônio | [C:9.1] | Não reverificado |
| ~R$ 5 mil | Mínimo comum de CDB | [C:9.2] [C:Hangout 12] | Condição comercial do emissor |
| ~1,25% a.a. | Taxa de gestão do apresentador do curso na época | [C:9.6] | Conflito declarado |

## 7. Retorno esperado e históricos

| Valor | Contexto | Fonte | Status |
|---|---|---|---|
| ~8% real "teto plausível" | Projeção | [S:TLmowvoBFvI] [S:G4ddGHcKjFI] | Otimista; AUVP dá ~5% como média [A:EnRfg7tKHLQ]; planeje com 4%–6% |
| ~6% real líquido ≈ 0,5% a.m.; 6%–8% "realista" | Carteira diversificada com renda variável | [C:Hangout 03] [C:Hangout 05] [C:Hangout 10] | Meta, não média; 0,5% a.m. compõe 6,17% a.a. |
| > 6% excelente; 3%–6% satisfatório; < 3% ruim | Régua de rentabilidade real | [C:Hangout 03] | Heurística |
| 6,5% real líquido | Backtest 2006–2018 do curso | [C:9.7] [C:9.6] | Período de juro real alto; não extrapolar |
| R$ 16.911 × R$ 17.105 | R$ 10 mil por 5 anos, curto + reaplicação × longo | [S:NInSiDEi_Y4] | Ordem de grandeza do diferimento de IR |
