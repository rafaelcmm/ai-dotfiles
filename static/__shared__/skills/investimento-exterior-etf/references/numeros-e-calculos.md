# Números de referência (não tributários) e modelos de cálculo

Heurísticas e dados históricos das fontes sobre exterior, ETFs e cripto, cada um com status, e as contas que permitem refazê-los com os dados da família. Números de imposto e IOF estão em `tributacao-exterior-e-etf.md`. Selic, CDI e IPCA: verificado em 2026-12-27 — reverificar via `regras-financeiras-vigentes-br`.

## Sumário
- Legenda
- Tabela de números
- Modelos de cálculo
- Backtest do curso aplicado ao exterior

## Legenda

**Heurística** = regra de bolso da fonte. **Exemplo** = número da época da gravação, sem valor normativo. **Histórico** = dado de mercado citado pela fonte, não reverificado. **Cálculo** = aritmética reproduzível. **Desatualizado** = superado por dado atual.

## Tabela de números

| Valor | Contexto | Fonte | Status |
|---|---|---|---|
| ~R$ 100 mil antes de abrir conta no exterior; 20–30% de exposição fora | marco do canal | [S:AoRlBc4A0eg] [S:5I7slt4c1Yg] | Heurística (o autor diz que é psicológica) |
| Aportes de R$ 10–15 mil/mês como alternativa ao marco de R$ 100 mil | início no exterior | [S:umeZqmTh0c8] [S:bx-sTOSteRA] | Heurística |
| ETF de S&P 500 na B3 até ~R$ 2 milhões, depois remessa | gatilho do modelo de estratégia | [C:9.6] [C:Hangout 04] | Exemplo do curso, não regra |
| Ações EUA com 10% / 20% / ~33% nos modelos conservador / moderado / arrojado | peso da família | [C:9.6] [C:Hangout 03] | Modelos de clientes, não universais |
| 5% exterior no 1º ano com ~R$ 20 mil; 20% exterior aos ~40 anos; 20% na defensiva 4-4-2; 60% no caso da fazenda | alocações citadas | [S:AlT-HEsYo4Y] [S:iWH7kzcS3qQ] [A:IdTttKoVQj0] [A:k6TxWN4LuRc] | Exemplos |
| R$ 100 em remessa viram US$ 18–20 | custo fixo de remessa pequena | [S:AoRlBc4A0eg] | Exemplo de época; refaça com o câmbio do dia |
| Spread acima de R$ 0,10 por dólar é ruim | avaliar casa de câmbio | [S:5I7slt4c1Yg] | Heurística; depende do nível do dólar |
| Volatilidade: Ibovespa ~29% a.a.; 50% Ibovespa + 50% S&P em reais ~19%; média ponderada esperada 24–25% (1996–2017) | benefício da diversificação internacional | [C:9.4] | Histórico |
| ~40% do mercado brasileiro em mãos de estrangeiros | por que o dólar sobe quando a bolsa cai | [C:Hangout 04] | Histórico de época, não verificado |
| Brasil ~1–2% do mercado acionário mundial | risco-país | [S:tkI2XrbWL8E] | Histórico |
| Real desvalorizou ~32,5% num ano citado | risco de moeda | [S:51LGO_sCly8] | Histórico |
| S&P 500 com 39% em 10 empresas | concentração do índice | [S:5I7slt4c1Yg] | Histórico; varia |
| S&P 500 negativo em 26% das janelas de 1 ano, 5% das de 10 e 0% das de 20 | horizonte | [S:pVyWAtaWd88] | Histórico dos EUA; não transfira ao Ibovespa |
| Ibovespa: ~20% das janelas de 5 anos com perda e 0% das de 10 (1996–2018) | horizonte mínimo para renda variável | [C:9.4] | Histórico; 22 anos de um país não é garantia (Japão levou mais de 20 anos) [S:2hg1wcQ23dE] |
| ~9 em 10 fundos ativos perdem para o índice em 5–10 anos | passivo x ativo | [S:NIeb4gzkfvM] [A:_Z46rG4gHww] | Histórico citado |
| Investidor médio ~3% a.a. abaixo do S&P 500 (Dalbar, 1992–2012) | gap de comportamento | [S:imCBo_Vkvac] | Estudo citado |
| Temático: +153% em um ano, −67% dois anos depois | risco de ETF da moda | [S:NIeb4gzkfvM] | Exemplo |
| Tetos de taxa: ações 2,5%; multimercado 1,5–2%; RF 1%; pós ~0,4% a.a. | julgar fundos | [C:Hangout 12] [C:Hangout 13] | Heurística |
| Cripto: ~1% (até 3%) no curso; 5–10% e até 15% no canal | tamanho da fatia | [C:Hangout 07] [S:Ema76Q_wk0c] [S:EX2Bjz0ihQ8] | Opinativo |
| Selic de 6,5% e "6% real exige renda variável" | régua de retorno | [C:9.2] [C:Hangout 03] | Desatualizado: Selic 13,75%, CDI 13,65%, IPCA 12m 4,82% (dez/2026) |
| Investidor qualificado = R$ 1 milhão; BDR liberado ao varejo | acesso a BDR | [S:VBCLt7dsw8s] [S:ULnxWBEjCJ8] | Não verificado |

## Modelos de cálculo

**Custo efetivo da remessa** (comparar casas de câmbio e decidir ETF local x conta direta):
custo (%) = 1 − (dólares creditados × dólar comercial no momento) ÷ reais debitados.
Some a corretagem de compra lá fora. Compare com o custo de comprar o ETF equivalente na B3 (corretagem + spread da cota + diferença de taxa anual × anos de permanência).

**Ponto de virada da conta direta** (heurística de especialista, não das fontes):
custo fixo anual da conta (tarifas, tempo de declaração, eventual contador) ÷ valor no exterior. Quando essa fração fica pequena perto da diferença de taxa anual entre o ETF local e o ETF lá fora, e a família valoriza custódia fora, a conta direta passa a fazer sentido.

**Efeito da taxa** [S:NIeb4gzkfvM]:
valor final = capital × (1 + retorno − taxa)^anos. R$ 100 mil por 30 anos a 10%: ~R$ 1,70 mi com 0,10% de taxa; ~R$ 1,01 mi com 2%.

**Retorno real líquido** [C:Hangout 03]:
(1 + retorno nominal × (1 − IR) − taxas) ÷ (1 + inflação) − 1.
É a régua para comparar ETF de ações, conta no exterior e renda fixa tributada na mesma base. Exemplo com dados de dez/2026: CDI de 13,65%, IR de 15% e IPCA de 4,82% dão cerca de 6,5% real líquido; com 22,5% de IR, cerca de 5,5%. O prêmio esperado do exterior tem de ser medido contra esse patamar.

**Retorno em reais de um ativo em dólar:**
(1 + retorno em dólar) × (1 + variação do dólar em reais) − 1. A variação cambial pode somar ou subtrair; é a fonte da diversificação e também do risco.

**Volatilidade de uma carteira com correlação** [C:9.4]:
σ² = w₁²σ₁² + w₂²σ₂² + 2·w₁·w₂·ρ·σ₁·σ₂. Com correlação (ρ) baixa ou negativa entre bolsa local e dólar, a volatilidade fica abaixo da média ponderada. O curso chama de neutra a faixa de ρ entre −0,3 e +0,3 e lembra que a correlação muda com o tempo.

**Recuperação de queda** [C:Hangout 12]:
alta necessária = 1 ÷ (1 − queda) − 1. Queda de 10% pede 11,1%; 20% pede 25%; 50% pede 100%; 70% (cripto) pede 233%.

**Queda que zera a garantia em operação alavancada** [S:keC-y8PxqJ0]:
queda = garantia ÷ exposição. R$ 10 mil para R$ 250 mil: 4%.

**Gatilho relativo de rebalanceamento** [C:9.6]:
limite em pontos = peso-alvo × gatilho. Ações EUA com 20% e gatilho de 20%: rebalanceia abaixo de 16% ou acima de 24%. A regra completa de rebalanceamento está em `alocacao-de-carteira`.

## Backtest do curso aplicado ao exterior

- Na planilha de backtest do curso [C:9.6], a família ações EUA usa o S&P 500 convertido em reais pelo câmbio até existir o ETF local, e depois o próprio ETF. O retorno do mês da carteira é a soma de pesos × retornos (equivale a rebalancear todo mês sem custo).
- Cuidados: janela de 2006 a 2018, anterior à Selic de dois dígitos de 2022–2026; ignora corretagem, IR e comportamento, então o resultado real tende a ser pior; a carteira arrojada usa o índice próprio do autor para ações Brasil. Use para entender a lógica e refaça com dados atuais. O passo a passo completo do backtest está em `alocacao-de-carteira`.
