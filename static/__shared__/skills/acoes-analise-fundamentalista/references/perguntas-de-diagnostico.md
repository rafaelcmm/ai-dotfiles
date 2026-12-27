# Perguntas de diagnóstico completas (ações)

Quando abrir: na primeira conversa sobre ações com uma família, ou ao revisar uma carteira
existente. As perguntas essenciais estão no SKILL.md; esta é a lista completa. Peça os dados
em tempo de execução e sugira guardá-los fora de repositório público (por exemplo, numa
pasta privada como `~/financas/`). Não grave valores da família em nenhum arquivo do
repositório.

## Sumário

- [Base financeira](#base-financeira)
- [Perfil e comportamento](#perfil-e-comportamento)
- [Método e carteira atual](#método-e-carteira-atual)
- [Dividendos, renda e impostos](#dividendos-renda-e-impostos)
- [Custos, corretora e sucessão](#custos-corretora-e-sucessão)

## Base financeira

1. Qual é o custo essencial mensal da família, e há reserva de 6 meses (12 se a renda é
   variável) em liquidez acessível, inclusive fora do horário bancário?
2. Existe dívida com juro acima do retorno esperado das ações (cartão, cheque especial,
   crédito pessoal), ou nome negativado?
3. Quanto sobra por mês, de forma recorrente, e que percentual da renda é isso?
4. Qual é o horizonte do dinheiro que iria para ações? Parte dele tem destino antes de 10
   anos? Antes de 5?
5. A renda do trabalho é estável (servidor, CLT sólido) ou variável (autônomo, empresário,
   comissão, depende do corpo)? Há seguro de vida e invalidez se houver dependentes?

## Perfil e comportamento

6. Que queda do patrimônio de longo prazo a família aguenta sem perder o sono nem mudar
   planos: 10%, 30%, 50%? Que nota de 0 a 10 se dá? A resposta foi dada num momento calmo?
7. Existe alocação-alvo escrita entre classes, testada contra a maior queda histórica, e
   regra de rebalanceamento escrita? (Se não, `alocacao-de-carteira` antes.)
8. Em que setor trabalham os membros da família? A carteira está concentrada nesse setor ou
   no Brasil?
9. Com que frequência olham cotação? Já venderam na queda, compraram depois de forte alta
   ou mudaram a alocação dizendo que "o perfil mudou"?
10. Quanto tempo por mês estão dispostos a dedicar a ler balanços?

## Método e carteira atual

11. Há critérios de seleção escritos antes das compras, ou um método quantitativo seguido
    sem exceções? Conseguem explicar em 30 segundos por que têm cada ação?
12. Se usam ranking, seguem as primeiras colocadas mesmo quando assustam? Sabem quanto de
    imposto e corretagem a troca trimestral gera?
13. Qual é o peso máximo definido por ação, e alguma posição já passou dele?
14. Quantas ações, de quantos setores e países? São pelo menos 15? Há pares correlacionados
    (banco e seguradora do mesmo grupo, controladora e controlada, ação e ETF que a contém)?
15. As ações têm tag along de 100% ou 80%? Há PN comprada sem comparar com a ON?
16. Há posições ilíquidas, small caps sem lucro ou IPOs recentes com peso relevante? Alguma
    posição é grande perto do volume diário da ação?

## Dividendos, renda e impostos

17. A família está em acumulação ou usufruto? Se usufruto, qual é o gasto anual a cobrir e há
    provisão de um ano?
18. Os proventos estão sendo reinvestidos ou gastos?
19. Quais são os proventos por ano e por empresa? Alguma paga mais de R$ 50 mil por mês, ou a
    renda total passa de R$ 600 mil por ano (retenção de 10% e imposto mínimo; números
    verificados em 2026-12-27 — reverificar via `regras-financeiras-vigentes-br`)?
20. Para viver de renda: o patrimônio foi calculado pela regra dos 4%, por yield conservador
    ou por perpetuidade? Com que taxa real líquida, e o que acontece com 2 a 3 pontos a menos?
21. A renda mensal planejada depende só de dividendos de ações, ou combina títulos com cupom
    em datas diferentes e cerca de 15 FIIs? A fatia de exterior está num ETF que não
    distribui?
22. As vendas mensais de ações passam de R$ 20 mil (fim da isenção no mês)? Há prejuízos
    acumulados a compensar? (Apuração em `ir-investimentos-pf`.)
23. Há uma fatia permanente em pós-fixado ou caixa para aproveitar quedas sem vender ações?

## Custos, corretora e sucessão

24. Quanto pagam em taxas (fundos, assessoria, fundo de fundos, COE)? Algum fundo passa dos
    tetos de referência? O assessor recebe rebate ou liga sugerindo trocas?
25. A corretora tem cadastro na CVM? Há dinheiro parado no caixa dela? A custódia é cobrada
    como percentual?
26. Algum herdeiro ou cônjuge sabe onde está a carteira e em quais corretoras? (Sucessão em
    `protecao-familiar-seguros`.)
27. Em nome de quem está cada conta e qual é o regime de bens do casal? O outro cônjuge
    concorda com o risco assumido? (Meação, inventário e planejamento sucessório em
    `protecao-familiar-seguros`; dúvida jurídica, a advogado.)
