# Taxa de retirada segura e suas críticas

Convenção: números regulatórios ou de mercado verificados em 2026-12-27 — reverificar via
`regras-financeiras-vigentes-br`. Fontes [S:id] Sardinha, [A:id] AUVP, [C:aula] curso.

## Conteúdo

- Acumulação × usufruto: duas taxas diferentes
- As taxas que as fontes usam
- Críticas e limites de cada taxa
- Método 5 — Retirada sustentável ano a ano (com correção de IR)
- Consumir o principal: quando e como medir
- Qual taxa usar, por situação (leitura de especialista)
- Regras de decisão
- Erros comuns

## Acumulação × usufruto: duas taxas diferentes

Na acumulação, a carteira inteira trabalha reinvestida. No usufruto, só se gasta a parcela real
e sustentável depois do IR. As versões recentes do Sardinha usam 4% a 5,75% real para retirar e
~8% real para acumular [S:HNPxqjOO1Xo][S:1s52GX25UKw][S:K2Y_4jkfTCg][S:x7Oa5DVEONY]. O curso
não separa as duas: usa 6% real líquido como base e 4% como conservador [C:2.4][C:2.6], e
considera 6-8% real a expectativa realista de longo prazo com renda variável [C:Hangout 10].

A Selic do momento não é premissa: já foi 2% (2021) e 38% (1998). Gastar todo o rendimento
pós-fixado empobrece à taxa da inflação; só o juro real é renda
[S:lxwP6o6pEVY][S:UrjqwiMLUSU][S:49qN6OBcjJs][S:z3KI0kIGfWM].

## As taxas que as fontes usam

| Fonte | Taxa | Observação |
|---|---|---|
| Sardinha recente | 5-5,75% real; 4% para FIRE | Chama a "regra dos 10%" de erro [S:lxwP6o6pEVY][S:HNPxqjOO1Xo][S:K2Y_4jkfTCg] |
| Sardinha intermediário | 8% teórico, 6% para não consumir | Em [S:bq8TlHGy_hk] chamava 6% de "excesso de pessimismo" [S:0euKiWbce3A] |
| Sardinha antigo | 8% com ~25% reinvestidos | [S:x7Oa5DVEONY][S:Ogr-dIBJMFY][S:7ITJ1oDyuOQ] |
| Sardinha (carteira de dividendos) | regra dos 4% ou yield conservador ~3,5% (metade do DY) | [S:P2yMS9jzRzo][S:bqlXCSKomxA] |
| Sardinha (carteira inicial) | até ~5% a.a.; depois dos 70, consumir principal | [S:9xBlNRecQ2U] |
| AUVP | IPCA + 5-6% para o alvo; Bazin 6% é régua de compra, não de retirada | [A:m69vI9gh0FU][A:cmWZ1bh-92M] |
| Curso | perpetuidade a 6-6,5% real líquido (backtest); 4% conservador; 0,5% a.m. | [C:9.7][C:2.4][C:Hangout 05] |

A taxa de acumulação (~8% real) ficou estável no canal; o que endureceu foi a de usufruto.
Para planejar, siga a posição recente.

## Críticas e limites de cada taxa

- **Regra dos 4% é calibrada nos EUA.** No Brasil, com juro real alto e volatilidade de câmbio
  e inflação, a taxa segura pode ser outra — para cima ou para baixo [S:P2yMS9jzRzo].
- **Perpetuidade a 6-6,5% não tem margem.** Retira todo ano o retorno real médio esperado, sem
  folga para uma década ruim nem para a **ordem dos retornos**: quedas logo no início da
  retirada obrigam a vender barato e o patrimônio não se recupera, mesmo que a média seja a
  esperada. A taxa vem de um backtest de 2006-2018, janela de juro real brasileiro alto, com IR
  simplificado [C:9.7][C:9.6].
- **Juro alto atual é tentação.** Em dez/2026 (Selic 13,75%, CDI 13,65%, IPCA 12m 4,82%) o juro
  real bruto ex-post fica perto de 8,4% e o líquido de IR (15%) perto de 6,5%. É justamente
  quando o juro está alto que convém não ancorar a vida inteira nele.
- **Estudo de 39 países (1890-2023)** citado pelo canal: risco de esgotar sacando 4% de 38,9%
  com 100% caixa, 16,9% com 60/40 e 7% com 100% ações (1/3 doméstico, 2/3 global)
  [S:pVyWAtaWd88]. Leitura: o caixa puro não é "seguro" contra longevidade; o próprio vídeo
  ressalva que 100% ações não é "seguro" para quem não aguenta a queda.
- **Longevidade e saúde.** "Depois dos 70, pode consumir o principal" [S:9xBlNRecQ2U] é
  decumulação planejada aceitável, mas o risco de viver muito e os custos de saúde pedem
  reserva para cauda longa (planejar até ~100 anos [S:lxwP6o6pEVY]; a planilha do curso usa 120
  [C:9.7]).
- **IR muda a taxa.** Se a renda vem de ativo tributado, a taxa precisa ser líquida.

## Método 5 — Retirada sustentável ano a ano (com correção de IR)

**Entrada:** patrimônio constituído e gasto definido.

1. Juro real do ano: taxa nominal menos o IPCA de 12 meses [S:lxwP6o6pEVY].
2. Desconte o IR. **Correção técnica:** o IR incide sobre o rendimento **nominal**, inclusive a
   parte que só repõe a inflação. O atalho do vídeo, juro real × 0,75, superestima. O correto:
   real líquido = (1 + nominal × (1 − IR)) ÷ (1 + IPCA) − 1. Com dez/2026 (CDI 13,65%, IR 15%,
   IPCA 4,82%) dá ~6,5%; o atalho, aplicado à subtração simples (13,65 − 4,82 = 8,83 p.p.),
   daria ~7,5% com IR de 15% e ~6,6% com IR de 25%. A planilha de
   backtest do curso faz do jeito certo [C:9.6].
3. Use esse número como **teto do ano**, não meta. Âncora permanente: 5% real
   [S:lxwP6o6pEVY][S:UrjqwiMLUSU].
4. Ano de juro real alto: não aumente o padrão, reinvista o excedente. Ano de juro baixo:
   enxugue o orçamento [S:lxwP6o6pEVY][S:WtlAVPpdkc4].
5. Simule e confira que o patrimônio real se mantém. A fronteira é estreita: no exemplo da
   fonte, R$ 6.000/mês preservam R$ 1 milhão e R$ 6.500 já o corroem [S:lxwP6o6pEVY].

**Exceção:** com idade avançada e patrimônio grande, consumir parte do principal é aceitável se
uma estimativa mostrar que o dinheiro dura além da expectativa de vida
[S:lxwP6o6pEVY][S:Iizot-cHbf4][A:m69vI9gh0FU].

## Consumir o principal: quando e como medir

A aba de distribuição da planilha do curso [C:9.7]: saldo do mês = saldo anterior × (1 + taxa
real)^(1/12) − retirada, até zerar. Se a retirada ≤ rendimento real, o patrimônio é "infinito";
se maior, mostra em quantos anos zera e compara com os anos de vida restantes.

- Recalculado: R$ 1,03 mi a 6% real com retirada de R$ 6 mil/mês dura ~31 anos. Para alguém de
  50 anos que planeja até 120: "não basta".
- **Cuidados:** taxa constante, sem sequência ruim, sem imposto além do embutido na taxa. Para
  margem, rode com 2-3 p.p. abaixo do backtest, ou use 4%/3,5% [C:9.7][S:bqlXCSKomxA].
- **Risco de sequência, sempre dito ao usuário:** ao citar uma taxa de 4% ou 5%, explique em uma
  linha que uma queda nos primeiros anos de saque esgota a carteira mais cedo, e ligue a
  provisão de 1 a 2 anos de gasto (e o colchão em pós-fixado) a esse risco. Com horizonte de
  30 anos ou mais, 5% não é "aceitável" sem essa ressalva.
- O script desta skill não simula a distribuição; para isso faça a conta acima à parte ou use
  o "nunca/anos" da grade de sensibilidade só para a acumulação.

## Qual taxa usar, por situação (leitura de especialista)

| Situação | Taxa de planejamento | Por quê |
|---|---|---|
| IF precoce, horizonte 40+ anos | 3,5-4% | Ordem dos retornos e longevidade pesam mais |
| Aposentadoria tradicional (~60-65) | 4-5% | 5% é a âncora recente do Sardinha |
| Início do usufruto perto dos 65+, aceita consumir principal | até 6%, se a distribuição durar até ~95-100 anos | Horizonte curto [S:K2Y_4jkfTCg] |
| Renda só de pós-fixado/CDI | viver de ~metade do rendimento líquido de IR ou planejar Selic de 7-8% | A taxa cai e o custo de vida não [S:WtlAVPpdkc4][S:49qN6OBcjJs] |
| Carteira só de dividendos | yield ~metade do DY atual (~3,5%) | DY é retrospectivo e oscila [S:bqlXCSKomxA] |
| Teto otimista (nunca plano) | 6% | Cenário base do curso, janela boa |

Combinação robusta: ferramenta do curso (acumulação + distribuição + expectativa de vida) com
taxa entre 3,5% e 4,5% real, e operação da renda com a provisão anual do Sardinha (ver
`carteira-de-renda-usufruto.md`).

## Regras de decisão

- Se há dúvida entre duas taxas, use a menor [S:0euKiWbce3A].
- Se a renda vem do Tesouro Selic ou do CDI, viva com ~metade do rendimento
  líquido de IR ou planeje com Selic de 7-8% [S:WtlAVPpdkc4][S:49qN6OBcjJs].
- Se o ano teve juro real alto, o excedente vai para reinvestimento, não para padrão de vida.
- Se a estimativa mostra o dinheiro acabando antes de ~100 anos, reduza a retirada, adie a IF
  ou aceite renda complementar.
- Se tem mais de 40 anos e a conta não fecha, fique mais conservador, não mais agressivo: o
  objetivo passa a ser não ficar sem nada [S:iWH7kzcS3qQ].

## Erros comuns

- Planejar com a Selic do dia ou taxa nominal [S:lxwP6o6pEVY][S:bq8TlHGy_hk].
- Gastar todo o rendimento: o patrimônio encolhe à taxa da inflação; reinvista a parcela da
  inflação, ~25-30% da renda [S:UrjqwiMLUSU][S:7ITJ1oDyuOQ][A:m69vI9gh0FU].
- Calcular o juro real líquido com o atalho "real × (1 − IR)".
- Usar a taxa média do backtest e retirar tudo [C:9.7][S:bqlXCSKomxA].
- Dimensionar o patrimônio pelo DY do momento [S:bqlXCSKomxA].
