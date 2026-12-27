# Calculadoras de moradia: uso, entradas e leitura da saída

Como rodar `scripts/alugar_vs_financiar.py`, de onde tirar cada entrada, como ler a saída e
o que o modelo não captura. Inclui as contas de bolso do curso. Rode a partir do diretório da
skill; o script é Python 3 stdlib e importa `financiamento.py` e `analise_moradia.py` do mesmo
diretório. Saída 0 em sucesso; 2 com mensagem em stderr para entrada inválida. `--json` em
qualquer subcomando emite o resultado estruturado.

## Sumário

1. [Regras comuns às entradas](#regras-comuns-as-entradas)
2. [tabela: cronograma SAC ou Price](#tabela-cronograma-sac-ou-price)
3. [comparar: alugar e investir × financiar](#comparar-alugar-e-investir--financiar)
4. [amortizar: amortizar × investir uma sobra](#amortizar-amortizar--investir-uma-sobra)
5. [O que o modelo não captura](#o-que-o-modelo-nao-captura)
6. [Contas de bolso do curso](#contas-de-bolso-do-curso)

## Regras comuns às entradas

- **Toda taxa de mercado é parâmetro obrigatório**; nada vem embutido. Peça os números do
  usuário (contrato, simulação do banco, anúncios da região) e, para Selic, IPCA e TR, use
  `regras-financeiras-vigentes-br` com a data de verificação.
- Taxas são **efetivas anuais em %**; o script converte para mensal equivalente
  ((1 + a)^(1/12) − 1). Não passe taxa nominal mensal × 12.
- **Seja coerente: tudo nominal ou tudo real.** Como juros do contrato são nominais, o padrão
  é nominal para tudo (reajuste do aluguel, valorização, rendimento). Contrato TR + x%: some a x a TR
  anualizada (0,1686% a.m. ≈ 2,0% a.a. em dez/2026; reverificar).
- **Rendimento líquido** = taxa bruta menos IR regressivo do prazo (tabela em
  `renda-fixa-brasil`; verificar via regras-financeiras-vigentes-br).
- Dados da família ficam fora de repositório público; se o usuário quiser guardar o CSV, sugira
  uma pasta privada (por exemplo `~/financas/`).

## tabela: cronograma SAC ou Price

```bash
python3 scripts/alugar_vs_financiar.py tabela --valor-financiado 400000 \
  --juros-anual-pct 11 --meses 360 --sistema SAC --seguro-taxas-mensal 150 \
  --csv ~/financas/cronograma.csv
```

- Entradas: valor financiado (preço − entrada), CET ou taxa efetiva anual, prazo em meses,
  sistema, seguros MIP/DFI + taxa de administração mensais (do contrato ou da simulação).
- Saída: taxa mensal equivalente, primeira e última parcela (com seguros), total de juros e
  total pago; o CSV (`;` e vírgula decimal) só é gravado em arquivo novo (o script recusa
  sobrescrever um existente) e traz mês, prestação, juros, amortização,
  seguros, total e saldo.
- Leitura: compare a **primeira parcela** com 25% da renda líquida e some às outras prestações
  (alarme em 30%). Rode SAC e PRICE com os mesmos dados para mostrar a parcela inicial, a
  velocidade de queda do saldo e o total pago. Com a mesma taxa, a diferença de juros totais vem
  de devolver o capital mais devagar, não de um custo maior; compare CET e risco, não o total de
  juros. Seguro tratado como fixo é aproximação: na prática o MIP muda com idade e saldo.
- Exemplo ilustrativo (R$ 400 mil, 11% a.a., 360 meses, SAC, R$ 150 de seguros): primeira
  parcela ≈ R$ 4.755, última ≈ R$ 1.271, juros ≈ R$ 631 mil, total ≈ R$ 1,08 milhão — total
  pago acima de 2× o financiado, como diz o curso [C:Hangout 02].

## comparar: alugar e investir × financiar

```bash
python3 scripts/alugar_vs_financiar.py comparar --preco-imovel 500000 --entrada 100000 \
  --custos-compra-pct 4 --juros-anual-pct 11 --aluguel-inicial 2000 \
  --reajuste-aluguel-anual-pct 4 --valorizacao-imovel-anual-pct 4 \
  --rendimento-liquido-anual-pct 9 --meses 360 --sistema SAC --horizonte-anos 30
```

- **Antes de rodar, confira a viabilidade:** entrada + custos de compra precisam caber no
  patrimônio depois de separar a reserva de emergência. Se não cabem, rode também o cenário
  viável, com preço = caixa livre ÷ (entrada% + custos%), e diga na resposta qual dos dois é
  hipotético.
- Entradas a pedir: preço; entrada; ITBI + cartório + registro em % do preço; CET; aluguel de
  imóvel **equivalente** na região; reajuste anual esperado (IGP-M ou IPCA; teste 4 a 5% além
  da média histórica); valorização medida localmente; rendimento líquido de longo prazo
  (nunca a Selic do dia); prazo; sistema; horizonte (ao menos o tempo que pretendem morar).
- Regra de orçamento igual embutida: o inquilino investe entrada + custos no mês 0 e, a cada
  mês, parcela − aluguel quando positiva; o comprador investe aluguel − parcela quando positiva
  e, depois de quitar, o aluguel inteiro. Aluguel reajustado em degrau a cada 12 meses.
- Saída: valor financiado, custos, primeira parcela (sem seguros), patrimônio de cada lado no
  horizonte, diferença (comprador − inquilino), **mês da virada** (início da vantagem final do
  comprador; ausente se ele termina atrás) e tabela de sensibilidade com valorização e
  rendimento a ±2 p.p.
- Leitura:
  - Diferença pequena perto da do cenário base, que troca de sinal na sensibilidade → a conta
    não decide; decidem fase de vida e fatores não financeiros.
  - Sinal estável em toda a tabela → a planilha favorece claramente um lado; ainda assim, o
    lado "alugar" só se realiza se a diferença for de fato investida todo mês.
  - Mês da virada muito distante do tempo de permanência pretendido → favorece alugar.
  - Com vários cenários rodados (CET, preço, rendimento), descreva o mês da virada de cada um,
    um por um. Não generalize um cenário para a faixa inteira.
  - No exemplo acima o inquilino termina à frente com 9% líquido, mas o comprador vence com 7%
    de rendimento ou 6% de valorização: resultado sensível, típico do debate.

## amortizar: amortizar × investir uma sobra

```bash
python3 scripts/alugar_vs_financiar.py amortizar --saldo-devedor 300000 \
  --juros-anual-pct 11.5 --meses-restantes 300 --sistema SAC --valor-extra 20000 \
  --rendimento-liquido-anual-pct 10 --modo prazo
```

- Entradas: saldo devedor e parcelas restantes (extrato do banco), **CET** do contrato,
  sistema, sobra disponível (que não seja a reserva), rendimento líquido comparável e modo
  (`prazo` encurta o contrato mantendo parcela na Price ou amortização na SAC; `parcela` mantém
  o prazo e reduz a prestação).
- Saída: parcela atual e nova, prazo novo, juros economizados, rendimento de investir, **valor
  futuro dos dois caminhos no mesmo horizonte** (economias de parcela reinvestidas ao
  rendimento), spread CET − rendimento e decisão (`amortizar`, `investir`, `indiferente`).
- Leitura: decida pelo spread e pelos valores futuros, **não** comparando "juros economizados"
  com "rendimento" (estão em datas e bases diferentes). A decisão do script é só a matemática:
  aplique depois o filtro de perfil (casa única de família de classe média → quitar) e a regra
  da reserva primeiro (ver `sac-price-cet-amortizacao.md`). Rode `--modo prazo` e
  `--modo parcela` para mostrar quanto juro a escolha do modo custa.

## O que o modelo não captura

- Condomínio, IPTU, manutenção e reformas do comprador (some à parcela ou reduza a
  valorização); seguros MIP/DFI no `comparar`.
- Custos de venda futura (corretagem, IR sobre ganho de capital) e liquidez do imóvel.
- Risco de despejo, mudança de cidade, estabilidade dos filhos: fatores não financeiros.
- Taxas constantes por décadas; a sensibilidade é a defesa contra essa simplificação.
- Disciplina: o cenário do inquilino supõe que toda diferença é investida, o que o próprio
  curso reconhece que pouca gente faz [C:Hangout 04].

## Contas de bolso do curso

- **Juro real:** (1 + nominal) ÷ (1 + inflação) − 1; subtrair é só aproximação [C:Hangout 07].
- **Amortização na SAC:** valor extra ÷ amortização mensal = parcelas finais eliminadas; os
  juros evitados são os dessas parcelas [C:Hangout 04].
- **IR em renda fixa curta:** rendimento × alíquota regressiva; R$ 100 em até 180 dias perdem
  R$ 22,50 [C:Hangout 10].
- **Custo de oportunidade em liberdade financeira:** cada real de parcela permanente aumenta o
  custo de vida e, portanto, o patrimônio-meta (custo anual ÷ 4 a 6% real) [C:2.6]; detalhe em
  `independencia-financeira`.
- **Mapa de dívidas com a parcela nova:** prestação total ÷ receita média > 30% = fora de
  controle [C:2.6]; planilha completa em `quitacao-dividas`.
