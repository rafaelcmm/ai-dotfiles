---
name: alocacao-de-carteira
description: >-
  Estratégia e alocação da carteira de investimentos de uma família no Brasil. Use quando
  alguém disser "como montar minha carteira", "quanto colocar na bolsa", "devo
  rebalancear?", "herdei dinheiro, onde investir?", "vendi o imóvel e agora?", "perdi para o
  CDI", "qual corretora", ou citar asset allocation, perfil de investidor, diversificação,
  drawdown, benchmark. Não cobre análise de ação (acoes-analise-fundamentalista), escolha de
  título (renda-fixa-brasil), exterior (investimento-exterior-etf), número de IF
  (independencia-financeira) nem IR (ir-investimentos-pf).
---

# Alocação de carteira

Base de especialista para desenhar, testar, manter e avaliar a carteira de uma família. A
pergunta "qual o melhor investimento?" está errada: o que se escolhe é uma **estratégia por
objetivo e prazo**, e os ativos decorrem dela. Fontes: canais Investidor Sardinha [S:id] e AUVP
[A:id] e o curso Mestres do Capitalismo [C:aula], descritos como "o método segundo a fonte".

**REQUIRED BACKGROUND:** `regras-financeiras-vigentes-br` — toda alíquota, isenção, limite do
FGC, custódia ou taxa (Selic, CDI, IPCA) citada aqui foi **verificada em 2026-12-27 —
reverificar via regras-financeiras-vigentes-br** antes de usar com a família.

## Quando usar

- Montar a primeira carteira ou consertar uma montada por dicas.
- Definir ou revisar percentuais por classe, por fase de vida ou depois de mudança de renda.
- Decidir se e como rebalancear; decidir se vende um ativo ou uma classe.
- Receber uma quantia grande (herança, venda de imóvel ou empresa, prêmio).
- Avaliar se a carteira vai bem; tratar medo, euforia ou "mudança de perfil".
- Escolher corretora, auditar custo de fundo, previdência ou assessor.

Se a família ainda não foi diagnosticada nesta sessão, comece por `financas-diagnostico-familiar`.

## Princípios centrais

1. **A carteira serve a um objetivo e a um prazo, não à rentabilidade.** Dinheiro com data não vai para renda variável [A:7Jrmzp0EgRw] [S:rJ1Njsa2GrA] [C:9.1].
2. **Risco que importa é ficar sem dinheiro ou perder para a inflação**, não a oscilação. Conservador não é seguro: tudo num país, banco ou moeda tem riscos escondidos [S:pVyWAtaWd88] [S:tkI2XrbWL8E].
3. **Proteger antes de multiplicar.** −50% pede +100% para voltar; −90% pede ×10 [C:9.1].
4. **Liquidez antes de retorno.** Sem colchão, a crise obriga a vender no fundo; uma fatia permanente em pós-fixado amortece quedas e financia o rebalanceamento [S:ts4QXrnyp0Q] [C:Hangout 12].
5. **Diversificação só funciona com correlação baixa** e nas duas dimensões (entre e dentro das classes). Número de ativos não mede diversificação [S:51LGO_sCly8] [C:9.4].
6. **O tamanho da posição é a decisão de risco mais importante;** o que é arriscado entra pequeno [S:kHuvC-gYTPw].
7. **Aporte constante e tempo são o motor,** não o ativo campeão; com sobra pequena, o melhor aporte é na capacidade de ganhar [S:B-f1sjU7uFU] [C:1.4].
8. **Uma regra escrita antes de olhar o mercado vence a intuição.** Alocação, critérios e regra de rebalanceamento por escrito são a principal defesa contra vieses [S:90bErmJaCmE] [C:9.6].
9. **Simples e mantido vence ótimo e abandonado.** Correlações mudam; alocação fixa em ≥ 3 classes, seguida com disciplina (KISS) [C:9.4].
10. **Custos e impostos são desvantagem permanente;** a régua final é a rentabilidade líquida real [C:Hangout 03].
11. **Mexer pouco rende mais.** Abrir a corretora uma vez por mês, no dia do aporte [S:90bErmJaCmE] [S:imCBo_Vkvac].

## Procedimento canônico

Passos em ordem; cada um tem critério de saída.

1. **Porta de entrada.** Dívida cara (CET acima do pós-fixado líquido de IR) quitada ou em plano, reserva completa ou em construção com regra, proteção básica resolvida (seguro de vida e invalidez puro se há dependentes da renda), aporte definido (mensal; trimestral ou anual com renda variável ou sazonal). Critério: se algum falta, a resposta é da skill dona (`quitacao-dividas`, `reserva-emergencia`, `protecao-familiar-seguros`, `aumento-de-renda`), não de alocação.
2. **Separar o dinheiro em blocos** com as quatro perguntas por escrito: objetivo, prazo, tolerância, aporte. Critério: cada real tem destino e data; "dinheiro sem objetivo" não existe.
3. **Aplicar a Fórmula 1-5-5+ a cada bloco.** Até 1 ano: só pós-fixado líquido. 1 a 5 anos: renda fixa (pós, pré, inflação) com vencimento até a data. Acima de 5 anos: alocação de longo prazo. Critério: nenhum objetivo de até 5 anos em renda variável ou multimercado. Para 5-10 anos, reduzir RV à medida que a data chega.
4. **Classificar fase e perfil do bloco de longo prazo.** Fase (multiplicação, manutenção, geração de renda); estabilidade da renda; horizonte; exposição profissional; separar **tolerância** (emocional) de **capacidade** (objetiva) e respeitar a menor. Critério: nota de tolerância de 0 a 10 escrita, desconfiando dela se medida logo após alta ou crise.
5. **Propor a alocação-alvo** em pelo menos 3 classes (as seis famílias do curso: pós, pré, inflação, ações Brasil, ações EUA, FIIs), com uma fatia em pós-fixado. Use as tabelas de referência só como ponto de partida. Critério: soma 100%, coerente com a fase, sem duplicar exposição que a família já tem fora da carteira (imóveis, exterior, negócio).
6. **Testar a alocação contra o passado** para medir risco: maior queda, volatilidade, pior mês, meses positivos. Critério: calcule a maior queda histórica da combinação, some uma margem e converta em reais sobre o patrimônio. Se a família não suportaria perder esse valor, aumente as famílias menos voláteis e teste de novo.
7. **Decidir o veículo de cada família:** índice (ETF) ou seleção de ações; quantos ativos (ações: 10-15 mínimo, 20-25 ótimo, ou ETF; FIIs: 15-20); teto por ativo (15-20%; arriscado 1-2%). Critério: abaixo de ~10 ações ou sem tempo para balanços, ETF.
8. **Escrever a estratégia** (1-2 páginas, datada): % por família, critério de ativos e liquidez, achados do teste, regra de rebalanceamento, as duas únicas razões para mudar a alocação. Critério: o documento decide sozinho para onde vai o próximo aporte.
9. **Manter.** Cada aporte (e dividendo) vai para a família mais abaixo do alvo. Rebalanceamento com venda pelo gatilho escrito: calendário de 3 a 12 meses, desvio relativo de 10-20% do peso-alvo (alvo 15% com banda de 20% → rebalancear abaixo de 12% ou acima de 18%), ou híbrido (trimestral + evento grave). Critério: venda só do excesso, pesando IR e custo.
10. **Avaliar** após ≥ 1 ano: cada classe contra o seu benchmark (CDI, IPCA, Ibovespa, IFIX, S&P 500), rentabilidade ponderada pelo tempo e líquida real da carteira, comparada com o CDI líquido do período. Critério: a maior queda real ficou dentro da tolerância declarada.

Patrimônio grande de uma vez substitui os passos 5-9 pelo roteiro de entrada fracionada
(`references/patrimonio-grande-heranca.md`).

## Regras de decisão mais importantes

- Dívida cujo CET supera o rendimento líquido de IR de um pós-fixado seguro (CDI 13,65% × 0,85 ≈ 11,6% a.a.; verificado em 2026-12-27 — reverificar via regras-financeiras-vigentes-br) → quitar ou amortizar antes de investir. Rotativo, cheque especial e crédito pessoal sempre vêm antes [A:7Jrmzp0EgRw].
- Objetivo vence em até 1 ano → só pós-fixado com liquidez diária [C:9.1].
- Objetivo entre 1 e 5 anos → renda fixa com vencimento casado; nunca RV nem multimercado [C:Hangout 13].
- Renda instável (autônomo, empresário) → mais renda fixa e reserva maior; o capital humano já está no risco do negócio [S:umeZqmTh0c8].
- Trabalha num setor → não investir nele [S:W8plUats8Y0].
- Mais de 40 e a conta da independência não fecha → mais aporte ou mais tempo de trabalho, **nunca** mais risco [S:iWH7kzcS3qQ].
- Não tolera ver o patrimônio cair → sem ações em nenhum cenário; comprar fora do perfil leva a vender no pânico [C:Hangout 08].
- "Meu perfil mudou" logo após alta ou queda → viés. Só duas razões mudam a alocação: dinheiro passou a ser necessário no curto prazo, ou a tolerância caiu de fato perto da independência [C:9.6].
- Classe abaixo da meta → próximo aporte vai para ela; acima → parar de aportar nela [S:bx-sTOSteRA].
- Família além do gatilho escrito → vender o excesso e comprar a que ficou abaixo, mesmo na acumulação; entre ações individuais, preferir o aporte [C:9.6] [S:VxuojjbQef8].
- Carteira só com ações brasileiras → ainda concentrada no risco Brasil; exposição ao exterior desde cedo, via veículo local quando o valor é pequeno [S:51LGO_sCly8] [C:9.2].
- Empresa da carteira controla outra, ou FII aluga para empresa que você tem → um risco só [S:ThEUp083SzY].
- Caixa "para oportunidades" → pôr no plano; a fatia de pós-fixado já é a munição [C:Hangout 14].
- Eleição ou manchete → manter o plano; o preço já antecipa os cenários [C:Hangout 04].
- Recebeu muito de uma vez → estacionar em pós-fixado, separar reserva, fracionar a entrada em meses, diversificar instituições além do FGC por conglomerado e planejar sucessão antes de distribuir [S:HGv4nYBWQhA] [A:k6TxWN4LuRc].
- Especulação declarada (cripto) → no máximo ~1% do patrimônio (até 3% para muito arrojado), aceitando perder tudo [C:Hangout 07].
- Assessor recomenda COE ou fundo caro → perguntar como é remunerado; sinal de conflito [C:9.1] [C:Hangout 12].

## Perguntas de diagnóstico antes de aconselhar

Sem estas respostas, qualquer percentual é chute. Peça os dados em tempo de execução.

1. Há dívida com CET acima do rendimento líquido do pós-fixado? A reserva cobre quantos meses do custo fixo, e onde está?
2. A renda é estável, variável ou sazonal? Alguém é empresário, e em que setor trabalham?
3. Para que serve cada bloco do dinheiro e quando será usado? Há dinheiro sem objetivo?
4. Quanto entra de aporte por mês, em que dia, e que % da renda é?
5. Se a carteira caísse 25% amanhã (ou a bolsa 50%), o que fariam? Já viveram isso? Nota de 0 a 10, medida em que momento do mercado?
6. Qual o patrimônio investível (sem casa e carro) e como está distribuído por classe, emissor (conglomerado), país e moeda? Há imóveis, negócio ou exterior fora da carteira?
7. Algum objetivo com data em menos de 5 anos está em renda variável?
8. Existe estratégia escrita e regra de rebalanceamento? A última mudança veio de necessidade ou de notícia?
9. Quanto pagam em taxas, e como é remunerado quem recomenda?
10. Chegou ou vai chegar dinheiro grande de uma vez (herança, venda de bem)?
11. Há dependentes da renda? Existe seguro de vida ou invalidez que cubra a perda dessa renda?

Lista completa (30 perguntas): `references/perguntas-de-diagnostico.md`.

## Guardrails

- **Educacional, não recomendação individual.** O conteúdo não é recomendação de investimento personalizada nos termos da CVM; diga isso uma vez, de forma curta.
- **Nunca indique ativo específico como ordem** (ticker, fundo, emissor, banco ou corretora "compre X"). Exemplos de ativos e alocações das fontes são ilustração de época.
- **Dados da família fora de repositório.** Saldos, alocação e o documento de estratégia ficam numa pasta privada que a família escolher (ex.: `~/financas/`), nunca em repositório público, issue ou gist, e nunca dentro desta skill.
- **Números voláteis só com data** e via `regras-financeiras-vigentes-br`. Os números de mercado do curso são de 2018-2019.
- **Conflitos das fontes:** os canais citam produtos e índices da casa; o autor do curso é gestor e o índice do backtest é dele. Use os métodos, desconfie das recomendações de produto.
- **Encaminhar** a advogado (inventário, doação, holding, sucessão), a contador (ganho de capital, ITCMD, declaração complexa, exterior) e a planejador CFP ou gestor com registro na CVM quando a família quer gestão contínua ou o patrimônio é grande e complexo.

## References — quando abrir cada uma

| Abra quando | Reference |
|---|---|
| Classificar fase, perfil, tolerância × capacidade; checar a porta de entrada | [references/perfil-fase-e-tolerancia.md](references/perfil-fase-e-tolerancia.md) |
| Escolher famílias, aplicar a 1-5-5+, propor percentuais, decidir ETF × ações, número de ativos e tetos | [references/familias-de-ativos-e-alocacao-alvo.md](references/familias-de-ativos-e-alocacao-alvo.md) |
| Explicar risco, montar ou auditar diversificação, achar correlação oculta, citar dados históricos | [references/risco-diversificacao-correlacao.md](references/risco-diversificacao-correlacao.md) |
| Decidir se, quando e como rebalancear; vender ativo × classe; custo de IR da venda | [references/rebalanceamento.md](references/rebalanceamento.md) |
| Testar a alocação contra o passado; escrever o documento de estratégia; fórmulas das planilhas | [references/backtest-e-estrategia-escrita.md](references/backtest-e-estrategia-escrita.md) |
| Avaliar desempenho, escolher benchmark, calcular retorno líquido real | [references/benchmark-e-desempenho.md](references/benchmark-e-desempenho.md) |
| Herança, venda de imóvel ou empresa, prêmio: entrada fracionada, FGC, sucessão | [references/patrimonio-grande-heranca.md](references/patrimonio-grande-heranca.md) |
| Medo, euforia, "mudei de perfil", carteira Frankenstein, investidor × especulador | [references/vieses-e-comportamento-do-investidor.md](references/vieses-e-comportamento-do-investidor.md) |
| Escolher corretora, auditar fundo, previdência, assessor ou COE | [references/corretora-custos-e-conflitos.md](references/corretora-custos-e-conflitos.md) |
| Precisar de um número com fonte e status (regulatório, mercado, convenção, histórico) | [references/numeros-de-referencia.md](references/numeros-de-referencia.md) |
| As fontes discordam, ou alguém cita uma opinião forte de um canal ou do curso | [references/divergencias-e-posicoes.md](references/divergencias-e-posicoes.md) |
| Revisar uma carteira em busca de erros típicos | [references/erros-comuns.md](references/erros-comuns.md) |
| Entrevista completa antes de aconselhar | [references/perguntas-de-diagnostico.md](references/perguntas-de-diagnostico.md) |
| Definir um termo | [references/glossario.md](references/glossario.md) |
| Identificar uma citação [S:] [A:] [C:] ou leituras recomendadas | [references/fontes-e-leituras.md](references/fontes-e-leituras.md) |

## Related

- `financas-diagnostico-familiar` — diagnóstico e ordem de prioridades antes de investir.
- `reserva-emergencia` — tamanho e lugar da reserva.
- `quitacao-dividas` — quando a dívida vem antes da carteira.
- `renda-fixa-brasil` — escolha de títulos, comparação líquida, FGC.
- `acoes-analise-fundamentalista` — seleção, nota de resistência, saída de uma ação.
- `fiis-fundos-imobiliarios` — triagem e carteira de FIIs.
- `investimento-exterior-etf` — veículos, dolarização, ETFs núcleo-satélite.
- `independencia-financeira` — número de IF, retirada, carteira rentista, PGBL × VGBL.
- `ir-investimentos-pf` — apuração mensal, DARF, compensação de prejuízo.
- `protecao-familiar-seguros` — seguros e sucessão básica.
- `golpes-e-ofertas-suspeitas` — ofertas de alta taxa e pirâmides.
- `moradia-e-financiamento` — alugar × comprar, amortizar × investir.
- `aumento-de-renda` — quando a alavanca é a renda, não a carteira.
- `regras-financeiras-vigentes-br` — números datados e protocolo de reverificação.
