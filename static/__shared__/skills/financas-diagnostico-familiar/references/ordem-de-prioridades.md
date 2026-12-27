# Ordem de prioridades da família

A escada que decide qual problema vem primeiro. O degrau mais baixo não cumprido é o
problema do momento; os de cima esperam, salvo as exceções listadas.

## Conteúdo

- [A escada](#a-escada)
- [Degrau 1 — dívida cara](#degrau-1--dívida-cara)
- [Degrau 2 — reserva de emergência](#degrau-2--reserva-de-emergência)
- [Degrau 3 — proteção](#degrau-3--proteção)
- [Degrau 4 — investir com objetivo e prazo](#degrau-4--investir-com-objetivo-e-prazo)
- [Degrau 5 — independência financeira](#degrau-5--independência-financeira)
- [O degrau transversal: renda](#o-degrau-transversal-renda)
- [Exceções à ordem](#exceções-à-ordem)
- [Dinheiro que entra: 13º, bônus, aumento, herança](#dinheiro-que-entra-13º-bônus-aumento-herança)
- [Divergências sobre a ordem](#divergências-sobre-a-ordem)

## A escada

| Degrau | Critério para considerar cumprido | Skill dona |
|---|---|---|
| 1. Dívida cara | nenhuma dívida de consumo com juro acima do retorno líquido seguro; parcelas cabendo no fluxo, sem atraso nem rolagem; passivo fiscal conhecido quantificado e provisionado | `quitacao-dividas` |
| 2. Reserva | reserva líquida ≥ meta (6 meses do custo essencial com renda estável, 12 com renda variável) | `reserva-emergencia` |
| 3. Proteção | dependentes cobertos por seguro de vida e invalidez temporário até o patrimônio bastar; plano de saúde compatível; bens caros segurados | `protecao-familiar-seguros` |
| 4. Investir | aporte automático de 15-25% da renda, cada objetivo com data no investimento de prazo compatível, estratégia escrita para o longo prazo | `renda-fixa-brasil`, `alocacao-de-carteira` |
| 5. Independência | patrimônio cujo rendimento real paga o custo de vida | `independencia-financeira` |

O pague-se primeiro vale em todos os degraus, como hábito: o aporte é a primeira conta do
mês, e o degrau decide **para onde** ele vai (dívida, reserva, objetivos, longo prazo)
[S:iwPxSLJFB1Q][C:9.3].

## Degrau 1 — dívida cara

- Rotativo do cartão é a dívida mais cara; o cheque especial vem logo atrás [C:2.1]. Pelo
  texto vigente, o cheque especial tem teto de 8% ao mês e o rotativo tem os encargos
  totais limitados ao valor original da dívida (verificado em 2026-12-27 — reverificar via
  regras-financeiras-vigentes-br).
- Empréstimo pessoal sem garantia e financiamento de carro custam, nos exemplos das fontes,
  perto de 9% ao mês e 19% ao ano (taxas da época do vídeo; confira as médias atuais nas
  estatísticas de juros do BCB) e superam qualquer investimento realista
  [A:3ALU1Ie-M2I][S:wiyAHms-GAk].
- Se há dívida de consumo e dinheiro investido, quite com o investimento [A:fztNSU1GNWs].
- **Não zere a reserva mínima para quitar.** Se a quitação esgota a reserva e há risco de
  cair no cheque especial, espere a próxima entrada prevista [C:Hangout 07].
- Enquanto endividado: não abra negócio nem compre ativos; não pegue dívida nova para pagar
  outra; qualquer "recompensa" vai para a dívida [C:2.1][S:w1TjWFl5hns].
- **Passivo fiscal ou contingência conhecida** (MEI acima do teto, carnê-leão atrasado, malha
  fina, imposto de ganho de capital não pago) conta como dívida em formação. Provisione antes de
  formar a reserva e não mova o caixa, nem para a reserva, até o contador quantificar o valor.
  MEI com receita acima de 120% do teto pode ter débito retroativo desde janeiro (regra em
  `regras-financeiras-vigentes-br`).
- Dívida barata (financiamento imobiliário com juro menor que o rendimento líquido do
  pós-fixado) não trava os degraus seguintes. A decisão de amortizar fica em
  `moradia-e-financiamento`.
- Critério de saída: nenhuma dívida de consumo com juro acima do retorno esperado; mapa de
  dívidas com CET e plano com prazo.

## Degrau 2 — reserva de emergência

- Todo o aporte e todo o dinheiro extra vão para a reserva até ela completar; só então o
  aporte se reparte entre os objetivos [C:Hangout 09][C:Hangout 12][C:Hangout 06].
- Base: custo essencial, não salário [S:bOEmfru9qTQ]. Multiplicador: 6 com renda estável,
  12 com renda variável; o curso aceita escala de 3 a 12, e o piso de 3 só se sustenta sem
  dependentes e com duas rendas estáveis independentes [C:9.1] (ver
  `divergencias-e-posicoes.md`).
- Sem reserva, não financie carro nem casa e não faça gasto grande de fim de ano
  [S:IQfimmT51gM][S:9AiKziP-JLg].
- A reserva protege o comportamento: sem ela, a primeira emergência força vender ativo no
  pior momento e cria o hábito de resgatar. Na base do autor, quem investe sem reserva
  termina com 20-30% a menos de patrimônio (amostra própria) [S:iwPxSLJFB1Q].
- Dimensionamento, camadas de liquidez, onde guardar e FGC: `reserva-emergencia`.

## Degrau 3 — proteção

- Com dependentes e patrimônio que ainda não os sustenta, a morte ou a invalidez de quem
  ganha é o risco de ruína do plano. Seguro de vida temporário e invalidez (com capital
  maior que o de morte) vêm antes de investir em risco [S:sM9k0hp-l9c][S:an2NSwMs1-s].
- Plano de saúde e seguro do carro comum compensam porque um evento grave supera anos de
  prêmio [S:R94Wym4KC0s][S:3I3WS3x4_Ss]. O curso resume em duas camadas: seguro para bens
  caros, reserva para o resto [C:Hangout 08].
- A necessidade cai à medida que o patrimônio cresce; seguro não é investimento.
- Na fase de acumulação, a renda do trabalho é o maior ativo da família; protegê-la vale
  mais que diversificar a carteira.
- Dimensionamento e contratação: `protecao-familiar-seguros`.

## Degrau 4 — investir com objetivo e prazo

- Aporte automático no dia do salário: piso de 15%, alvo de 25% [C:9.3][S:smjKVj1iucY].
- O prazo decide a classe (fórmula 1-5-5+ do curso) [C:9.1]:
  - até 1 ano, incluindo a reserva: renda fixa pós-fixada de liquidez diária;
  - de 1 a 5 anos: renda fixa com vencimento casado com a data do objetivo, sem renda
    variável nem multimercado;
  - mais de 5 anos: renda variável se houver perfil, o resto em renda fixa.
- O corte de 5 anos vem do histórico do Ibovespa de 1996 a 2018: cerca de 20% das janelas
  de 5 anos tiveram perda, nenhuma de 10 anos [C:9.4] (dado histórico citado, não lei).
- Não encadeie objetivos de médio prazo e adie para sempre o longo prazo: os 15% do longo
  prazo ficam fixos, e os objetivos próximos saem do restante [C:Hangout 04].
- Antes de renda variável: estratégia escrita e tolerância medida
  (`comportamento-e-vieses.md`); produtos e alocação ficam nas skills de investimento.

## Degrau 5 — independência financeira

- Meta: patrimônio = custo anual ÷ taxa real de retirada (6% base, 4% conservador no curso)
  [C:2.4]. Ver `duas-metas-essenciais.md`; taxa de retirada, fase de usufruto e
  previdência ficam em `independencia-financeira`.
- Perto da independência, reduzir o risco da carteira é uma das duas razões legítimas para
  mudar a alocação [C:9.6].

## O degrau transversal: renda

A renda não é um degrau, é a alavanca de todos eles.

- Na fase de acumulação, renda vence rentabilidade: um ponto a mais de retorno é
  irrelevante perto de 20% a mais de salário [S:Kj3zr_zzMrY].
- Com renda baixa, poupar é abdicação, não disciplina; o foco é aumentar a renda
  [A:0nouMI7yvAo][S:lKgXYBNnOb8].
- O curso dá um corte: se 15% da renda der menos que R$ 1.000-2.000 por mês (nominal de
  2018-2019), priorize qualificação ou negócio [C:9.3]. Isso equivale a renda de R$ 6.700
  a R$ 13.300 naquela época, bem acima do limiar do canal (R$ 4.000-4.500). Trate como
  **gradiente**: com sobra pequena, a maior parte do esforço vai para a renda, mas o aporte
  automático e a reserva mínima continuam.
- Se você já poupa ~25% e ganha razoavelmente, subir para 50% rende menos do que investir
  em qualificação [S:Kj3zr_zzMrY].
- Encaminhe para `aumento-de-renda`.

## Exceções à ordem

- **Carro indispensável ou que gera renda** pode vir antes da reserva completa: o mais
  barato que resolva, usado e à vista [S:IQfimmT51gM].
- **Filho em casa ou planejado:** a casa própria pode vir logo após a reserva **e a
  proteção dos dependentes** (seguro de vida e invalidez temporário que cubra o saldo
  devedor e o custo da família); solteiro sem cidade definida pode alugar [S:IQfimmT51gM].
  Detalhe em `moradia-e-financiamento`.
- **Condição especial do empregador** (subsídio habitacional, carro a juro zero) pode
  inverter a ordem [S:IQfimmT51gM].
- **Aporte simbólico durante a quitação** (1% a 5%) para não perder o hábito é aceitável,
  salvo com dívida descontrolada (ver divergências).
- **Dependentes sem seguro e renda única:** contrate seguro de vida temporário e de
  invalidez assim que houver reserva mínima (1-3 meses do custo essencial), em paralelo à
  formação da reserva completa. O prêmio do temporário costuma ser pequeno perto do aporte,
  e a morte ou a invalidez antes da reserva completa é o risco de ruína do plano
  (`protecao-familiar-seguros`).
- **Risco grande à vista** (demissão provável, empreender, mudar de cidade): só com reserva
  e seguro garantindo os dependentes, e com o pior cenário mapeado [S:DSVweXCMJSc]
  [C:Hangout 09].
- **Previsível não é emergência.** Viagem, IPVA, matrícula, Natal, carro novo e promoção
  são objetivos de curto prazo com poupança própria; não "furam" a escada sacando da
  reserva [C:Hangout 04][C:Hangout 07].

## Dinheiro que entra: 13º, bônus, aumento, herança

- **Salário:** aporte transferido no mesmo dia; quem investe no dia do recebimento aporta
  30-35% a mais por mês (amostra de clientes do autor) [S:iwPxSLJFB1Q].
- **13º:** primeiro as contas de janeiro (IPVA, IPTU, matrícula, material, seguros), depois
  a dívida mais cara e a reserva; com reserva completa, o objetivo do momento ou metade
  para investir e metade livre [S:AkOhQ1yK49I][S:ay0RpAKhExY][C:Hangout 06].
- **Renda extra e receita não recorrente:** não entra no fluxo de gastos; para o autônomo,
  vai para a reserva antes de virar padrão de vida [S:Kj3zr_zzMrY][C:Hangout 01].
- **Aumento ou bônus:** suba o aporte na mesma proporção ou mais; na base do autor, quem faz
  isso tem 1,4× o patrimônio em 3 anos e 2× em 5 (amostra própria) [S:iwPxSLJFB1Q]. A
  versão do curso: ao ganhar 10× mais, poupe ao menos 5× mais [C:2.2].
- **Herança, prêmio, pico de carreira:** pergunte primeiro como administrar, não como
  gastar. O medo de errar cresce com a quantia; o remédio é conhecimento ou profissional de
  confiança e uma estratégia com regras que tirem a decisão do emocional [C:Hangout 05]. A
  AUVP cita, sem referência, que cerca de 70% dos ganhadores de grandes prêmios ficam sem
  nada [A:BZWwtu8BU3I]. Para a aplicação, encaminhe a `alocacao-de-carteira`.
- **Renda com prazo de validade** (atleta, artista, executivo de ciclo curto): guarde
  15-20% ou mais no pico [A:BZWwtu8BU3I].
- **Dinheiro vivo em casa:** leve para Tesouro Selic ou CDB de liquidez diária até decidir
  o destino [C:Hangout 10].

## Divergências sobre a ordem

- **Pague-se primeiro com dívida.** O relato autobiográfico do curso prefere zerar as
  dívidas antes de qualquer percentual fixo; as aulas técnicas mandam separar 15% desde já
  [C:Bônus 4][C:9.3]. Leitura: com dívida cara, vale a primeira; sem ela, a segunda.
- **Investir com dívida.** O Sardinha recente diz ter errado e defende começar a investir
  mesmo com dívida para criar o hábito [S:yR0uk_d_Zcc]; a AUVP segue técnica: investir com
  déficit corrói a carteira [A:fztNSU1GNWs]. Síntese: aporte simbólico para o hábito, sim;
  aplicação rendendo enquanto se paga rotativo, não.
- **Reserva em paralelo.** O Sardinha aceita dividir o aporte 50/50 entre reserva e
  investimentos [S:bOEmfru9qTQ]; o curso manda tudo para a reserva até completá-la
  [C:Hangout 09]. A do curso é mais segura e, com Selic alta, quase não custa nada; o 50/50
  só se justifica como hábito, com aporte pequeno, para quem já tem 1-3 meses guardados.
- **Plano de saúde antes da reserva** [S:wNkvwLBVgr4] contra reserva primeiro
  [S:HTfQxGnp8zs]. Sem reserva, o plano cai no primeiro atraso; são complementares, e a
  reserva mínima vem primeiro.
- **Quitar até dívida barata.** O curso tende a recomendar quitar até o financiamento
  imobiliário, pela tranquilidade [C:Hangout 04]. Com juro real do pós-fixado alto, antecipar
  dívida barata troca retorno por tranquilidade: é escolha legítima, não ganho. Nunca
  zerando a reserva [C:Hangout 07].
