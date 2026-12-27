# Famílias de ativos e alocação-alvo

Unidades da alocação, prazo × classe, percentuais de referência e os dois procedimentos de
alocação (o "método burro" dos canais e a alocação por famílias do curso). Os percentuais são
exemplos das fontes, **nunca prescrição**; tickers não aparecem de propósito.

## Sumário

- [As seis famílias do curso](#as-seis-familias-do-curso)
- [Prazo define a classe: Fórmula 1-5-5+](#prazo-define-a-classe-formula-1-5-5)
- [Escada de diversificação por patrimônio (Sardinha)](#escada-de-diversificacao-por-patrimonio-sardinha)
- [Alocações de referência citadas](#alocacoes-de-referencia-citadas)
- [Procedimento A: método burro (canais)](#procedimento-a-metodo-burro-canais)
- [Procedimento B: alocação por famílias (curso)](#procedimento-b-alocacao-por-familias-curso)
- [Diversificação dentro de cada classe](#diversificacao-dentro-de-cada-classe)
- [Índice ou seleção de ações](#indice-ou-selecao-de-acoes)
- [Dimensionamento por risco no nível da carteira](#dimensionamento-por-risco-no-nivel-da-carteira)
- [Regras de composição](#regras-de-composicao)

## As seis famílias do curso

[C:9.2]

| Família | Comportamento | Proxy de backtest |
|---|---|---|
| RF **pós-fixada** (Selic, CDI) | Sobe um pouco todo dia; praticamente não cai de preço (o Tesouro Selic pode ter oscilação pequena por deságio) | IMA-S ou CDI |
| RF **prefixada** | Taxa conhecida na compra; oscila no caminho | IRF-M 1 e IRF-M 1+ |
| RF **inflação** (IPCA + taxa real) | Ainda mais volátil que o pré nos vencimentos longos | IMA-B 5 e IMA-B 5+ |
| **Ações Brasil** | Diretas, ETF ou fundo | Ibovespa (o curso usa também índice próprio — conflito de interesse) |
| **Ações EUA** | ETF de S&P 500 listado na B3; combina bolsa americana e dólar; no período estudado oscilou menos em reais que as ações BR | S&P 500 em reais |
| **FIIs** | Renda mensal; volatilidade menor que ações BR | IFIX |

- Separar a RF por indexador é vantagem real: pós, pré e inflação reagem diferente a juros e inflação.
- Ficam de fora no curso: cripto, ouro, commodities, opções e multimercados [C:Hangout 04] [C:Hangout 07] [C:Hangout 14]. Outras classificações existem (multimercado como classe) [C:9.2].
- Canais: RF, ações BR, FIIs, exterior, ouro e fatia de cripto [S:bx-sTOSteRA] [S:3LPe2gqVU-Y]; AUVP: All Weather adaptado com ouro e commodities [A:wTLgvDi-ObA].
- Leitura de especialista: as seis famílias bastam para a maioria das famílias; ouro pode entrar como sétima classe pequena, por ETF, para quem quer o seguro. Detalhe de produtos: renda-fixa-brasil, fiis-fundos-imobiliarios, investimento-exterior-etf.

## Prazo define a classe: Fórmula 1-5-5+

[C:9.1] [C:9.2] [C:Webinário] [C:Hangout 04] [C:Hangout 05] [C:Hangout 13]

| Prazo do objetivo | Classe admitida |
|---|---|
| Até 1 ano (inclui reserva) | Só pós-fixado com liquidez diária; não precisa diversificar entre ativos |
| 1 a 5 anos | Qualquer RF (pós, pré, inflação) com vencimento até a data, diversificada entre as três; nada de RV ou multimercado |
| Acima de 5 anos | Alocação estratégica de longo prazo, com RV se o perfil permitir |

Procedimento por objetivo (Método 13 do curso):
1. Listar objetivos com data e **equivalente financeiro** (custo de conquistar, não de manter); valor aproximado basta, adiar por falta de precisão é erro [C:9.1] [C:Webinário].
2. Auditar cada objetivo contra o "porquê" do dinheiro e cortar os desalinhados [C:9.1].
3. Aplicar a 1-5-5+ e montar a carteira de curto/médio prazo por linhas (planilha em `backtest-e-estrategia-escrita.md`) [C:9.3].
4. Separar fisicamente: reserva de preferência no banco; curto/médio prazo na corretora; longo prazo em outra conta [C:9.3].
5. Priorizar: ideal 15% da renda ao longo prazo e o resto aos objetivos próximos; não encadear um objetivo de médio prazo atrás do outro e adiar a independência indefinidamente [C:Hangout 04] [C:Hangout 09].
6. Objetivo mudou de prazo → mudar a classe; volátil feito para objetivo de 1-4 anos → resgatar e realocar [C:9.6] [C:Hangout 13].
7. Dinheiro sem objetivo não deve existir: para consumo, crie o objetivo antes; para investir, sem caixa "para oportunidades" [C:Hangout 14].

**Corte de prazo para RV — divergência:** Sardinha ~10 anos [S:rJ1Njsa2GrA]; AUVP: abaixo de 5 anos, CDI líquido em vez de IPCA+ longo, que pode estar negativo na marcação [A:IdTttKoVQj0]; curso 5 anos (num hangout, longo = 10+) [C:Hangout 06]. Leitura: 5 anos é o mínimo, 10 é o mais robusto (20% das janelas de 5 anos do Ibovespa 1996-2018 tiveram perda, nenhuma de 10 [C:9.4]; Japão mostra que até 10 podem não bastar). Para objetivo com data entre 5 e 10 anos, reduzir RV à medida que a data se aproxima.

## Escada de diversificação por patrimônio (Sardinha)

Faixas do autor, que mudaram ao longo do tempo (use a recente) [S:3LPe2gqVU-Y] [S:AlT-HEsYo4Y] [S:88QEmi6tEgI] [S:4edG0uatgtg] [S:umeZqmTh0c8] [S:bx-sTOSteRA]:

| Patrimônio investido (sem reserva) | O que acrescentar |
|---|---|
| Até ~R$ 5 mil ou quem nunca investiu | 100% RF (Tesouro Selic, CDB de banco sólido; LCI/LCA só para prazo ≥ 6 meses, e as novas a partir de 01/01/2027 pagam IRRF de 5%), comparando o líquido (verificado em 2026-12-27 — reverificar via regras-financeiras-vigentes-br) |
| ~R$ 10-20 mil | Começa a alocação: RF majoritária + ações de grandes empresas de setores diferentes; small caps só via ETF. 1º ano: 70% RF, 20% ações, 5% FII, 5% exterior [S:AlT-HEsYo4Y] |
| ~R$ 17-30 mil | FIIs passam a fazer sentido [S:4edG0uatgtg]; curso: R$ 30-40 mil para 15-20 FIIs, um por vez até lá [C:9.4] |
| ~R$ 100 mil (ou aportes de R$ 10-15 mil/mês) | Exterior, de preferência conta lá fora e ETFs amplos [S:umeZqmTh0c8] [S:l9BYth8_SJQ] |
| ~R$ 1 milhão | Ouro como seguro de capital [S:3LPe2gqVU-Y] |

O curso **não** usa escada por patrimônio para classes: as seis famílias entram desde o início
no longo prazo, via ETF e título público quando o valor é pequeno; mínimos de aplicação que
desequilibram os pesos se corrigem com os aportes [C:9.6] [C:Hangout 12]. Exterior desde o
início por ETF local; remessa só com patrimônio de milhões (o modelo cita R$ 2 milhões)
[C:9.2] [C:9.6] [C:Hangout 04]. Leitura: risco país e cambial existem desde o primeiro real;
o limiar de R$ 100 mil é heurística de comportamento, não técnica.

## Alocações de referência citadas

Exemplos, não prescrições.

| Situação | RF | Ações BR | FIIs | Exterior | Outros | Fonte |
|---|---|---|---|---|---|---|
| Iniciante, 1º ano, ~R$ 20 mil | 70% | 20% | 5% | 5% | — | [S:AlT-HEsYo4Y] |
| Moderado iniciante | 55% | 20% | 20% | — | 5% cripto | [S:bx-sTOSteRA] |
| ~40 anos | 50% (50% IPCA, 30% CDI, 20% pré) | 20% | 10% | 20% | — | [S:iWH7kzcS3qQ] |
| Depois dos 40 | ≥ 60% | — | — | — | — | [S:mXwwQxZ-9Qk] |
| Defensiva "4-4-2" | 40% | 40% RV (inclui FIIs) | — | 20% | — | [A:IdTttKoVQj0] |
| All Weather adaptado | 40-50% | 30-35% (global) | — | — | ≤15% commodities, ≤10% ouro | [A:wTLgvDi-ObA] |
| Patrimônio grande conservador (venda de fazenda) | 60% exterior (60/40 RF/RV) e 40% Brasil (60/40 RF/RV) | | | | sem cripto | [A:k6TxWN4LuRc] |
| Metas pessoais do autor | 20% | 30% | 20% | 20% | 10% cripto | [S:Ema76Q_wk0c] [S:4jwggQa8Zl0] |
| Curso conservador (30% RV) | 70% (30% inflação, metade até 5 anos e metade acima; 20% pré; 20% pós) | 10% | 10% | 10% EUA | — | [C:9.6] [C:Ramiro Responde 40] |
| Curso moderado (60% RV) | 40% (20% inflação, 10% pré, 10% pós) | 20% | 20% | 20% EUA | — | [C:9.6] [C:Ramiro Responde 40] |
| Curso arrojado (100% RV) | 0% | ~33,3% | ~33,3% | ~33,3% EUA | — | [C:9.6] |
| Esqueleto conservador dos hangouts | ~70% (pós, pré, inflação iguais ou leve peso em inflação) | 10% | 10% | 10% | — | [C:Hangout 03] |
| Aluno entre conservador e moderado | 60% | 15% | 10% | 15% | — | [C:Hangout 03] |
| Exemplo do webinário | 60% (20/20/20 inflação/pós/pré) | 15% | 10% | 15% | — | [C:Webinário] |

- Dose pelo aporte: 20-30% do aporte em bolsa no conservador, 70-80% no agressivo (teto) [S:2hg1wcQ23dE].
- Fala solta de hangout: "moderado no máximo 5-10% em ações" [C:Hangout 10] contradiz os próprios modelos do curso; trate como resposta pontual.
- Modelo arrojado de 100% RV: só defensável com reserva separada, horizonte de décadas e disciplina testada; contraria a regra do próprio curso de manter sempre uma fatia em pós-fixado [C:Hangout 12].
- Leitura de especialista: o **processo** do curso (propor → testar a queda → confrontar com a tolerância) é mais robusto que qualquer tabela fixa.

## Procedimento A: método burro (canais)

[S:bx-sTOSteRA] [S:kHuvC-gYTPw] [S:Ema76Q_wk0c] [S:90bErmJaCmE] [S:s0EZU0lyUzQ] [A:7Jrmzp0EgRw] [A:wTLgvDi-ObA]

1. Percentuais-alvo por classe (RF por indexador, ações BR, FIIs, internacional, opcional ouro e cripto).
2. Tese da carteira: premissas macro coerentes, idade, setor em que trabalha, objetivos, correlação [S:W8plUats8Y0].
3. Critérios eliminatórios e nota por ativo definidos antes de olhar empresas (skill acoes-analise-fundamentalista).
4. A cada aporte: calcular o desvio de cada classe, mandar o dinheiro novo às abaixo da meta, não comprar o que está acima mesmo subindo [S:Ema76Q_wk0c]. Dividendos são aporte e seguem a mesma regra [S:GeqOwUY62c8] [S:TwRAAe25qcA]. RF sem liquidez: cada aporte compra um título novo à taxa do dia; se o mínimo do CDB passa do aporte, acumular num pós líquido ou usar título público [C:Hangout 12].
5. Na acumulação, não vender para rebalancear (detalhe e variantes em `rebalanceamento.md`).
6. Revisar as notas a cada trimestre ou semestre, no mínimo anual [S:VxuojjbQef8] [S:90bErmJaCmE].
7. Mudança de fase: sem aportes, rebalancear por venda [A:7Jrmzp0EgRw] [S:iWH7kzcS3qQ].

**Saída:** planilha de metas que decide sozinha para onde vai cada aporte.

## Procedimento B: alocação por famílias (curso)

[C:9.2] [C:9.3] [C:9.4] [C:9.6] [C:Ramiro Responde 40] [C:Hangout 03] [C:Hangout 05]

Preferir para o bloco de longo prazo de quem quer carteira simples, auditável e de pouco tempo
(30-45 min/mês [C:Hangout 06]). Preferir o A com nota por ativo quando o investidor quer
selecionar ações com critério qualitativo próprio.

Entrada: reserva completa, curto/médio prazo separados pela 1-5-5+, ficha de tolerância.

1. Usar as seis famílias.
2. Propor alocação com pelo menos 3 famílias; quem já tem imóveis ou exterior pode dispensar FIIs ou ações EUA [C:9.4] [C:9.6].
3. Testar no backtest com as proxies.
4. Ler risco, não promessa de retorno (maior queda, volatilidade, pior mês, % de meses positivos, stress test, Sharpe).
5. Confrontar com a tolerância, supondo queda **pior** que a histórica; se não aguentaria, aumentar famílias menos voláteis e testar de novo.
6. Escrever "minha estratégia": % por família, critério de ativos e liquidez por família, achados do backtest, regra de rebalanceamento.
7. Montar pela corretora; a carteira converge ao desenho com os aportes.
8. Fechamentos periódicos; cada aporte à família mais abaixo do alvo [C:Hangout 12].
9. Não mudar a alocação, salvo necessidade de curto prazo ou queda real de tolerância perto da independência [C:9.6] [C:Hangout 14].

Passos 3-6 em detalhe: `backtest-e-estrategia-escrita.md`.

## Diversificação dentro de cada classe

[C:9.4] [C:Hangout 09] [C:Hangout 13] [S:88QEmi6tEgI] [S:4edG0uatgtg] [S:51LGO_sCly8] [S:4jwggQa8Zl0]

- **Ações BR:** curso — mínimo 10, 15 adequado, 20-25 ótimo (hangouts: piso 15); com pouco capital, ETF amplo. Sardinha — ~6 até R$ 10 mil, 10-13 com R$ 40 mil, 15-20 a partir de R$ 100 mil. Teto prático: quantas empresas você consegue acompanhar; 20-30 eliminam quase todo o risco diversificável (Fisher e Lorie); passou disso, ETF. Leitura: os números do curso batem melhor com os estudos; abaixo de 10 papéis, ETF é mais robusto.
- **Ações EUA:** um ETF de S&P 500 já reúne ~500 empresas; "só EUA basta" é simplificação — índice global reduz dependência de um país.
- **FIIs:** 15-20 fundos, por tipo de imóvel (lajes, galpões, shoppings, hospitais, universidades), região e número de inquilinos; filtro de liquidez (curso: média de R$ 200 mil/dia, dado de 2018-2019).
- **RF:** por tipo (público × privado), vencimento, liquidez e emissor, respeitando o FGC por conglomerado (skill renda-fixa-brasil).
- Fundo de ações: confira quantos ativos tem.

## Índice ou seleção de ações

[S:Q6c6wq3gq5g] [S:4jwggQa8Zl0] [S:ZkXD6oVjRK4] [S:ZStvq45hgjY] [S:s0EZU0lyUzQ] [S:GSkkaOEeZ3g] [C:9.6 bônus CDV]

1. Sem disposição para ler balanços (ou ~3 meses de estudo): ETFs amplos e baratos + RF (Bogle). Híbrido: até ~20% em ações escolhidas. O curso aceita um ETF de índice amplo BR e um de S&P 500 [C:9.4] [C:9.6].
2. Selecionar: começar pelo setor (perene, lucrativo, pouco alavancado, pouco dependente do Estado), análise cega, esperar meses entre interesse e compra.
3. Concentrar só compensa com acerto alto: com 4 ativos, cada erro custa 25%. Gestão passiva vence a maioria dos fundos ativos.
4. Evitar dupla exposição: se já tem as ações de um ETF, deixe-as paradas e aporte no ETF.
5. Opção do curso: ranking quantitativo por EV/EBIT com troca trimestral, sem julgamento qualitativo. Evitar em carteira pequena (corretagem e IR das trocas) e para quem não aguenta comprar empresa em situação ruim. Retornos citados vêm de backtest da gestora do autor — conflito de interesse, sem verificação independente. Procedimento completo: skill acoes-analise-fundamentalista.

## Dimensionamento por risco no nível da carteira

- **Tamanho da posição é a decisão de risco mais importante.** Dividir igual entre empresas de risco diferente é o pior erro do buy and hold [S:kHuvC-gYTPw] [S:YJPOVoUuzWA]. Nota de resistência (Diagrama do Cerrado) e critérios eliminatórios: skill acoes-analise-fundamentalista.
- Tetos: 15-20% por ativo; small cap arriscada ~2%; IPO recente ≤ ~1% [S:kHuvC-gYTPw] [S:W8plUats8Y0].
- **Pirâmide de risco** [S:YJPOVoUuzWA]: quanto mais arriscada a camada (Tesouro, CDB, grandes, médias estáveis, pequenas de crescimento), menos dinheiro. Exemplo em R$ 100 mil: 50/30/10/10, apostas em 5-8 empresas de ~1% cada, risco medido sobre a carteira total.
- **Barbell (Taleb)** na AUVP: ~90% sem exposição a ruína e ~10% em apostas assimétricas, evitando o meio-termo [A:VLNfJTaQxgk].
- Curso: não dimensiona por nota; ETF ou partes iguais entre papéis do ranking, e controla risco no nível da classe [C:9.3] [C:9.6 bônus CDV].
- **Especulação declarada (cripto):** curso ~1% do patrimônio, até 3% para muito arrojado que entende o risco [C:Hangout 07]; Sardinha chegou a 5-10%. Consenso: se entrar, entra pequeno.

## Regras de composição

- Só ações brasileiras → ainda concentrado no risco Brasil; bolsas de um país podem ficar 7 a 20+ anos de lado [S:51LGO_sCly8] [S:KXYyVnaBaT0].
- Menos de 3 classes no longo prazo → pouco diversificado; até conservadores, salvo quem não aceita queda nenhuma, devem ter alguma exposição às seis famílias [C:9.4] [C:Hangout 13].
- Comprar todas as empresas de um setor → compre o ETF do setor [S:4jwggQa8Zl0].
- Empresa arriscada → 1-2%; risco só vale com potencial de crescimento [S:YJPOVoUuzWA].
- Aplicação muito acima da média (P2P, crédito sem rating) → descubra de onde vem o retorno; perda pode ser total [C:Hangout 14]; ver golpes-e-ofertas-suspeitas.
- Carteira sem pós-fixado porque "não precisa de liquidez" → inclua uma fatia: amortece quedas e financia o rebalanceamento (no exemplo do curso, o peso sobe de 10% para 13-15% numa queda geral) [C:Hangout 12].
- Carteira pequena (até ~R$ 5-20 mil) → canais: não dividir em muitas classes [S:AlT-HEsYo4Y]; curso: divisão por família possível desde cedo com ETF e título público [C:9.6].
- Exterior com pouco patrimônio → ETF ou ativo atrelado ao exterior negociado no Brasil; remessa para patrimônios grandes (curso) [C:9.2] [C:Hangout 04]. Veículos e tributação: investimento-exterior-etf, ir-investimentos-pf.
- Ouro sem patrimônio relevante → Sardinha recente não recomenda (custo de oportunidade) [S:3LPe2gqVU-Y] [S:BG8-hYS8XzQ]; contraponto: o benefício de ativo pouco correlacionado não depende do tamanho do patrimônio; um ETF com ~5% resolve.
- Proteção contra evento extremo → diversificação entre classes, não fatia permanente em opções (prêmio anual tende a zerar a fatia) [C:Hangout 14].
- Mais retorno na RF → crédito isento com análise do emissor em vez de CDB de banco frágil apoiado só no FGC [S:2d8RUQPeDKg]. CRI/CRA novos a partir de 01/01/2027 pagam IRRF de 5%; debênture incentivada segue 0% para PF (verificado em 2026-12-27 — reverificar via regras-financeiras-vigentes-br).
