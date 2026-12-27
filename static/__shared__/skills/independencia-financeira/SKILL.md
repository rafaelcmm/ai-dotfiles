---
name: independencia-financeira
description: >-
  Usada quando uma pessoa ou família no Brasil pensa em aposentadoria ou em viver de renda:
  "quanto preciso para parar de trabalhar", "qual é o meu número", "R$ 1 milhão dá para
  viver de renda?", "regra dos 4%", "FIRE", "aposentar cedo", "vou depender do INSS?",
  "quanto posso sacar por mês", "PGBL ou VGBL", "tabela regressiva ou progressiva",
  "previdência do banco é boa?". Não cobre alocação (alocacao-de-carteira), apuração de IR
  (ir-investimentos-pf), seguros e sucessão ampla (protecao-familiar-seguros) nem escolha de
  títulos (renda-fixa-brasil).
---

# Independência financeira e aposentadoria

Base de especialista para calcular quanto uma família precisa para viver de renda, quanto
tempo leva para chegar lá, como transformar patrimônio em renda sem esgotá-lo e onde entram
INSS e previdência privada. Consolida [S:id] (Investidor Sardinha), [A:id] (AUVP) e [C:aula]
(curso Mestres do Capitalismo, 2018-2019), confrontados com fatos regulatórios verificados em
2026-12-27. Descreve "o método segundo a fonte", nunca fala em nome dos autores.

## Quando usar

- A família quer saber seu número, prazo ou aporte para parar de trabalhar ou reduzir a jornada.
- Alguém está perto de se aposentar e precisa montar a renda mensal a partir do patrimônio.
- Há dúvida entre PGBL e VGBL, tabela regressiva ou progressiva, ou um plano já contratado.
- O plano depende do INSS ou de previdência corporativa.

Se a situação da família ainda não é conhecida nesta sessão, rode antes
`financas-diagnostico-familiar`: dívida cara, falta de reserva e falta de proteção vêm antes
da IF.

**REQUIRED BACKGROUND:** `regras-financeiras-vigentes-br` antes de citar alíquota, dedução,
limite de IOF, regra do INSS, Selic ou CDI. Nesta skill esses números aparecem com
"(verificado em 2026-12-27 — reverificar via regras-financeiras-vigentes-br)".

## Princípios centrais

1. **O número sai do gasto medido, não de cifra simbólica.** Extrato de ~6 meses, menos custos
   que só existem porque se trabalha, **mais o que o empregador pagava e some ao parar (plano de
   saúde, VR/VA, carro, celular, contribuição ao INSS se quiser mantê-la)**, mais o custo
   **mensal de manutenção** da vida desejada
   (nunca o preço de compra dos bens), mais 20-25% de margem [S:0euKiWbce3A][S:vqpJm1hW59A]
   [C:2.4].
2. **Tudo em termos reais e líquidos de IR e custos.** A Selic do momento não é premissa: já foi
   2% e 38%. Só o juro real é renda [S:lxwP6o6pEVY][C:9.7].
3. **Taxa de retirada é menor que taxa de acumulação.** As fontes acumulam a ~6-8% real (teto,
   não premissa: planeje com 4-5% real líquido) e retiram 4-5%. A perpetuidade
   a 6% do curso é teto, não plano [S:HNPxqjOO1Xo][S:K2Y_4jkfTCg][C:2.4].
4. **Na acumulação, a alavanca é a renda e o aporte, nunca mais risco.** Até ~45 anos, renda do
   trabalho pesa mais que retorno; 25% da renda investidos é o padrão
   [S:I57R2Lr3mRE][S:1s52GX25UKw][C:9.7].
5. **Na fase de renda, a prioridade é não perder patrimônio.** Gaste só a parte real do que a
   carteira gera, com colchão e fontes diversificadas [S:49qN6OBcjJs][C:9.7].
6. **INSS é piso incerto, não plano.** Risco realista é benefício menor e regras mais duras
   [A:DlmogLszE3A][C:Hangout 06].
7. **Previdência privada é casca tributária: escolha pelo custo total.** Vale pelo diferimento
   do PGBL, pela sucessão e pelo match corporativo [S:Qg2zP2BN2E4][S:s8PNPj26AyY].
8. **Meta escrita, compartilhada e revista todo ano** com a rentabilidade real da carteira
   [C:2.4][S:lxwP6o6pEVY].

## Perguntas antes de aconselhar

Faça estas, no mínimo; a lista completa (32 perguntas) está em
[perguntas-de-diagnostico.md](references/perguntas-de-diagnostico.md).

1. Gasto mensal medido pelos extratos e o que dele some sem trabalho.
2. O que "independência" significa aqui: parar, reduzir jornada, poder de escolha? Em que idade?
3. Patrimônio investido hoje (sem reserva, casa própria e carro), aporte mensal sustentável,
   renda estável ou variável.
4. Há dívida cara, reserva de emergência, seguro para dependentes?
5. INSS: anos de contribuição, média salarial, servidor pré ou pós-Funpresp.
6. Previdência existente: tipo, tabela, taxas, plano corporativo com match e vesting.
7. Declaração completa ou simplificada; renda tributável anual; renda total perto de R$ 600 mil.
8. Dependentes, pais idosos, regime de bens, intenção de deixar herança.

Sem as perguntas 1 e 3, o número e o prazo são chute. Se precisar responder sem as respostas,
o cenário-base usa só o que a pessoa informou, com aporte 0 quando ele não foi dito; renda,
família e aporte não informados não são inventados. Cada variável que falta vira uma tabela de
sensibilidade com 3 valores (ex.: aporte de 0, 5 e 10 mil), nunca um ponto único.

## Procedimento canônico

1. **Pré-requisitos.** Dívida cara quitada ou em plano (`quitacao-dividas`), reserva pronta
   (`reserva-emergencia`), dependentes protegidos (`protecao-familiar-seguros`). Prestações
   acima de 30% da receita: a IF espera [C:2.6].
2. **Meça o gasto.** Extrato, não estimativa; ajuste para a vida sem trabalho (cidade, família
   planejada); some a manutenção dos sonhos; troque o plano de saúde corporativo pelo custo de
   um plano individual na sua faixa etária [S:0euKiWbce3A][C:2.4].
3. **Escolha a taxa de retirada pelo horizonte.** 3,5-4% para IF precoce (40+ anos de
   horizonte); 4-5% para aposentadoria tradicional; 6% só como teto. Critérios em
   [taxa-de-retirada.md](references/taxa-de-retirada.md).
4. **Calcule alvo e prazo com o script** (abaixo), com retorno real líquido de 4% como cenário
   de planejamento, e leia a grade de sensibilidade.
5. **Ajuste o alvo.** Renda passiva garantida (aluguel líquido) abate o gasto; INSS só a partir
   da idade de início, com ponte paga pelo patrimônio; imóvel conta como valor **ou** aluguel,
   nunca os dois. Detalhes em [numero-de-if.md](references/numero-de-if.md). Renda de trabalho
   complementar sai com a subtração escrita: gasto − renda sustentável da carteira = lacuna
   líquida; o bruto equivalente (IR e INSS do autônomo) vai em seguida, separado.
6. **Se não fecha em ~30 anos:** reduza o sonho, o gasto ou aumente a renda e o aporte; troque
   aporte por prazo. Nunca aumente o risco para fechar a conta [S:0euKiWbce3A][S:iWH7kzcS3qQ].
   Para quem ainda constrói renda, fixe também a meta de receita = custo mensal × 4 [C:2.4].
7. **Decida a casca tributária.** PGBL até 12% se a declaração completa reduz o imposto; VGBL
   para quem não deduz ou para sucessão. Tabela: na dúvida, fique na progressiva e adie a opção,
   que pode ser feita até o primeiro resgate ou benefício e é irretratável (Lei 11.053, art. 1º,
   §6º; verificado em 2026-12-27 — reverificar via regras-financeiras-vigentes-br). A regressiva
   compensa quando cada aporte passará de ~6 anos e a renda tributável na aposentadoria tende a
   ficar em 22,5-27,5%
   ([previdencia-privada-pgbl-vgbl.md](references/previdencia-privada-pgbl-vgbl.md)).
8. **Escreva o plano** (alvo, prazo, aporte, taxa, revisão anual) e revise todo ano com a
   rentabilidade real composta da carteira (média só após 5 anos) [S:lxwP6o6pEVY][C:9.6].
9. **Perto da meta, converta para renda.** Antes, avalie a concentração da carteira atual por
   classe (não só a carteira-alvo) e aponte como risco a classe que pese metade ou mais. Depois: provisão de um ano de gasto, colchão de ~10% em
   pós-fixado, títulos com cupom comprados antes de parar, cupons escalonados no ano, FIIs e
   pagadoras diversificados, gasto só da parte real
   ([carteira-de-renda-usufruto.md](references/carteira-de-renda-usufruto.md)).

## Calculadora de IF

Use para transformar gasto, patrimônio e aporte em patrimônio-alvo e prazo. Peça: gasto mensal
atual, patrimônio investido hoje, aporte mensal, retorno real anual esperado (líquido de IR e
custos), renda passiva já garantida e, se quiser fugir do padrão, margem e taxa de retirada.
Anote os dados fora de repositório (ex.: `~/financas/if.txt`).

```bash
python3 scripts/independencia_financeira.py --gasto-mensal 8000 --patrimonio-atual 150000 \
    --aporte-mensal 3000 --retorno-real-anual-pct 4
python3 scripts/independencia_financeira.py --gasto-mensal 8000 --patrimonio-atual 150000 \
    --aporte-mensal 3000 --retorno-real-anual-pct 4 --renda-passiva-mensal 1500 \
    --taxa-retirada-pct 3.5 --margem-pct 25 --json
```

Padrões: margem 20%, retirada 4%, renda passiva 0. Faixas: retirada (0, 20]%, retorno −20 a 30%,
margem 0-200%. Código 2 = entrada inválida (mensagem em stderr).

Como ler: alvo = (gasto × (1 + margem) − renda passiva) × 12 ÷ retirada; prazo por simulação
mensal com aporte constante em reais de hoje. A grade cruza retiradas de 3 a 6% com o retorno
± 2 p.p.: planeje pela linha de 4% e pela coluna mais baixa; a linha de 6% é teto. "nunca
(> 100 anos)" ou prazo acima de ~30 anos pede mudar meta, gasto ou renda. O modelo não tem
sequência de retornos, IR, aporte crescente nem início tardio do INSS; ajustes e exemplos em
[numero-de-if.md](references/numero-de-if.md). Não simula a fase de saque: use a conta de
distribuição em [taxa-de-retirada.md](references/taxa-de-retirada.md).

## Regras de decisão mais importantes

- Se há dúvida entre duas taxas de retirada, **então** use a menor, **porque** errar para mais
  custa anos de trabalho e errar para menos custa o padrão na velhice [S:0euKiWbce3A].
- Se a IF é precoce (40+ anos de horizonte), **então** 4% (× 300 do gasto mensal) ou menos; se
  começa perto dos 65 e aceita consumir principal, até 6% só se a conta de distribuição
  ([taxa-de-retirada.md](references/taxa-de-retirada.md)) com retorno real de 4% mostrar o
  dinheiro durando até ~95-100 anos. A 7%, o patrimônio zera por volta dos 86-87 anos
  [S:K2Y_4jkfTCg].
- Se a renda virá do CDI ou Tesouro Selic, **então** viva de ~metade do rendimento
  líquido de IR ou planeje com Selic de 7-8%, **porque** a taxa cai e o custo de vida não [S:WtlAVPpdkc4].
- Se o ano teve juro real alto, **então** reinvista o excedente; ano ruim, enxugue o gasto
  [S:lxwP6o6pEVY].
- Se a carteira de renda vive "do distribuído", **então** gaste só a parte real: cupom de NTN-B
  sim, cupom de NTN-F e CDI inteiros não, **porque** embutem a inflação [C:9.7].
- Se dividendos são a principal fonte, **então** tenha renda fixa como base e provisão anual,
  **porque** são suspensos nas crises [S:l-nYjy8uc94][S:P2yMS9jzRzo].
- Se a família faz declaração completa, contribui ao INSS/RPPS e está na faixa de 27,5%,
  **então** teste o PGBL até 12% e reinvista a restituição; até ~R$ 60 mil de renda tributável
  anual o PGBL não deduz nada (verificado em 2026-12-27 — reverificar via
  regras-financeiras-vigentes-br).
- Se pode precisar do dinheiro em menos de 4-6 anos, **então** não use a tabela regressiva (35%
  até 2 anos, 30% até 4; verificado em 2026-12-27 — reverificar via
  regras-financeiras-vigentes-br).
- Se a empresa dá match e a pessoa cumprirá o vesting, **então** aceite o plano mesmo mediano
  [S:s8PNPj26AyY]; plano só averbado e caro, não.
- Se já tem previdência de banco sem entender, **então** diagnostique (taxas em cascata, tipo,
  tabela) e prefira portabilidade ao resgate; portabilidade só entre planos do mesmo tipo
  [C:Hangout 03].
- Se o objetivo é sucessão, **então** VGBL ou PGBL com beneficiários atualizados: o ITCMD não
  incide (STF Tema 1214; LC 227/2026), mas aportes em VGBL acima de R$ 600 mil/ano por CPF pagam
  IOF de 5% (verificado em 2026-12-27 — reverificar via regras-financeiras-vigentes-br). Não
  protege da partilha: no divórcio, o saldo em acumulação tende a ser tratado como aplicação
  partilhável conforme o regime de bens, e aportes desproporcionais para afastar herdeiro
  necessário podem ser contestados (não verificado na base; advogado de família).
- Se tem mais de 40 anos e a conta não fecha, **então** trabalhe mais ou aporte mais e fique
  mais conservador, **porque** o objetivo passa a ser não ficar sem nada [S:iWH7kzcS3qQ].

## Guardrails

- Conteúdo educacional, não recomendação individual nos termos da CVM; a decisão é da família.
- Nunca indique ativo, fundo, plano, seguradora ou banco específico como ordem; nomes de
  títulos aparecem só como tipos ou exemplos ilustrativos.
- Dados da família (gasto, patrimônio, previdência, INSS) nunca vão para repositório, issue ou
  gist; sugira pasta privada local, como `~/financas/`.
- Encaminhe a advogado: sucessão com conflito, herdeiro menor, regime de bens, holding,
  revisão de benefício do INSS. A contador: PF × PJ, holding, IR de resgates grandes, IRPFM.
  A planejador CFP: plano integrado quando há várias rendas, empresa, exterior ou patrimônio
  relevante.
- Promessa de renda alta garantida para aposentado ("viva de renda com 2% ao mês"): aplique
  `golpes-e-ofertas-suspeitas` antes de qualquer outra coisa.

## Referências: quando abrir cada uma

- [numero-de-if.md](references/numero-de-if.md): calcular o número (métodos do canal e do curso,
  multiplicadores, perpetuidade), ajustes por renda passiva, INSS e imóveis, uso detalhado do
  script, exemplos.
- [taxa-de-retirada.md](references/taxa-de-retirada.md): escolher a taxa, críticas à regra dos
  4% e à perpetuidade, juro real líquido com IR, retirada ano a ano, consumir o principal.
- [acumulacao-e-prazo.md](references/acumulacao-e-prazo.md): prazo e aporte, planilha do curso,
  tabela FIRE por taxa de poupança, régua por idade, meia-idade, régua de rentabilidade.
- [carteira-de-renda-usufruto.md](references/carteira-de-renda-usufruto.md): transição para a
  renda, provisão anual, carteira rentista do curso e correções, calendário de cupons, impacto
  tributário na renda.
- [inss-base.md](references/inss-base.md): INSS como piso, ponte até o benefício, Funpresp,
  invalidez.
- [previdencia-privada-pgbl-vgbl.md](references/previdencia-privada-pgbl-vgbl.md): regras
  vigentes, PGBL × VGBL, tabelas, teste na declaração, custo em 3 camadas, plano já contratado,
  plano corporativo.
- [sucessao-via-previdencia.md](references/sucessao-via-previdencia.md): previdência fora do
  inventário, ITCMD corrigido, IOF do VGBL, beneficiários, quando chamar advogado.
- [ressalvas-e-casos-especiais.md](references/ressalvas-e-casos-especiais.md): renda baixa,
  autônomo, idade avançada, dependentes, patrimônio pequeno, limites das ferramentas.
- [divergencias-e-posicoes.md](references/divergencias-e-posicoes.md): Sardinha × AUVP × curso
  com a posição mais robusta, evolução no tempo, opiniões com contraponto.
- [numeros-de-referencia.md](references/numeros-de-referencia.md): todos os números do tema com
  fonte e status em 2026-12-27.
- [glossario-if.md](references/glossario-if.md): termos de IF, usufruto e previdência.
- [leituras-e-fontes.md](references/leituras-e-fontes.md): livros indicados pelo curso e lista
  das fontes citadas.

Related: `financas-diagnostico-familiar`, `alocacao-de-carteira`, `renda-fixa-brasil`,
`acoes-analise-fundamentalista`, `fiis-fundos-imobiliarios`, `investimento-exterior-etf`,
`ir-investimentos-pf`, `protecao-familiar-seguros`, `reserva-emergencia`, `quitacao-dividas`,
`orcamento-familiar`, `aumento-de-renda`, `golpes-e-ofertas-suspeitas`,
`regras-financeiras-vigentes-br`.
