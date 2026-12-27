# Número de independência financeira: do gasto medido ao patrimônio-alvo

Convenção: todo número regulatório ou de mercado aqui foi verificado em 2026-12-27 —
reverificar via `regras-financeiras-vigentes-br` antes de usar. Fontes: [S:id] Investidor
Sardinha, [A:id] AUVP, [C:aula] curso Mestres do Capitalismo (gravado em 2018-2019). Os
métodos são "segundo a fonte"; a "leitura de especialista" é a síntese desta skill.

## Conteúdo

- Princípios do número
- Método 1 — "Número mágico" (canais)
- Método 1B — As 2 metas essenciais (curso)
- Perpetuidade mensal (planilha do curso 9.7)
- Combinação recomendada
- Ajustes que mudam o alvo: renda passiva, INSS, imóveis, IR
- Rodando o script
- Regras de decisão ao definir a meta
- Erros comuns
- Exemplos recalculados

## Princípios do número

1. **O número sai do custo de vida, não de cifra simbólica.** "R$ 1 milhão" não quer dizer
   nada sem o gasto que precisa cobrir. Meça o gasto pelo extrato, tire as despesas que só
   existem porque se trabalha e acrescente margem [S:vqpJm1hW59A][S:0euKiWbce3A][S:n6Z8_C-Q5b4].
2. **Some a manutenção da vida desejada, nunca o preço de compra dos bens.** O curso soma ao
   custo atual o custo mensal recorrente dos sonhos (IPVA, seguro e manutenção do carro, a casa
   de praia, viagens anuais ÷ 12). A compra em si é gasto único, financiado pela sobra da renda
   ativa; a manutenção é o que o patrimônio paga para sempre [C:2.4][C:2.6].
3. **Tudo em termos reais.** Simular 12-15% nominais promete o dobro do que entrega. Metas
   antigas se corrigem pelo IPCA (Calculadora do Cidadão do BCB): R$ 1 milhão de 1994/95 valia
   algo entre R$ 7,3 e 7,5 milhões na data do vídeo, e hoje vale mais; recalcule na Calculadora
   do Cidadão [S:HNPxqjOO1Xo][S:JRPHmoZDfj8][S:tI9je5sReX4]. O curso
   leva ao extremo: toda taxa de planejamento é real **e líquida de IR e custos** [C:2.4][C:9.7].
4. **Propósito antes da meta.** A "escada de porquês" (por que o dinheiro importa? por que isso
   importa? como seria a vida com mais disso?) e a "auditoria de valorização" (o que você diz
   valorizar × onde o dinheiro vai) descartam objetivos desalinhados antes de virarem meta
   [C:2.4][C:9.1].
5. **Meta escrita, compartilhada e acompanhada.** Segundo o curso, o estudo de Gail Matthews
   (Dominican University) mostra mais sucesso com metas escritas, plano de ação, alguém de
   confiança e relatório semanal; o "estudo de Harvard dos anos 1940" é tratado como inexistente
   [C:2.4].

## Método 1 — "Número mágico" (canais)

**Entrada:** reserva de emergência pronta (ver `reserva-emergencia`) e ~6 meses de extratos.

1. **Meça o gasto real.** Some os débitos das contas onde cai a fatura em ~6 meses, tire
   movimentações de investimento e anualize. Não estime de cabeça [S:0euKiWbce3A].
2. **Ajuste para a vida sem trabalho.** Tire custos do emprego (combustível, segundo carro,
   roupa de trabalho). Some o que hoje é benefício do emprego: plano de saúde (cote um
   individual por pessoa e por faixa etária da ANS: a última faixa, 59 anos ou mais, pode custar
   até 6 vezes a primeira, e a mensalidade pode subir (nunca cair) a cada mudança de faixa; regra em
   `regras-financeiras-vigentes-br`, verificada em 2026-12-27. Sem cotação, use um intervalo
   por pessoa, nunca um valor único para a família, e calcule o alvo com o valor alto do
   intervalo), VR/VA, carro e celular corporativos e, se for manter, a
   contribuição facultativa ao INSS. Considere a cidade ou o país onde moraria de fato; inclua a família
   planejada [S:vqpJm1hW59A][S:u2Zp4txI2OA].
3. **Some 20-25% de margem** para inflação pessoal acima do IPCA e gastos esquecidos
   [S:vqpJm1hW59A][S:u2Zp4txI2OA][A:m69vI9gh0FU].
4. **Divida o gasto anual pela taxa de retirada** (taxa e críticas em `taxa-de-retirada.md`):

   | Perfil | Taxa | Multiplicador do gasto mensal |
   |---|---|---|
   | Aposentadoria precoce (FIRE), horizonte 40+ anos | 4% | × 300 [S:K2Y_4jkfTCg] |
   | Planejamento conservador brasileiro | 5% real | × 240 [S:UrjqwiMLUSU][S:lxwP6o6pEVY] |
   | Padrão recente do autor | 5,75% real | ≈ × 209 [S:HNPxqjOO1Xo][S:1s52GX25UKw] |
   | Fórmula "÷ 0,005" (0,5% a.m. ≈ 6,2% a.a.) | ~6% | × 200 [S:vqpJm1hW59A][S:0euKiWbce3A] |
   | Versão antiga | 8% | × 150 [S:bq8TlHGy_hk][A:j6z-8Sq2mU0] |

   Se usar 8%, a fonte manda reinvestir 25% da renda gerada; o gasto efetivo cai para ~6%
   [S:bq8TlHGy_hk]. Para planejar, a posição recente (5%) prevalece.
5. **Desconte o IR.** Se a renda vem de ativo tributado, use o rendimento líquido da classe
   [S:01glnuBawPk]. Segundo a fonte, 5,75% real equivale a ~R$ 4 mil líquidos por milhão
   [S:HNPxqjOO1Xo].
6. **Provisione um ano de renda.** O primeiro ano de usufruto consome a renda do seguinte:
   conte um ano a mais de acumulação [S:0euKiWbce3A][S:01glnuBawPk].

**Saída:** patrimônio-alvo em reais de hoje. Se não fecha em 30 anos com o aporte possível:
reduzir o sonho, o gasto ou aumentar a renda [S:0euKiWbce3A].

## Método 1B — As 2 metas essenciais (curso)

**Quando preferir:** quando o plano precisa responder também "quanto preciso ganhar". É o
natural para quem ainda constrói renda (autônomo, empreendedor, início de carreira). Para quem
tem renda estável e só quer o alvo, o Método 1 é mais fino (desconta custos do trabalho e IR).

1. **Escreva o estilo de vida ideal**, de preferência com o cônjuge: casa, carros, viagens por
   ano, doações. Sem propósito claro, faça antes a escada de porquês [C:2.4][C:9.1].
2. **Converta em custo mensal recorrente** e some ao custo de vida medido. Na dúvida, arredonde
   para cima e preveja filhos e plano de saúde.
3. **Calcule as duas metas:**
   - **Meta de receita mensal (sistema de receitas)** = custo mensal total × 4. O fator cobre
     margem para esquecidos, ≥ 25% investidos e sobra de ~35-50% para comprar à vista os bens
     cujo preço não entra no custo mensal.
   - **Meta de patrimônio (sistema de investimentos)** = custo × 12 ÷ 0,06 (base, ~16,7 anos de
     custo) ou ÷ 0,04 (conservador, 25 anos).
   - Recalculado: R$ 25 mil/mês → R$ 100 mil de receita, R$ 5 mi (base), R$ 7,5 mi
     (conservador). R$ 33 mil/mês → R$ 132 mil, R$ 6,6 mi e R$ 9,9 mi.
4. **Quebre em degraus e preste contas.** A meta é de 5-10 anos ou mais; o que se executa é o
   próximo degrau de renda (2 → 5 → 15 → 30 → 50 mil). Relatório semanal a alguém de confiança.

**Leitura de especialista:**
- Os 6% são real e líquido de IR e custos. Com dez/2026 (CDI 13,65%, IR 15%, IPCA 12m 4,82%)
  o pós-fixado entrega ~6,5% real líquido, e 6% parece conservador. Não é: a Selic do momento
  não é premissa (ela já foi 2% em 2021 e 38% em 1998) e o próprio Sardinha recua para 5% como
  âncora. Use ÷ 0,05 como ponto médio e ÷ 0,04 acima de 40 anos de horizonte.
- O fator 4 é meta de **crescimento de renda**, não regra de corte. Lido como "gaste só 25%",
  vira a poupança de 75% que o Sardinha considera insustentável.
- O 1B não desconta custos que somem ao parar nem soma a margem de 20-25%; a margem do curso
  está no fator 4 da receita, não na meta de patrimônio. Some a margem você mesmo.

## Perpetuidade mensal (planilha do curso 9.7)

Patrimônio meta = renda mensal ÷ ((1 + taxa real anual)^(1/12) − 1) [C:9.7]. R$ 5 mil/mês →
~R$ 1,03 mi a 6% e ~R$ 950 mil a 6,5%. Regra de bolso dos hangouts: 0,5% a.m. ≈ 200 × a renda
mensal (R$ 20 mil → ~R$ 4 mi; R$ 10 mil → ~R$ 2 mi) [C:Hangout 05][C:Hangout 06], igual ao
"÷ 0,005" do Sardinha.

A capitalização mensal dá multiplicador um pouco maior que o anual: ~305 × contra 300 × a 4%;
~245 × contra 240 × a 5%; ~205 × contra 200 × a 6%. A diferença é pequena; o script usa a forma
anual (gasto × 12 ÷ taxa).

## Combinação recomendada

Leitura de especialista sobre as três fontes:
- **Medição e margem do Sardinha** (gasto pelo extrato, menos custos do trabalho, +20-25%).
- **Custo de manutenção dos sonhos do curso** somado ao gasto.
- **Taxa de retirada do Sardinha recente**: 5% como âncora, 4% para horizonte acima de 40 anos
  (que coincide com o cenário conservador do curso). 6% só como teto.
- **Meta de receita × 4 do curso** para quem ainda constrói renda: é a peça que falta nos canais.

## Ajustes que mudam o alvo: renda passiva, INSS, imóveis, IR

- **Patrimônio investível.** Entram aplicações financeiras e imóveis de investimento. Saem a
  reserva de emergência, a casa própria e o carro [S:iWH7kzcS3qQ][A:m69vI9gh0FU]. No balanço do
  curso, bens que geram despesa podem ser zerados numa visão conservadora [C:2.6].
- **Imóvel alugado:** conte o aluguel líquido como renda passiva **ou** o valor do imóvel como
  patrimônio, nunca os dois. Compare o aluguel líquido com 0,5% a.m. do valor
  [S:PsQ0v-RNa1w] (ver `carteira-de-renda-usufruto.md`).
- **INSS (ponte até o benefício).** O INSS só começa na idade da regra; numa IF precoce ele não
  abate o gasto dos primeiros anos. Aproximação conservadora: alvo = alvo calculado **com** o
  INSS abatido + (INSS mensal × 12 × anos até o benefício), sem rendimento sobre a ponte. Use
  um valor de benefício descontado (o INSS é piso incerto; ver `inss-base.md`).
- **IR na retirada.** O gasto informado é líquido. Se a taxa de retirada é sobre renda
  tributada, ou se usa taxa real líquida de IR, ou se acrescenta o IR ao gasto. Não faça as
  duas coisas.
- **Dependentes.** Inclua filhos (a AUVP cita ~R$ 1 milhão até os 18 anos [A:VCTfEIErO4g]) e
  pais idosos (plano de saúde, cuidador).

## Rodando o script

```bash
python3 scripts/independencia_financeira.py --gasto-mensal 8000 --patrimonio-atual 150000 \
    --aporte-mensal 3000 --retorno-real-anual-pct 4 [--margem-pct 20] \
    [--taxa-retirada-pct 4] [--renda-passiva-mensal 1500] [--json]
```

Semântica exata:
- Necessidade mensal = gasto × (1 + margem) − renda passiva (piso zero). A margem incide sobre o
  gasto **antes** de abater a renda passiva.
- Alvo = necessidade × 12 ÷ taxa de retirada (forma anual).
- Prazo: simulação mês a mês, rendimento antes do aporte, taxa mensal equivalente ao retorno
  real anual, aporte constante em reais de hoje. "nunca (> 100 anos)" quando não fecha.
- Sensibilidade: grade taxa de retirada 3 / 3,5 / 4 / 5 / 6% × retorno informado ± 2 p.p.
- Faixas aceitas: gasto > 0; margem 0-200%; retirada (0, 20]% (acima de 20% quase sempre é o
  valor mensal digitado no campo anual); retorno −20 a 30%. Entrada inválida: código 2 e
  mensagem em stderr.

Como interpretar:
- Leia a **linha de 4% e a coluna de retorno −2 p.p.** como cenário de planejamento; a linha de
  6% e a coluna +2 p.p. são teto otimista, não plano.
- Se a diferença de prazo entre 4% e 5% é de muitos anos, a decisão real é de padrão de vida ou
  de renda, não de carteira.
- "nunca" ou prazo acima de ~30 anos: o veredito do Método 1 (mudar sonho, gasto ou renda),
  nunca "mais risco".
- O modelo não tem sequência de retornos, imposto, aporte crescente nem idade; para aporte
  crescente o prazo real é menor, para retornos ruins no início é maior.

## Regras de decisão ao definir a meta

- Se o gasto foi estimado de cabeça, refaça pelo extrato: os pequenos esquecidos continuam
  existindo depois de parar [S:0euKiWbce3A].
- Se há dúvida entre duas taxas de retirada, use a menor: errar para mais no patrimônio custa
  anos de trabalho; errar para menos custa o padrão de vida na velhice [S:0euKiWbce3A].
- Se a IF é precoce (40+ anos de horizonte), 4% (× 300). Se começa perto dos 65, até 6% é
  tolerável, mas só depois de conferir na conta de distribuição (`taxa-de-retirada.md`), com
  retorno real de 4%, que o dinheiro dura até ~95-100 anos; 7% zera o patrimônio por volta dos
  86-87 anos [S:K2Y_4jkfTCg].
- Se a meta foi definida há anos, corrija pelo IPCA antes de comemorar [S:JRPHmoZDfj8].
- Se a vida desejada inclui bens novos, ponha na meta só a manutenção [C:2.4].
- Se não sabe por que quer o dinheiro, faça a escada de porquês antes de fixar metas [C:9.1].
- Se o plano depende de renda ativa crescente, fixe também a meta de receita (custo × 4) e
  persiga-a por degraus [C:2.4].

## Erros comuns

- Usar o gasto ideal ou uma cifra simbólica em vez do gasto mínimo viável medido
  [S:K2Y_4jkfTCg][S:0euKiWbce3A].
- Planejar com taxa nominal ou com a Selic do dia [S:lxwP6o6pEVY][S:tI9je5sReX4].
- Pôr na meta o preço do bem em vez do custo de mantê-lo [C:2.4].
- Manter as metas só na cabeça [C:2.4].
- Contar o imóvel alugado duas vezes (valor e aluguel), ou contar casa própria e carro como
  patrimônio que gera renda.
- Abater o INSS desde o primeiro dia de uma IF aos 45 anos.
- Comemorar o "milhão" nominal: R$ 100 por mês por 45 anos, a receita de "guru" que o curso
  critica, dá ~R$ 262 mil a 6% real e ~R$ 481 mil a 8% real; só chega ao milhão em termos
  nominais [C:1.2].

## Exemplos recalculados

- R$ 8 mil/mês, margem 20%, R$ 1.500 de renda passiva, 4%: necessidade R$ 8.100 → alvo
  R$ 2,43 mi. Com R$ 150 mil e R$ 3 mil/mês a 4% real: ~29 anos; a 6%: ~24 anos.
- R$ 5 mil/mês: R$ 1,5 mi (4%), ~R$ 1,71 mi (3,5%), ~R$ 1,03 mi (perpetuidade a 6%).
- AUVP: IPCA + 5-6% → R$ 5 mil/mês ≈ R$ 1 milhão [A:m69vI9gh0FU]; um vídeo antigo usa 8% sem
  dizer se é real (R$ 4.500 → R$ 681 mil) [A:j6z-8Sq2mU0].
