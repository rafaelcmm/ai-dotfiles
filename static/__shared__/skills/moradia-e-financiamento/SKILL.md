---
name: moradia-e-financiamento
description: >-
  Decisão de moradia e financiamento imobiliário no Brasil: alugar ou comprar, teto de
  parcela, sistema de amortização, FGTS, MCMV, consórcio e portabilidade. Use em "comprar ou
  alugar?", "aluguel é jogar dinheiro fora?", "SAC ou Price?", "amortizo ou invisto?", "uso
  meu FGTS?", "compro na planta?", "consórcio de imóvel compensa?", "trocar o financiamento
  de banco". Não cobre dívidas de consumo (quitacao-dividas), carro (orcamento-familiar),
  FIIs (fiis-fundos-imobiliarios) nem IR de aluguel ou ganho de capital
  (ir-investimentos-pf).
---

# Moradia e financiamento

Decisão de onde morar e como pagar por isso: a maior compra da vida da maioria das famílias e o
contrato mais longo que vão assinar. O erro típico não é de conta, é de enquadramento: comparar
cenários com dinheiro diferente, decidir pela parcela, ou decidir antes de a fase de vida
permitir.

## Quando usar

- Alugar × comprar, alugar e investir × financiar, ou vender a casa para morar de aluguel.
- Escolha de sistema (SAC/Price), indexador, prazo, entrada, uso do FGTS, MCMV.
- Financiamento já contratado: amortizar ou investir a sobra, reduzir prazo ou parcela,
  portabilidade para outro banco.
- Imóvel na planta, pronto ou construir; consórcio de imóvel oferecido pelo banco.

**REQUIRED BACKGROUND:** `regras-financeiras-vigentes-br` — antes de citar Selic, IPCA, TR,
tabela de IR, limites do FGC, regras de MCMV, FGTS ou SFH, consulte-a e cite a data de
verificação. Números desta skill trazem "(verificado em 2026-12-27 — reverificar via
regras-financeiras-vigentes-br)".

Se a situação da família ainda não é conhecida na sessão, rode antes o diagnóstico de
`financas-diagnostico-familiar`: dívida cara em aberto ou ausência de reserva muda a resposta
de qualquer pergunta desta skill.

## Princípios centrais

1. **Fase de vida antes da taxa de juros.** Família definida, carreira madura e cidade onde se
   pretende ficar são pré-requisitos para comprar; sem eles, alugar e investir [S:JSFGOyw89Z0]
   [A:RAapILY2qFE]. Todas as fontes concordam que o jovem incerto aluga.
2. **Mesmo dinheiro nos dois cenários.** Quem aluga investe entrada, custos e a diferença
   parcela − aluguel; quem financia investe a sobra quando o aluguel passa a parcela. Sem isso,
   a comparação é inválida [S:5CvA2PQscO4] [S:pEtCF3AkZ7M].
3. **Custo efetivo, nunca parcela nem taxa nominal.** O CET é a medida; escolher pela menor
   parcela alonga o prazo e multiplica juros [S:KXz3eA1bqIk].
4. **Moradia é custo fixo.** Parcela ou aluguel puro até 20 a 25% da renda líquida; soma das
   prestações, moradia incluída, até 30% da receita [S:dOmFFOecZG8] [C:2.6].
5. **O não financeiro entra na decisão, explicitamente.** Segurança, filhos, não ser despejado:
   os especialistas consultados admitem que isso pode justificar comprar mesmo quando a planilha
   favorece o aluguel por pouco [S:0VnHw53dUgo] [C:Hangout 06]. Ao usuário, diga a ideia em
   linguagem própria; não cite "as fontes".
6. **Amortizar ou investir é spread, filtrado por perfil.** CET acima do rendimento líquido →
   amortize. Abaixo → investir só com disciplina. Casa única de família de classe média →
   quite, depois de ter a reserva [S:qDE-vn1XugI] [C:Hangout 06].
7. **Decisão irreversível pede espera e teste do pior cenário** (desemprego, doença): se ele
   quebra a família, não compre [S:Dma8Akr0OJw].

## Perguntas de diagnóstico (antes de aconselhar)

1. Família definida? Filhos ou planos? Carreira estável? Quantos anos pretendem ficar nesta
   cidade e bairro?
2. Renda estável (não a recente) e tipo: CLT, servidor, autônomo, PJ? Como se comprova?
   Casados ou em união estável? Qual o regime de bens, e quem vai compor a renda?
3. Entrada + ITBI e cartório guardados **além** da reserva de emergência? FGTS disponível e
   há quanto tempo de contribuição? Há dívida cara em aberto (→ `quitacao-dividas` primeiro)?
4. Quanto custa o aluguel de um imóvel equivalente na região? Há caso documentado de
   valorização de uns 10 anos ali?
5. Quanto da renda líquida já vai para prestações, incluindo parcelas do cartão?
6. Já existe financiamento? CET, sistema, indexador, saldo, parcelas restantes; já cotou
   portabilidade; amortizações foram por prazo ou parcela?
7. Se a principal renda parar 6 meses, com que dinheiro a parcela segue paga?
8. Imóvel na planta? Construtora com quantas entregas na cidade? A família aguenta INCC e juros
   altos na entrega? Se for para alugar, quantos meses sem aluguel durante a obra?
9. Há despesa concorrente grande (festa de casamento, carro) disputando a entrada?
10. Há consórcio ativo ou oferecido? Quanto da taxa já foi cobrado, qual o reajuste, quem ganha
    comissão?

## Procedimento canônico

1. **Pré-condições.** Sem dívida cara em aberto e com reserva de emergência formada
   (`reserva-emergencia`). Sem entrada e custos guardados fora da reserva → alugue e acumule;
   pare aqui.
2. **Filtro de vida.** Aplique as três perguntas (família definida, carreira acima da metade do
   potencial, bairro que serviria de refúgio por anos). Qualquer "não" → alugar e investir é o
   padrão; registre o motivo e reavalie quando a resposta mudar.
3. **Teto.** Primeira parcela (SAC é a maior) até 25% da renda líquida e prestações totais até
   30%. Estourou → reduza o valor do imóvel, nunca estique o orçamento nem pegue empréstimo
   para a entrada. Plano de acumular a entrada: o prazo usa o aporte declarado nas premissas,
   a meta aparece com 20% e com 30% de entrada, e todo teto financiável vem junto com o preço
   do imóvel e a entrada correspondentes.
4. **Colete dados reais** (pergunte ao usuário; não invente): preço, entrada, custos de
   compra em %, CET e sistema da simulação do banco, aluguel equivalente, índice de reajuste,
   valorização local, rendimento líquido de longo prazo, horizonte de permanência.
5. **Rode a comparação com orçamento igual:**
   `python3 scripts/alugar_vs_financiar.py comparar ...` (todas as flags e a leitura em
   [calculadoras-moradia.md](references/calculadoras-moradia.md)). Leia a tabela de
   sensibilidade, não só o cenário base. Todo número de parcela, juros ou percentual citado na
   resposta vem de uma execução de script feita nesta conversa, com as mesmas premissas de
   seguro e taxas; para uma variante (outro CET, outro preço), rode o script de novo.
6. **Interprete.** Sinal da diferença que troca dentro da sensibilidade → a conta não decide;
   decidem fase de vida e fatores não financeiros. Mês da virada além do tempo que pretendem
   morar → favorece alugar. Vantagem do inquilino só existe se a diferença for investida todo
   mês: pergunte se isso vai acontecer.
7. **Estruture o crédito** se a decisão for comprar: SAC, indexador TR ou prefixado, CET
   comparado em mais de um banco, FGTS na entrada se elegível, MCMV se enquadrar, composição de
   renda só com quem é de total confiança. Mostre `tabela` em SAC e PRICE com os mesmos dados.
8. **Planeje a gestão do contrato:** amortizações extraordinárias reduzindo prazo, com 13º,
   bônus e FGTS, depois da reserva; revisão da taxa e portabilidade a cada ciclo de queda de
   juros.
9. **Registre a decisão** com premissas e data, guardada fora de repositório público.

Para financiamento já contratado, comece no passo 8 e use `amortizar` (abaixo).

## Regras de decisão mais importantes

- Sem entrada e custos → alugue [S:pEtCF3AkZ7M].
- Jovem, solteiro ou incerto sobre cidade e carreira → alugue e invista [S:JSFGOyw89Z0]
  [A:RAapILY2qFE].
- Família formada, renda estável, intenção de ficar → casa própria é prioridade mesmo com a
  planilha levemente a favor do aluguel [S:0VnHw53dUgo] [A:8CitXBnyi3M].
- Muito capital ou imóvel caro em relação ao aluguel → alugar tende a vencer [S:Glru1zkyS40].
- Enquadra no MCMV, cumpre as pré-condições e passa no filtro de vida → financiar tende a
  vencer (crédito subsidiado); confira faixas, inclusive a de classe média, no site oficial
  [S:fk3a0N6fl_M].
- Na dúvida, SAC; Price só para quem precisa de parcela fixa ou prazo curto [S:J6sjmko5Kv0].
- Amortização extraordinária → reduzir prazo, salvo se a parcela atual estoura o teto
  [S:KXz3eA1bqIk].
- 13º ou bônus sem reserva formada → reserva primeiro [C:Hangout 06].
- Corte pequeno da Selic → não espere financiamento mais barato; o crédito longo segue juros
  futuros [A:8CitXBnyi3M].
- Planta → só construtora com histórico local, sem pressa e com folga para juros altos na
  entrega; com urgência, compre pronto [S:ZkU9yCbq_T0] [S:QIHMZ_hdZEs].
- Consórcio → poupar a mesma parcela domina; nunca como investimento ou "alavancagem"
  [S:2x56TTArFHk] [C:Hangout 01].
- Único imóvel da família → não venda para viver de renda pagando aluguel [S:fGxKY9sYc-U].

## Amortizar ou investir: como rodar

```bash
python3 scripts/alugar_vs_financiar.py amortizar --saldo-devedor <R$> --juros-anual-pct <CET> \
  --meses-restantes <n> --sistema SAC --valor-extra <R$> \
  --rendimento-liquido-anual-pct <líquido de IR> --modo prazo
```

Peça saldo e parcelas restantes do extrato do banco, o CET do contrato (em contrato TR + x%,
passe ao script x mais a TR anualizada vigente; o CET impresso no contrato usou a TR da data de
assinatura) e o rendimento líquido de IR de uma aplicação de risco e liquidez comparáveis. Decida pelo spread e pelos valores
futuros no mesmo horizonte, que o script calcula; "juros economizados" e "rendimento" não se
comparam diretamente. Depois aplique o filtro de perfil e a regra da reserva. Para o
cronograma de um contrato: `python3 scripts/alugar_vs_financiar.py tabela --valor-financiado
<R$> --juros-anual-pct <CET> --meses <n> --sistema SAC --seguro-taxas-mensal <R$>`. Toda taxa é
entrada obrigatória; o script não embute projeção. Código 2 = entrada inválida, mensagem em
stderr.

## Guardrails

- **Conteúdo educacional, não recomendação individual de investimento (CVM).** Apresente
  cenários e critérios; a decisão é da família.
- Nunca indique banco, construtora, fundo, administradora de consórcio ou produto específico
  como ordem; exemplos são ilustrativos.
- Não invente aluguel, valorização ou CET: peça os números ou mostre a sensibilidade.
- **Dados da família** (renda, saldo devedor, contratos, CSV do cronograma) nunca vão para
  repositório, issue ou gist; sugira uma pasta privada como `~/financas/`.
- Encaminhe a **advogado** distrato e atraso de obra na planta, contrato de compra e venda,
  inventário ou partilha do imóvel, retomada por alienação fiduciária e questões de bem de
  família; a **contador** IR sobre ganho de capital na venda, carnê-leão de aluguel e
  comprovação de renda de autônomo (Decore); a **planejador CFP** quando a decisão envolver
  patrimônio alto, sucessão ou vários imóveis.
- Números de MCMV, SFH, FGTS e entrada não estão verificados em fonte primária: diga isso e
  mande conferir no site oficial antes de qualquer decisão.

## References — quando abrir cada uma

- [alugar-ou-financiar.md](references/alugar-ou-financiar.md) — ao decidir alugar × comprar ou
  vender a casa: método completo, regras por perfil, números, divergências Sardinha × AUVP ×
  curso, evolução das posições, opiniões com contraponto.
- [sac-price-cet-amortizacao.md](references/sac-price-cet-amortizacao.md) — ao escolher sistema
  e indexador, comparar CET, decidir amortizar ou investir, escolher prazo × parcela ou pedir
  portabilidade.
- [condicoes-do-credito-mcmv-fgts.md](references/condicoes-do-credito-mcmv-fgts.md) — ao
  dimensionar entrada e custos, checar MCMV, FGTS, SFH, composição ou comprovação de renda,
  ciclo de juros, e onde guardar a entrada até a compra.
- [planta-pronto-ou-construir.md](references/planta-pronto-ou-construir.md) — quando o imóvel
  em vista é na planta ou a família pensa em construir.
- [consorcio-de-imovel.md](references/consorcio-de-imovel.md) — quando alguém oferece ou a
  família já tem consórcio imobiliário.
- [calculadoras-moradia.md](references/calculadoras-moradia.md) — antes de rodar qualquer
  subcomando: entradas, exemplos, leitura da saída, limites do modelo, contas de bolso.
- [glossario-moradia.md](references/glossario-moradia.md) — para explicar um termo ao usuário.
- [fontes-e-leituras.md](references/fontes-e-leituras.md) — para resolver uma citação [S:] [A:]
  [C:] ou indicar leitura.

Related: `financas-diagnostico-familiar`, `quitacao-dividas`, `reserva-emergencia`,
`orcamento-familiar`, `renda-fixa-brasil`, `fiis-fundos-imobiliarios`,
`independencia-financeira`, `protecao-familiar-seguros`, `ir-investimentos-pf`,
`golpes-e-ofertas-suspeitas`, `aumento-de-renda`, `regras-financeiras-vigentes-br`.
