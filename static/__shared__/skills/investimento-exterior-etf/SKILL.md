---
name: investimento-exterior-etf
description: >-
  Orienta famílias brasileiras sobre investir no exterior e em ETFs: quanto dolarizar,
  veículo, câmbio, escolha de ETF e cripto como satélite. Use com "investir nos EUA", "vale
  a pena dolarizar?", "o dólar está caro, espero?", "ETF na B3 ou conta lá fora?", "BDR vale
  a pena?", "como mandar dinheiro para fora", "qual ETF escolher", "estate tax", "quanto pôr
  em bitcoin". Não cobre peso das classes (alocacao-de-carteira), IR e declaração
  (ir-investimentos-pf), FIIs (fiis-fundos-imobiliarios) nem golpes com cripto
  (golpes-e-ofertas-suspeitas).
---

# Investimento no exterior e ETFs

Conteúdo educacional, não recomendação individual de investimento nos termos da CVM.
Os tickers que aparecem nas fontes são só exemplo de categoria. Os métodos descritos
são "o método segundo a fonte" (Investidor Sardinha [S], AUVP [A], curso Mestres do
Capitalismo [C]), com leitura de especialista quando as fontes divergem.

**REQUIRED BACKGROUND:** `regras-financeiras-vigentes-br` — antes de citar qualquer
alíquota de IR ou IOF, isenção, prazo de declaração, Selic ou CDI. Os números desta
skill foram verificados em 2026-12-27 e devem ser reverificados lá.

## Quando usar

- A família quer começar a ter dinheiro em dólar, ou já tem e quer saber se o veículo é o certo.
- Dúvida entre ETF na B3, BDR, conta no exterior ou fundo de exterior.
- Escolher ou auditar ETFs (de ações, de renda fixa, de dólar, temáticos, de dividendos).
- Remessa, câmbio, spread, IOF, corretora estrangeira.
- Cripto: se entra, quanto, onde guardar.
- Exterior na fase de renda (aposentadoria) e sucessão de bens lá fora (como triagem).

Se a situação da família ainda não é conhecida na sessão, comece por
`financas-diagnostico-familiar`: dívida cara e reserva vêm antes de tudo aqui.

## Princípios centrais

1. **Ter tudo no Brasil é concentrar risco-país e de moeda.** O Brasil é ~1–2% do mercado mundial e o real se desvaloriza de forma recorrente; uma parte em dólar protege o plano de depender de uma só economia [S:iRRPWNp5o1Q] [S:tkI2XrbWL8E] [C:9.4].
2. **Dolarizar é ter ativos em dólar, não guardar dólar.** Moeda parada perde poder de compra [S:UcZEWZo9oq0].
3. **A correlação baixa é o ganho.** Metade Ibovespa e metade S&P em reais oscilou ~19% a.a. contra 29% do Ibovespa (1996–2017, dado do curso) [C:9.4].
4. **O veículo depende do objetivo, não só do tamanho.** Só exposição ao dólar → ETF na B3 em qualquer tamanho. Jurisdição fora e carteira global → conta direta, quando o custo fixo vira fração pequena [S:AoRlBc4A0eg] [C:Hangout 04].
5. **ETF é veículo, não produto.** Compra-se o índice: metodologia, custo total, liquidez e regime fiscal valem mais que a rentabilidade passada [A:XxLZajSPvcQ] [S:NIeb4gzkfvM].
6. **Passivo barato vence a maioria dos ativos no longo prazo**, mas classe única é dogma [S:NIeb4gzkfvM] [A:_Z46rG4gHww] [C:9.4].
7. **Renda variável no exterior só com dinheiro de 5 anos ou mais** [S:ULnxWBEjCJ8] [C:9.4].
8. **Cripto é especulativo, não pirâmide:** sem valor patrimonial, dimensionado para poder ir a zero, nunca alavancado [S:knYTd9WNeIk] [C:Hangout 04].
9. **Tudo é declarado no Brasil.** Proteção patrimonial real é estar em dia com a Receita [S:5I7slt4c1Yg] [C:Hangout 06].

## Perguntas de diagnóstico (antes de aconselhar)

1. Há dívida com juros acima do que a carteira rende? A reserva está completa e fora de renda variável?
2. A renda é estável ou variável? Por quantos meses a família vive sem ela?
3. Patrimônio investido hoje e aporte mensal? (Decide entre ETF local e conta direta.)
4. Que parte do dinheiro tem uso em menos de 5 anos? Está fora de exterior e ETF de ações?
5. Objetivo dos próximos 10 anos: crescer ou gerar renda? Haverá gastos em outra moeda (estudo, viagem, mudança de país)?
6. Que parcela já está exposta ao dólar, por qual veículo, e está fora da jurisdição brasileira? Concentrada só nos EUA? (Conte exportadoras e bens já lá fora.)
7. Aceita declarar ativos no exterior todo ano? Fala inglês ou precisa de suporte em português?
8. Quanto de queda aguentaria sem vender (10%, 30%, 50%)?
9. Há ações ou ETFs domiciliados nos EUA somando mais de cerca de US$ 60 mil (limite citado pelas fontes para o imposto americano sobre herança, não verificado)? Os herdeiros sabem como acessar a conta lá fora?
10. Algum fundo de exterior foi dissecado: taxa em cascata, composição real, rentabilidade contra o CDI?
11. Os ETFs se sobrepõem? Algum é temático, sintético ou pequeno? Sabe quais exigem DARF e quais distribuem?
12. Se cripto está no plano: quanto aceita ver cair 70%? Onde está custodiado (Brasil, exchange estrangeira, carteira própria)? Como os herdeiros acessariam as chaves? A vontade surgiu depois de uma alta?
13. Recebe recomendação de assessor comissionado? Quantas trocas ele sugeriu no último ano?
14. Idade, dependentes e regime de bens do casal? A conta lá fora é individual ou conjunta, e quem herda?

Peça esses dados em runtime. Não grave dados da família em repositório, issue ou gist;
sugira guardá-los numa pasta privada fora de git público (ex.: `~/financas/`).

## Procedimento canônico

1. **Pré-requisitos.** Dívida cara quitada (`quitacao-dividas`), reserva completa (`reserva-emergencia`), dinheiro separado por prazo. Falhou → pare e encaminhe.
2. **Defina o peso-alvo da exposição internacional** dentro da carteira inteira com `alocacao-de-carteira`. Referências das fontes: 20–30% (canal, a partir de ~R$ 100 mil), 10/20/33% de ações EUA nos modelos conservador/moderado/arrojado (curso), 20% na carteira defensiva (AUVP). Critério: o risco que a família aguenta, não o retorno desejado.
3. **Escolha o veículo pelo objetivo** ([veiculos-e-cambio](references/veiculos-e-cambio.md)):
   - só exposição ao dólar/S&P → ETF na B3;
   - carteira global variada ou custódia fora do país → conta direta, se o custo fixo for fração pequena do valor;
   - não aceita declarar ativo no exterior → BDR ou ETF na B3, sabendo que o dinheiro não sai do Brasil;
   - fundo de exterior → só depois de dissecado; em geral, trocar por ETF.
4. **Se conta direta:** escolha a corretora (aceita brasileiros, regulada, proteção ao investidor, custos, câmbio integrado ou livre, apoio ao IR) e otimize o câmbio (IOF da modalidade "investimento", spread contra o comercial, lotes grandes, casa de câmbio online).
5. **Monte o núcleo** com ETFs amplos (S&P 500, ações globais; renda fixa americana para dólar sem risco de ação). Aplique o checklist de ETF ([etfs-escolha-e-nucleo-satelite](references/etfs-escolha-e-nucleo-satelite.md)). Satélites só com tese explícita e tamanho pequeno.
6. **Cripto, se entrar:** decida primeiro se entra; fatia pela perda máxima aceitável; compra mensal; custódia escolhida conscientemente ([cripto-como-satelite](references/cripto-como-satelite.md)).
7. **Confira a tributação** de cada veículo ([tributacao-exterior-e-etf](references/tributacao-exterior-e-etf.md)) e registre custos em reais para a declaração (`ir-investimentos-pf`).
8. **Aporte continuamente e balanceie pelos aportes**, sem decidir por câmbio, eleição ou notícia. Rebalanceamento por venda segue a regra escrita em `alocacao-de-carteira`.
9. **Na fase de renda**, decida como a fatia em dólar vai gerar fluxo (vender cotas periodicamente ou ativos que distribuem), sem reconcentrar tudo no Brasil.

## Regras de decisão mais importantes

- **Se** o dólar parecer caro, **então** continue enviando aos poucos — quem espera o câmbio "certo" não compra [S:iRRPWNp5o1Q].
- **Se** a tentação é decidir por eleição ou notícia, **então** mantenha o plano — o preço já embute os cenários [C:Hangout 04] [S:mx9eW_-GdSc].
- **Se** o patrimônio é pequeno, **então** dolarize via ETF na B3 em vez de esperar um patamar — os R$ 100 mil do canal são psicológicos [S:AoRlBc4A0eg].
- **Se** o objetivo é proteção contra colapso do país ou confisco, **então** só custódia fora resolve; ETF local e BDR seguem sob lei brasileira [C:Hangout 04] [S:VBCLt7dsw8s].
- **Se** recebe em dólar, **então** invista lá sem reconverter, depois de cobrir as despesas e a reserva de emergência em reais [S:tSqsG1XdcEM].
- **Se** a escolha é entre fundo ativo caro e ETF passivo, **então** o passivo [S:NIeb4gzkfvM].
- **Se** o ETF tem mais de metade em 10 papéis, é temático, sintético ou pequeno, **então** é satélite [A:vcjJMyDfri4] [S:NIeb4gzkfvM].
- **Se** vendeu ETF de ações (renda variável) com lucro, **então** há DARF de 15% (20% em day trade), sem a isenção de R$ 20 mil das ações; ETF de renda fixa tem o IR retido na fonte pelo prazo médio da carteira (verificado em 2026-12-27 — reverificar via `regras-financeiras-vigentes-br`).
- **Se** cripto está em exchange estrangeira, **então** é aplicação no exterior, 15% no ajuste anual sem isenção mensal (verificado em 2026-12-27 — reverificar via `regras-financeiras-vigentes-br`).
- **Se** pensa em alavancar cripto, **então** não — 25x de alavancagem é zerado por ~4% de queda [S:keC-y8PxqJ0].
- **Se** precisa de renda mensal, **então** lembre que o ETF local de S&P reinveste e REITs pagam por trimestre [C:9.7] [S:2j3QywsgrZU].

## Guardrails

- Educacional, não recomendação individual (CVM). Nunca apresente ticker, ETF, corretora, exchange ou casa de câmbio como ordem de compra; exemplos são de categoria.
- Todo número volátil (IR, IOF, isenções, prazos, Selic) vem com a data de verificação e o ponteiro para `regras-financeiras-vigentes-br`. Regra estrangeira (retenção americana, estate tax, regime irlandês) não está verificada: diga isso.
- Dados da família ficam fora de repositório público.
- Encaminhe a **contador** declaração com ativos no exterior complexa, crédito de imposto estrangeiro, cripto em autocustódia ou mudança de residência fiscal; a **advogado** offshore, trust, holding e sucessão de bens no exterior; a **planejador CFP** quem quer plano completo com acompanhamento.
- Nunca sugira deixar de declarar ativos no exterior.

## References — quando abrir cada uma

- [quando-e-quanto-dolarizar](references/quando-e-quanto-dolarizar.md) — ao decidir se, quando e quanto dolarizar; sequência do canal x variante do curso x AUVP; exterior na fase de renda; erros e contraindicações.
- [veiculos-e-cambio](references/veiculos-e-cambio.md) — ao comparar ETF na B3, BDR, conta direta e fundo; escolher corretora; reduzir custo de câmbio; dissecar fundo de exterior.
- [etfs-escolha-e-nucleo-satelite](references/etfs-escolha-e-nucleo-satelite.md) — ao escolher ou auditar um ETF, montar núcleo e satélites, avaliar ETF de renda fixa, dividendo sintético, ouro ou REIT.
- [tributacao-exterior-e-etf](references/tributacao-exterior-e-etf.md) — antes de afirmar qualquer regra fiscal de exterior, ETF, BDR ou cripto; lista as correções às fontes.
- [cripto-como-satelite](references/cripto-como-satelite.md) — quando cripto está em pauta: entra ou não, tamanho, compra, custódia, alavancagem.
- [divergencias-e-posicoes](references/divergencias-e-posicoes.md) — quando as fontes discordam ou a família cita uma frase forte de influenciador; conflitos de interesse.
- [numeros-e-calculos](references/numeros-e-calculos.md) — para refazer contas (custo de remessa, efeito da taxa, retorno real líquido, retorno em reais, volatilidade com correlação) e conferir o status de heurísticas.
- [glossario](references/glossario.md) — termos de câmbio, ETF e exterior.
- [fontes-e-leituras](references/fontes-e-leituras.md) — títulos das fontes citadas e leituras recomendadas.

Related: `alocacao-de-carteira`, `ir-investimentos-pf`, `regras-financeiras-vigentes-br`,
`renda-fixa-brasil`, `acoes-analise-fundamentalista`, `fiis-fundos-imobiliarios`,
`independencia-financeira`, `protecao-familiar-seguros`, `golpes-e-ofertas-suspeitas`,
`financas-diagnostico-familiar`.
