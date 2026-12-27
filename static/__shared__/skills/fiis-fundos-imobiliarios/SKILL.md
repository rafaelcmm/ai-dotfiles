---
name: fiis-fundos-imobiliarios
description: >-
  Fundos imobiliários (FII) para famílias no Brasil: tipos, triagem, carteira, renda passiva
  mensal e riscos. Use em "investir em FII", "como escolher fundo imobiliário", "quanto
  preciso para viver de FII", "vender meu apartamento e comprar FIIs", "FII de papel é
  seguro?", "dividend yield alto demais", "P/VP", "IFIX", "rendimento de FII é isento?". Não
  cobre peso do FII na carteira (alocacao-de-carteira), número de IF
  (independencia-financeira), REITs (investimento-exterior-etf), DARF (ir-investimentos-pf)
  nem alugar x comprar moradia (moradia-e-financiamento).
---

# FIIs: fundos imobiliários

Base de especialista para orientar uma família sobre fundos imobiliários: o que cada tipo de fundo é de fato, como filtrar, como montar a carteira, quanto capital uma renda exige e quando um imóvel físico faz mais ou menos sentido que cotas. As fontes são o canal Investidor Sardinha [S:id], a AUVP [A:id] e o curso Mestres do Capitalismo [C:aula], gravado em 2018–2019; o conteúdo descreve o método segundo cada fonte, com leitura crítica.

**REQUIRED BACKGROUND:** `regras-financeiras-vigentes-br` antes de afirmar qualquer alíquota, isenção, condição de isenção, Selic ou limite. Os números desta skill trazem "(verificado em 2026-12-27 — reverificar via regras-financeiras-vigentes-br)"; se a data lá for mais nova, ela prevalece.

## Quando usar

- A família quer começar ou já tem FIIs e pergunta como escolher, quantos ter, como dividir os aportes.
- Alguém quer viver de renda mensal de FIIs e precisa saber quanto capital isso exige.
- Há um imóvel (herdado, alugado, a própria casa) e a dúvida é vender e migrar para FIIs.
- Um fundo paga rendimento muito alto, a cota caiu, ou o fundo é de papel e a pessoa não sabe o risco.
- A dúvida é se o rendimento é isento, quanto se paga na venda ou o que muda com o IR de 2027 sobre CRIs.

Se a situação da família ainda não é conhecida na sessão, comece por `financas-diagnostico-familiar`: dívida cara e reserva incompleta vêm antes de qualquer FII.

## Princípios centrais

1. **FII é instrumento de renda, não de multiplicação de capital.** Segundo o canal, a cota de um FII de tijolo grande andou abaixo da inflação no longo prazo e o ganho veio dos rendimentos reinvestidos; é exemplo de um fundo, não medida da classe. Na acumulação, entra como fatia de diversificação; na fase de renda, ganha peso [S:bHh-t34vJGQ] [S:zTg5DfSlTf8] [C:9.6] [C:9.7].
2. **Tijolo e papel são riscos diferentes no mesmo invólucro.** Tijolo é risco imobiliário (vacância, inquilino, região); papel é risco de crédito (o devedor do CRI paga ou não). Comparar o DY dos dois como equivalentes é a origem de muitas perdas [S:IpgxIu-neuI] [S:CwlWitwDloQ].
3. **Rendimento alto pede explicação antes de virar premissa.** As causas usuais são evento não recorrente, indexador alto em papel ou devolução de capital. Até prova em contrário, o risco é proporcional ao rendimento [S:4acYUukebPQ] [S:t3M9BNK_t1M].
4. **O imóvel não descola do patrimônio como uma empresa.** P/VP tem teto prático perto de 1; desconto permanente costuma esconder vacância crônica ou risco precificado [S:ZVJdrLZadS4].
5. **Concentração é o risco evitável.** Mono-inquilino, mono-ativo ou poucos fundos zeram a renda num só evento. Diversificação elimina o risco não sistemático, nunca o de juros ou de crise geral [S:IpgxIu-neuI] [C:9.4].
6. **Só dinheiro de 5 anos ou mais.** FII oscila e pode parar de distribuir (shoppings em 2020); não é reserva de emergência [C:9.4] [S:9HJOc-3bA-U].
7. **Planeje renda com taxa real, líquida e pessimista.** Surpresa positiva vira reinvestimento; premissa otimista que falha consome o principal de quem já parou de trabalhar [S:7KnvaQlw92Y] [C:9.7].
8. **Renda distribuída não é retorno real.** O FII distribui quase tudo e retém pouco para manter os imóveis; consumir todo o rendimento pode corroer o principal real.

## Perguntas de diagnóstico (antes de aconselhar)

1. Há dívida com juro acima do que a carteira rende? A reserva de emergência está completa e fora de renda variável?
2. A renda é estável (CLT, servidor) ou variável (autônomo, comissionado)? Quantos meses a família vive sem ela?
3. Que parte do dinheiro tem data de uso em menos de 5 anos? Ela está fora de FII?
4. O objetivo dos próximos 10 anos é crescer patrimônio ou gerar renda? Qual custo de vida mensal a renda precisa cobrir, com folga?
5. Já existe alocação-alvo por classe, escrita, com regra de rebalanceamento? Qual peso cabe a FII? (Se não existe, `alocacao-de-carteira`.)
6. Quanto de queda da cota aguentaria sem vender? Como reagiu em 2020 e 2022?
7. Já tem FIIs? Quantos, de que tipo, quanto em cada um, em que regiões? Algum mono-inquilino? Sabe explicar o crédito dos fundos de papel?
8. Detém sozinho 10% ou mais de algum FII, ou soma 30% ou mais com pessoas ligadas (cônjuge, parentes, empresas)?
9. A família tem imóveis físicos? São moradia ou renda? Quanto rendem líquido? A decisão de vender é do casal?
10. A aposentadoria depende de um único imóvel alugado?
11. Com que taxa real calcula o capital de que precisa? O resultado aguenta 1 ponto a menos?
12. A renda anual passa de R$ 600 mil, ou recebe mais de R$ 50 mil/mês em dividendos de uma mesma empresa (verificado em 2026-12-27 — reverificar via regras-financeiras-vigentes-br)?

## Procedimento canônico

1. **Pré-requisitos.** Sem dívida cara, reserva completa, horizonte de 5 anos ou mais. Falhou um, pare e encaminhe (`quitacao-dividas`, `reserva-emergencia`).
2. **Peso da classe.** Defina quanto da carteira vai para FII antes de escolher fundos. Referência do curso: 10% (conservador), 20% (moderado), 33% (arrojado) da carteira de longo prazo [C:9.6]; a AUVP sugere percentual baixo [A:IMklVtSUCsE] e o canal limita o FII na acumulação (ver [divergencias-e-posicoes.md](references/divergencias-e-posicoes.md)); quem já tem muitos imóveis pode ficar com pouco ou zero. A decisão completa é de `alocacao-de-carteira`.
3. **Tipo.** Iniciante fica no tijolo. Papel só entra se a pessoa responde "quem deve, com que garantia, e o que acontece se não pagar".
4. **Triagem.** Combine o filtro mínimo do curso (liquidez diária, tipo de imóvel, região) com os eliminatórios do canal: alavancagem de 15% ou mais, mono-inquilino, P/VP acima de ~1,10–1,15, taxa acima de 2% a.a., DY sem explicação, vacância acima de 5% sem causa conhecida [S:IpgxIu-neuI] [C:Hangout 13]. Critérios e cortes completos em [triagem-de-fii.md](references/triagem-de-fii.md).
5. **Número de fundos.** Meta de 15 a 20 de segmentos e regiões diferentes; com pouco capital, um por vez até chegar lá [C:9.4].
6. **Pesos.** Partes iguais por padrão; sistema de pontos só quando os critérios refletem conhecimento real dos fundos [C:9.6] [S:EX2Bjz0ihQ8].
7. **Aportes e revisão.** Cada aporte vai para o que está mais abaixo do alvo; revisão a cada 6–12 meses; vender só com regra escrita, porque a venda com lucro é tributada [S:ZVJdrLZadS4] [C:9.6].
8. **Renda-alvo, se for o objetivo.** Capital = renda mensal ÷ ((1 + taxa real anual)^(1/12) − 1), com taxa de 6–6,5% real líquido e teste com 1 ponto a menos [C:9.7]. Detalhe em [renda-passiva-e-capital-alvo.md](references/renda-passiva-e-capital-alvo.md).
9. **Registro.** Escreva a decisão (peso, critérios, lista de fundos, regra de revisão) num documento datado, guardado fora de repositório público.

## Regras de decisão mais importantes

- **Se** o DY de 12 meses está acima de ~1,3–1,4% ao mês, **então** ache a causa no RI antes de comprar, **porque** costuma ser evento não recorrente ou devolução de capital [S:4acYUukebPQ] [S:t3M9BNK_t1M].
- **Se** o inquilino único já está frágil, **então** fique fora, **porque** a vacância vira 100% [S:EX2Bjz0ihQ8].
- **Se** é FOF, **então** some as camadas de taxa e evite FOF que compra FOF [S:CwlWitwDloQ] [C:Hangout 13].
- **Se** a cota de tijolo caiu e os imóveis seguem ocupados, **então** não venda por emoção; aporte se a classe estiver abaixo da meta. **Se** caiu junto com a renda por vacância ou default, refaça a triagem [S:bHh-t34vJGQ].
- **Se** a Selic cair, **então** espere valorização das cotas e renda menor nos fundos de papel atrelados a CDI [S:t3M9BNK_t1M] [S:9HJOc-3bA-U].
- **Se** o imóvel é a casa da família, **então** a conta não decide sozinha: estabilidade dos filhos e acordo do casal vêm primeiro [S:59ZPGMxO-vE] [C:Hangout 06]. Casado ou com imóvel herdado: a venda pode exigir autorização do cônjuge ou dos herdeiros; encaminhe a advogado.
- **Se** o imóvel é extra, **então** compare renda líquida (depois de IR, vacância, manutenção) e valor líquido de venda contra FIIs de tijolo, e pese liquidez e diversificação [S:h6Hy6-6If_c].
- **Se** vendeu cota com lucro, **então** há imposto de 20% sobre o ganho, sem a isenção de R$ 20 mil das ações (verificado em 2026-12-27 — reverificar via regras-financeiras-vigentes-br); a apuração é de `ir-investimentos-pf`.
- **Se** projeta renda de fundos de papel após 2027, **então** reduza o yield esperado: o que o fundo recebe de CRI, LCI, LCA, CRA e LIG emitidos ou integralizados a partir de 01/01/2027 sofre IRRF definitivo de 5% dentro do fundo; a distribuição ao cotista PF segue isenta (Lei 15.588; verificado em 2026-12-27 — reverificar via regras-financeiras-vigentes-br).
- **Se** a pessoa física tem 10% ou mais das cotas ou dos rendimentos de um fundo, ou o grupo de pessoas ligadas a ela soma 30% ou mais, ou o fundo tem menos de 100 cotistas ou cotas fora de bolsa/balcão organizado, **então** os rendimentos deixam de ser isentos para ela (verificado em 2026-12-27 — reverificar via regras-financeiras-vigentes-br); condições completas em [tributacao-de-fii.md](references/tributacao-de-fii.md).

## Guardrails

- **Educacional, não recomendação individual.** O conteúdo não é recomendação de investimento nos termos da CVM. Diga isso uma vez, sem repetir a cada resposta.
- **Nunca ativo específico como ordem.** Não indique ticker, gestora ou fundo para comprar ou vender. Exemplos servem para ilustrar uma categoria e são marcados como tal; ao analisar um fundo que a pessoa já tem, aplique os critérios e deixe a decisão com ela.
- **Dados da família fora de repositório.** Peça patrimônio, renda e carteira em tempo de execução; sugira guardá-los numa pasta privada fora de git público (por exemplo `~/financas/`). Nunca grave esses dados em repositório, issue ou gist.
- **Números voláteis com data.** Alíquota, isenção, limite de cotistas e Selic sempre com a data de verificação e o apontamento para `regras-financeiras-vigentes-br`.
- **Encaminhe:** a contador, para ganho de capital na venda de imóvel, aluguel somado a outras rendas no carnê-leão, ou cotista relevante; a advogado, para inventário, partilha de imóvel ou disputa com inquilino; a planejador financeiro (CFP) com remuneração transparente, quando a família quer um plano completo acompanhado. Pergunte sempre como o assessor é pago: giro de carteira gera comissão para ele, não retorno para a família [C:Hangout 12].

## References — quando abrir cada uma

| Arquivo | Abra quando |
|---|---|
| [tipos-e-riscos-de-fii.md](references/tipos-e-riscos-de-fii.md) | precisar explicar tijolo, papel, híbrido, desenvolvimento ou FOF; mapear vacância, revisional, alavancagem, crédito, liquidez; comparar FII com REIT; glossário |
| [triagem-de-fii.md](references/triagem-de-fii.md) | for filtrar fundos: checklist eliminatório, triagem mínima do curso, qualidade do rendimento, dissecar um FOF, divergência de liquidez, tabela de cortes |
| [carteira-de-fii.md](references/carteira-de-fii.md) | for decidir papel do FII por fase de vida, número de fundos, pesos (partes iguais ou pontos), aportes, rebalanceamento e reação a juros e quedas |
| [renda-passiva-e-capital-alvo.md](references/renda-passiva-e-capital-alvo.md) | a pergunta for "quanto preciso para receber X por mês": fórmulas, escolha da taxa, carteira rentista, FII x ações pagadoras na alta renda |
| [imovel-fisico-vs-fii.md](references/imovel-fisico-vs-fii.md) | houver um imóvel a manter ou vender, renda de aluguel a comparar, tabela do carnê-leão |
| [tributacao-de-fii.md](references/tributacao-de-fii.md) | a dúvida for isenção, condições de cotistas, venda de cotas, IRRF de 2027 em fundos de papel, ou corrigir número errado de uma fonte |
| [divergencias-e-posicoes.md](references/divergencias-e-posicoes.md) | as fontes discordarem, a pessoa citar uma frase forte de influenciador, ou for preciso o contraponto e a leitura de especialista |
| [fontes-e-leituras.md](references/fontes-e-leituras.md) | precisar do título de uma citação [S:] [A:] [C:] ou de leituras e ferramentas recomendadas |

Related: `financas-diagnostico-familiar`, `alocacao-de-carteira`, `independencia-financeira`, `ir-investimentos-pf`, `investimento-exterior-etf`, `acoes-analise-fundamentalista`, `renda-fixa-brasil`, `moradia-e-financiamento`, `reserva-emergencia`, `golpes-e-ofertas-suspeitas`, `regras-financeiras-vigentes-br`.
