# Estratégias de quitação: ordem de ataque, troca de dívida e simulação

Como escolher a ordem em que as dívidas são pagas, quando trocar dívida cara por barata,
quanto da renda destinar, se a reserva entra na quitação, e como rodar e ler o simulador
`scripts/quitacao_dividas.py`. Fontes: [S:id] Investidor Sardinha, [A:id] AUVP, [C:aula] curso.

## Sumário

1. Princípios que governam a ordem
2. Avalanche e bola de neve
3. Rodar o simulador
4. Ler a saída do simulador
5. Troca de dívida cara por barata
6. Quanto destinar e por quanto tempo
7. Quitar com investimento ou com a reserva
8. Dívida barata: quitar ou manter investido
9. Erros comuns

## 1. Princípios que governam a ordem

- **Velocidade de crescimento, não tamanho.** Agiota, cheque especial e rotativo vêm antes de
  tudo; financiamento de imóvel ou carro vem por último [S:EahzFpCcTr8] [S:eTN90061mwI]
  [S:i4vfcCxp9I8]. O curso usa a mesma ordem, medida pelo CET de cada linha [C:2.1].
- **Nenhum investimento acessível rende o que as linhas caras cobram**, então investir com
  elas abertas é perder dinheiro com certeza [S:EahzFpCcTr8] [A:fztNSU1GNWs] [A:x34UK8AcKD0].
- **Parar de cavar vem antes de qualquer estratégia:** cancelar ou bloquear cartões e o
  limite do cheque especial; quem não enxerga o dinheiro no cartão saca o valor da semana e
  paga em espécie [S:eTN90061mwI] [S:i4vfcCxp9I8]. O curso cita estudo (sem referência,
  não verificado) em que contas no cartão saíram cerca de 57% maiores que em dinheiro
  [C:Hangout 01].
- **Risco além do custo:** a dívida com bem em garantia sobe na fila entre as atrasadas, e a
  do agiota vai ao topo por risco físico (ver `inventario-e-triagem.md`).

## 2. Avalanche e bola de neve

Os nomes não aparecem nas fontes; as duas são estratégias clássicas da literatura de finanças
pessoais (conhecimento geral). A ordenação "maior CET primeiro" das fontes é a avalanche.

| | Avalanche | Bola de neve |
|---|---|---|
| Alvo do excedente | dívida de maior juro | dívida de menor saldo |
| Custo total | mínimo (matematicamente ótima) | igual ou maior |
| Vitórias rápidas | podem demorar | primeira quitação cedo |
| Serve a | quem segue um plano com disciplina | quem precisa de motivação, muitas dívidas pequenas |

Mecânica comum: paga-se o mínimo de todas, todo o excedente vai para a dívida-alvo, e a
parcela da dívida quitada passa a engrossar o excedente seguinte (efeito cascata).

**Atenção ao termo.** Nas fontes, "bola de neve" também designa a dívida que cresce por juros
sobre juros [C:2.1]. Ao falar com a pessoa, diga "estratégia bola de neve" para não confundir.

**Regra de decisão (leitura de especialista).**
- Padrão: avalanche, porque é a ordem das três fontes e a mais barata.
- Use bola de neve se o simulador mostrar diferença pequena de juros (por exemplo, menos que
  uma parcela mensal do orçamento) **e** a pessoa já abandonou planos antes, ou há várias
  dívidas pequenas que somem em poucos meses. Motivação que mantém o plano vale mais que juros
  economizados num plano abandonado.
- Nunca use bola de neve para deixar rotativo, cheque especial ou agiota para depois de uma
  dívida barata e pequena: a diferença de juros aí é grande. Rode o simulador e mostre o número.
- Dívida com garantia em atraso ou agiota: trate antes das duas regras.

## 3. Rodar o simulador

Pré-requisitos (pedir à pessoa): para cada dívida, um nome curto, o **valor atualizado** para
quitar hoje, os **juros mensais efetivos em %** e a **parcela mínima** (ou parcela contratada);
e o **orçamento mensal total** para dívidas (soma dos mínimos mais o excedente que a família
consegue destinar). Para cartão (rotativo ou parcelamento de fatura), acrescente
`teto_encargos`: valor original da dívida menos os juros e encargos já cobrados. É o quanto o
banco ainda pode cobrar pelo teto de 100% (regra e fonte em `linhas-de-credito-e-tetos.md`).

Grave o arquivo fora de qualquer repositório, por exemplo `~/financas/dividas.json`:

```json
[
  {"nome": "cheque-especial", "saldo": 1500, "juros_mensal_pct": 7.9, "parcela_minima": 150},
  {"nome": "cartao-parcelado", "saldo": 4000, "juros_mensal_pct": 7, "parcela_minima": 300,
   "teto_encargos": 4000},
  {"nome": "emprestimo-pessoal", "saldo": 9000, "juros_mensal_pct": 3.5, "parcela_minima": 400}
]
```

```bash
python3 scripts/quitacao_dividas.py ~/financas/dividas.json --orcamento 1200
python3 scripts/quitacao_dividas.py ~/financas/dividas.json --orcamento 1200 --estrategia avalanche
python3 scripts/quitacao_dividas.py ~/financas/dividas.json --orcamento 1200 --json
python3 scripts/quitacao_dividas.py ~/financas/dividas.json --orcamento 900 --max-meses 120
```

- `--estrategia`: `avalanche`, `bola-de-neve` ou `ambas` (padrão).
- `--max-meses`: limite da simulação, 1 a 1200 (padrão 600).
- `teto_encargos` é opcional; ausente ou `null` significa dívida sem teto.
- Entrada inválida (JSON malformado, nome repetido, saldo ≤ 0, juros fora de 0 a 50% a.m.,
  teto negativo)
  sai com código 2 e mensagem em stderr. Juros acima de 50% a.m. quase sempre é taxa anual
  digitada no campo mensal: converta com (1 + anual)^(1/12) − 1.

Rode também cenários: orçamento atual, orçamento com o excedente de uma venda de bem ou corte
(ver `dinheiro-rapido-curto-prazo.md`), e o cenário depois de uma troca de dívida (a dívida
nova com a taxa e a parcela da proposta).

## 4. Ler a saída do simulador

- `ALERTA: orçamento (...) menor que a soma dos mínimos`: o plano não fecha; alguma dívida
  entra em atraso. Sinal de regime descontrolado: volte à triagem e aos caminhos formais
  (`inadimplencia-e-protecao-legal.md`) ou a renegociação, em vez de escolher estratégia.
- `ALERTA: <dívida>: mínimo (...) não cobre os juros do mês`: pagar só o mínimo não reduz o
  saldo. Essa dívida precisa de excedente imediato, troca ou renegociação.
- `Meses até quitar`, `Total de juros pagos`, `Total pago` e a ordem de quitação por mês, para
  cada estratégia.
- `== Comparação ==`: juros economizados e meses a menos com a avalanche. Diferença zero é
  comum quando a menor dívida é também a mais cara.
- `<dívida>: teto legal de encargos atingido no mês N; sem juros depois`: a partir desse mês a
  dívida só amortiza. A avalanche continua ordenando pela taxa contratada.
- `ALERTA: não quita dentro de N meses; saldo restante ...`: com esse orçamento a dívida não
  termina. Aumente o orçamento, troque a dívida ou vá para a triagem de impagável.

**Limites do modelo, que mudam a leitura:**
- Juros fixos e compostos todo mês. O teto de 100% do cartão só entra se a dívida tiver
  `teto_encargos`; sem o campo, o cartão rende juros sem limite e o cenário "sem troca" sai
  inflado, às vezes várias vezes acima do real.
- **Antes de citar juros totais de cartão vindos do simulador**, confira que a dívida de cartão
  tem `teto_encargos`. Se rodou sem, rode de novo com ele ou reporte min(juros simulados, teto)
  e diga que a diferença é grande, não "um pouco menor". A economia de uma troca é a diferença
  entre os dois cenários já com teto.
- **Nunca simule o cartão no rotativo por mais de 1 mês:** o rotativo só vale até a fatura
  seguinte (ver `linhas-de-credito-e-tetos.md`). Use a taxa do parcelamento de fatura
  proposto. Um cartão "no rotativo há 3 meses" contradiz a regra: pergunte se já virou
  parcelamento e com que taxa.
- Não modela multa e mora de atraso, IOF, seguro prestamista nem tarifas: use o CET mensal
  como taxa para aproximar.
- Não modela acordos com desconto: para comparar uma proposta de quitação à vista, compare o
  valor proposto com o `Total pago` da simulação daquela dívida.
- Pagamento postecipado (juros antes do pagamento no mês): uma dívida Price simulada com a
  própria parcela quita no prazo do contrato.

## 5. Troca de dívida cara por barata

Ainda é dívida, mas para de crescer como bola de neve [S:eTN90061mwI] [S:i4vfcCxp9I8] [C:2.1].

Ordem de preferência das trocas:
1. **Portabilidade** do saldo para instituição com CET menor (gratuita; vale para cartão,
   cheque especial, consignado e crédito em geral; ver `linhas-de-credito-e-tetos.md`).
2. **Parcelamento da fatura** com o próprio emissor, em vez do rotativo; nunca pagar só o
   mínimo [S:eTN90061mwI] [S:i4vfcCxp9I8].
3. **Empréstimo pessoal ou crédito especial** com CET menor, para quitar rotativo e cheque
   especial de uma vez [C:2.1].
4. **Consignado** como dívida de prioridade média: trava o valor, mas vira problema se o
   emprego acabar [S:eTN90061mwI].

Critérios para aceitar qualquer troca:
- o CET novo é menor **e** o total a pagar (valor atualizado da dívida nova somado a todos os
  encargos) é menor que o da dívida antiga [C:2.1];
- a parcela cabe com folga no orçamento do simulador;
- o limite antigo é cancelado no mesmo dia; trocar e voltar a usar o cartão dobra a dívida
  [S:eTN90061mwI] [S:_Ca_e600CfI].

Trocas a recusar:
- **Consignado com garantia de FGTS para consumo:** o banco empresta quase sem risco um
  dinheiro que já é seu, a cerca de 3% a.m. no momento do vídeo, enquanto o FGTS rende TR +
  3% a.a. mais distribuição de lucros, com piso no IPCA por decisão do STF (ADI 5.090, 2024;
  não verificado nesta base — reverificar), e na demissão sem justa causa a garantia (até 10%
  do saldo e 100% da multa rescisória) fica com o banco [S:1IBo0pNyGBg]. Taxas são de mercado e datadas; limites
  verificados em 2026-12-27 — reverificar via `regras-financeiras-vigentes-br`.
- Dívida nova para pagar outra quando o regime já é descontrolado [C:2.1].
- Empréstimo com parentes para dívida estrutural (ver `divergencias-e-posicoes.md`).
- "Limpa nome" pago, crédito com depósito antecipado, ou qualquer oferta que peça dinheiro
  para liberar crédito: rodar `golpes-e-ofertas-suspeitas`.

## 6. Quanto destinar e por quanto tempo

- Destine **ao menos 25% da renda** à quitação até zerar [S:eTN90061mwI]; heurística do autor.
- O orçamento vem do registro de gastos e do orçamento por categoria (skill
  `orcamento-familiar`), mais as três alavancas de dinheiro rápido.
- A fase é temporária: vida austera só até a dívida cara acabar [C:2.1] [C:2.5].
- Mantenha um aporte simbólico em investimento só se ele não competir com rotativo e cheque
  especial: criar hábito, sim; aplicação rendendo enquanto se paga rotativo, não. O Sardinha
  mudou de "sem reserva não se investe" para "comece mesmo com dívida, para criar o hábito"
  [S:HTfQxGnp8zs] [S:yR0uk_d_Zcc]; a AUVP mantém que investir com déficit corrói a carteira
  [A:fztNSU1GNWs].

## 7. Quitar com investimento ou com a reserva

- **Investimento + dívida de consumo ao mesmo tempo:** quite a dívida com o investimento
  [A:fztNSU1GNWs] [A:x34UK8AcKD0].
- **Reserva:** em regra, quite para parar de pagar juros. Mas, se quitar zera a reserva e pode
  empurrar a família de volta ao cheque especial ou ao cartão, espere uma entrada prevista
  (venda de um bem, 13º); se não há esse risco, quite já [C:Hangout 07].
- **Leitura de especialista sobre a ordem:** mantenha um colchão mínimo de liquidez (um a três
  meses de despesa essencial) e ataque a dívida cara com todo o resto; a reserva completa vem
  depois da quitação. Sem colchão, o primeiro imprevisto volta para o cartão; com reserva cheia
  antes de quitar, paga-se juro de cartão para manter dinheiro rendendo menos.
- Resgates para quitar: comece pela renda fixa e pelo que menos caiu; considere IOF regressivo
  nos primeiros 30 dias e IR regressivo (renda fixa) [S:ch2rJyUPwjE] [C:Hangout 10]. Alíquotas
  na skill `regras-financeiras-vigentes-br`.

## 8. Dívida barata: quitar ou manter investido

Vale para dívidas de juro baixo e travado (imobiliário, alguns veículos, consignado barato).
O detalhe de amortização de financiamento (prazo x parcela, SAC, FGTS) é da skill
`moradia-e-financiamento`.

1. Juro efetivo da dívida (CET) contra rendimento **líquido** de um investimento de baixo
   risco e liquidez comparável [A:x34UK8AcKD0] [S:qDE-vn1XugI].
2. CET maior: quite. Exemplo AUVP: veículo a 1,6-1,7% a.m. se quita; imobiliário a cerca de
   0,6% a.m. pode ficar [A:x34UK8AcKD0].
3. CET menor: manter investido só com disciplina para não gastar o caixa e com monitoramento
   do spread [S:qDE-vn1XugI] [A:8CitXBnyi3M].
4. Taxa muito acima da média da modalidade: questione ou peça portabilidade [S:oEbCFvbbXLE].
5. Desempate comportamental do curso: na prática, recomenda quitar até a dívida barata pela
   tranquilidade, admitindo que pode ser financeiramente pior [C:Hangout 04] [C:Hangout 06].
   Quite antes quando a parcela pesa no comportamento da família, a renda é instável, a
   diferença é pequena ou a dívida é de consumo.
6. Nunca quite zerando a reserva [C:Hangout 07]. Dinheiro extra (13º, bônus) vai primeiro para
   a reserva se ela não existe [C:Hangout 06].

## 9. Erros comuns

- Investir com dívida cara aberta, ou sair da dívida direto para a bolsa sem reserva
  [S:EahzFpCcTr8] [S:L77tVt9aqTA].
- Pagar o mínimo da fatura ou cobrir um cartão com outro [S:i4vfcCxp9I8] [S:Vad9H9NmW6U] [C:2.1].
- Escolher a troca pela menor parcela: alonga o prazo e multiplica os juros [S:KXz3eA1bqIk]
  [S:BlUTgwD0Uy8] [C:2.1].
- Quitar a dívida e zerar a reserva, caindo em seguida no cheque especial [C:Hangout 07].
- Adotar uma única dica isolada e esperar resultado, em situação extrema [C:2.5].
- Reinvestir no negócio paralelo enquanto há dívida cara [C:Hangout 10].
