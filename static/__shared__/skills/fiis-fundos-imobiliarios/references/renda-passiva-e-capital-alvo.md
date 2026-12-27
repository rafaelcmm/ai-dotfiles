# Renda passiva com FIIs e capital-alvo

Referência de profundidade da skill `fiis-fundos-imobiliarios`. Fontes: [S:id] Investidor Sardinha, [C:aula] curso Mestres do Capitalismo (2018–2019). O número de independência financeira da carteira inteira, a taxa de retirada e a fase de usufruto completa pertencem a `independencia-financeira`; aqui fica o cálculo da renda vinda de FIIs e o papel dos FIIs numa carteira rentista. Conteúdo educacional.

## Sumário
- [Princípios](#princípios)
- [Método: capital para uma renda-alvo em FIIs](#método-capital-para-uma-renda-alvo-em-fiis)
- [Qual taxa usar](#qual-taxa-usar)
- [FIIs na carteira rentista](#fiis-na-carteira-rentista)
- [Renda distribuída não é retorno real](#renda-distribuída-não-é-retorno-real)
- [FII x ações pagadoras na fase de renda](#fii-x-ações-pagadoras-na-fase-de-renda)
- [Contas de apoio](#contas-de-apoio)
- [Números de referência](#números-de-referência)
- [Erros comuns](#erros-comuns)

## Princípios

- **Planeje com taxa pessimista.** Uma surpresa positiva vira reinvestimento; uma premissa otimista que falha consome o principal de quem já parou de trabalhar [S:9HJOc-3bA-U] [S:7KnvaQlw92Y].
- A taxa tem de ser **real** (acima da inflação) e **líquida** de IR e taxas; suponha perda futura pior que a pior queda histórica [C:9.7] [C:9.6].
- A renda de FII cai em crises: os shoppings pararam de pagar em 2020 [S:9HJOc-3bA-U]. Defina a renda-alvo com folga acima do custo de vida real.
- O capital-alvo é uma meta de patrimônio, não uma garantia de renda.
- Na fase de construção, reinvista os rendimentos. O **efeito bola de neve** é o ponto em que os rendimentos do mês compram uma cota nova sem aporte [S:bHh-t34vJGQ].

## Método: capital para uma renda-alvo em FIIs

Fontes: [S:7KnvaQlw92Y], [S:9HJOc-3bA-U], [S:5hb2q3vb2Bk]; fórmula mensal da planilha de independência financeira [C:9.7].

1. **Definir a renda mensal** com folga acima do custo de vida real.
2. **Pela carteira (aproximação anual):** capital = renda mensal × 12 ÷ DY anual (decimal). Exemplo do canal: R$ 600 × 12 ÷ 0,09 = R$ 80 mil.
3. **Com saque mensal (forma correta):** usar a taxa mensal composta equivalente, não DY ÷ 12. Capital = renda mensal ÷ ((1 + taxa anual)^(1/12) − 1). A 9% a.a., a taxa mensal é cerca de 0,72% (não 0,75%) e o capital do exemplo sobe para cerca de R$ 83,2 mil.
4. **Pelo fundo:** número de cotas = renda desejada ÷ rendimento mensal por cota, arredondado para cima; capital = cotas × cotação. Repetir para vários fundos. No exemplo do canal, a mesma renda de R$ 4 mil exigia de cerca de R$ 307 mil a R$ 1,07 milhão conforme o fundo [S:5hb2q3vb2Bk]: a dispersão mostra por que não se projeta com um fundo só.
5. **Taxa de planejamento:** ver a seção seguinte. Nunca planejar com o yield de papel em juros altos (12% ou mais).
6. **Validar** numa calculadora de juros compostos, e repetir o cálculo com 1 ponto a menos de taxa para ver a folga [C:9.7].

## Qual taxa usar

| Premissa | Fonte | Capital para R$ 5 mil/mês |
|---|---|---|
| 8% a.a. real (DY de tijolo conservador) | [S:9HJOc-3bA-U] [S:7KnvaQlw92Y] | ≈ R$ 777 mil |
| 6,5% a.a. real líquido (backtest do curso) | [C:9.7] | ≈ R$ 950 mil |
| 6% a.a. real líquido (≈ 0,5% a.m.) | [C:9.7] [C:Hangout 05] | ≈ R$ 1,03 milhão |

Cálculo reproduzível: renda ÷ ((1 + taxa)^(1/12) − 1). Regra de bolso do curso: 0,5% ao mês (≈ 6,17% a.a.), logo R$ 10 mil/mês pedem R$ 2 milhões e R$ 20 mil pedem R$ 4 milhões [C:Hangout 05] [C:Hangout 06].

**Leitura de especialista.** O DY de tijolo é quase todo distribuído e o aluguel é reajustado por índice de inflação, por isso tratá-lo como taxa "real" parece natural. Mas a cota de longo prazo andou abaixo da inflação: parte do DY compensa uma erosão real do patrimônio. Usar 8% real é otimista para quem quer preservar o principal corrigido; a régua do canal subestima o capital em cerca de 20% frente à do curso. Na dúvida, planeje com a taxa menor e trate o excedente como reinvestimento.

**Juro atual.** Com Selic meta de 13,75% e CDI de 13,65% (dez/2026) e IPCA de 4,82% em 12 meses (nov/2026; verificado em 2026-12-27 — reverificar via `regras-financeiras-vigentes-br`), as cotas de FII estão descontadas e os yields correntes, altos. Isso é retrato do ciclo, não premissa de 30 anos. A régua do curso de que "6% real líquido exige renda variável" [C:Hangout 03] está desatualizada no juro atual: o pós-fixado longo chega perto de 6,5% real líquido com IR de 15% (cerca de 5,5% com 22,5%), cálculo com os dados de dez/2026. O prêmio do FII tem de ser medido contra esse patamar, e o planejamento não deve supor que o juro real atual dure décadas.

Régua do curso para classificar o retorno real líquido da carteira: abaixo de 3% ruim, de 3% a 6% satisfatório, acima de 6% excelente; a maioria fica em 3–4% [C:Hangout 03].

## FIIs na carteira rentista

Resumo do que toca FIIs no método do curso [C:9.7] [C:Hangout 06] [C:Hangout 12]; o procedimento completo está em `independencia-financeira`.

- Atingida a meta, a carteira é convertida família por família para ativos que distribuem caixa: prefixado e IPCA+ com juros semestrais, ações pagadoras e FIIs.
- **FIIs:** quase todos pagam todo mês; com cerca de 15 fundos, a vacância ou a revisional de um não derruba a renda.
- **Escalonar cupons:** combinar títulos com pagamento em meses diferentes; somados aos FIIs mensais, o fluxo fica quase mensal.
- O ETF local de S&P 500 reinveste e não distribui; nos hangouts, o curso sugere pôr FIIs no lugar dessa fatia [C:Hangout 12]. **Leitura de especialista:** a troca resolve o fluxo, mas devolve à carteira o risco-país justamente na aposentadoria. Mais robusto: manter uma fatia em dólar e vender cotas dela periodicamente, ou usar ativos em dólar que distribuem, aceitando fluxo trimestral (decisão de `investimento-exterior-etf`).
- Quem precisa de fluxo mensal antes da meta (ao largar o salário para empreender, por exemplo) pode converter a carteira em rentista por um tempo [C:9.7]. Exemplo pessoal do autor do curso: cerca de R$ 700–720/mês com cerca de 80% da carteira em 15 FIIs, o que só funcionava porque o custo de vida dele era mínimo (morava com os pais) [C:9.7].
- Calibrar renda fixa x FII pelo horizonte (legado para filhos alonga o horizonte), pelo conhecimento e pela tolerância a quedas. Não existe uma carteira única para viver de renda [C:Hangout 06].
- Exemplo do canal de carteira de usufruto, só a parte de renda variável: 40% ações com DY ≥ 4% na compra, 30% FIIs de tijolo, 20% REITs, 10% ETFs americanos de dividendos [S:C5Xl9UZSA-8]. Preferência pessoal, não recomendação.

## Renda distribuída não é retorno real

Viver só do que é distribuído não é o mesmo que viver do retorno real. Cupons de títulos nominais incluem a reposição da inflação, e o FII distribui quase todo o resultado sem reter para manter o imóvel atualizado. Consumir todo o caixa recebido pode corroer o principal real aos poucos. A regra que preserva o patrimônio é consumir só o retorno real; a carteira rentista apenas organiza o fluxo. Ano bom não vira aumento de padrão de vida: o excedente é reinvestido para preservar o poder de compra.

"FIIs são excelente classe para renda passiva" [C:9.7] vale para previsibilidade mensal, não para segurança de valor: a renda depende de vacância, revisionais e juro, e muda com a Lei 15.588/2026 para os fundos de papel.

## FII x ações pagadoras na fase de renda

(verificado em 2026-12-27 — reverificar via `regras-financeiras-vigentes-br`)
- Rendimento de FII segue isento para PF sob condições (ver `tributacao-de-fii.md`).
- Dividendos de ações: IRRF de 10% quando a mesma empresa paga mais de R$ 50 mil no mês à mesma PF (Lei 15.270/2025, desde 01/2026).
- Imposto mínimo para renda acima de R$ 600 mil/ano: FII com cotas em bolsa e 100 ou mais cotistas fica fora da base; dividendos de ações entram.
- Consequência: para rendas altas, a comparação FII x ações pagadoras mudou e merece simulação própria (`ir-investimentos-pf`). As aulas do curso sobre ações pagadoras são anteriores e tratam dividendos como isentos. Para a maioria das famílias, abaixo desses patamares, a diferença não pesa.

## Contas de apoio

- **Capital por renda mensal:** renda ÷ ((1 + taxa anual)^(1/12) − 1) [C:9.7].
- **Acumulação até a meta:** a cada mês, saldo = saldo anterior × (1 + taxa)^(1/12) + aporte, até cruzar a meta [C:9.7].
- **Distribuição:** saldo = saldo anterior × (1 + taxa)^(1/12) − retirada; se a retirada ≤ rendimento real, o patrimônio dura indefinidamente; se maior, comparar os anos até acabar com a expectativa de vida [C:9.7]. A planilha usa taxa constante, sem sequência de retornos ruins no começo.
- **Retorno real líquido** para comparar FII isento com renda fixa tributada na mesma base: (1 + retorno nominal × (1 − IR) − taxas) ÷ (1 + inflação) − 1 [C:Hangout 03].
- **Recuperação de queda:** alta necessária = 1 ÷ (1 − queda) − 1 (10% → 11,1%; 20% → 25%; 50% → 100%) [C:Hangout 12].

## Números de referência

| Valor | Fonte | Status |
|---|---|---|
| DY de tijolo de 7–9% a.a.; 8% real como premissa | [S:9HJOc-3bA-U] [S:7KnvaQlw92Y] [S:t3M9BNK_t1M] | exemplo; o autor recebeu 9,13% em 2025; otimista para preservar principal |
| 6–6,5% a.a. real líquido | [C:9.7] [C:Hangout 05] | heurística |
| ~15 FIIs para renda previsível | [C:9.7] | heurística |
| 7 a 10 FIIs com ~R$ 1 milhão para viver de renda | [S:bHh-t34vJGQ] | heurística do canal; menos diversificado que o curso |
| Selic 13,75% e CDI 13,65% (dez/2026), IPCA 12m 4,82% (nov/2026) | base regulatória, item 7 | verificado em 2026-12-27 — reverificar via `regras-financeiras-vigentes-br` |

## Erros comuns

- Dividir o yield anual por 12 ao planejar saques [S:7KnvaQlw92Y].
- Projetar o yield de papel de juros altos para a vida toda [S:9HJOc-3bA-U].
- Usar taxa nominal em vez de real líquida no capital-alvo [C:9.7].
- Projetar a renda com um único fundo [S:5hb2q3vb2Bk].
- Definir a renda-alvo sem folga, esquecendo que a renda de FII cai em crises [S:9HJOc-3bA-U].
- Consumir todo o rendimento distribuído e ver o principal real encolher.
