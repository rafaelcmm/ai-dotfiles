# Acumulação até o número: prazo, aporte, taxa de poupança e réguas

Convenção: números de mercado verificados em 2026-12-27 — reverificar via
`regras-financeiras-vigentes-br`. Fontes [S:id] Sardinha, [A:id] AUVP, [C:aula] curso. A
escolha da carteira de acumulação (alocação, backtest, rebalanceamento) é de
`alocacao-de-carteira`; aqui entra só o que decide prazo e aporte.

## Conteúdo

- Princípios da acumulação
- Método 2 — Simulação em duas fases
- Método 2B — Planilha de IF do curso (meta, acumulação, distribuição)
- Método 3 — Prazo pela taxa de poupança (FIRE)
- Método 4 — Régua de patrimônio por idade
- Viabilidade na meia-idade
- Régua de rentabilidade real
- Regras de decisão
- Erros comuns

## Princípios da acumulação

- **Investir 25% da renda é o padrão; consistência vale mais que intensidade.** Mínimo de 8%
  para não passar necessidade. 50-70% funciona na planilha e costuma falhar no comportamento;
  acima de 50%, cada ponto a mais encurta pouco o prazo
  [S:1s52GX25UKw][S:I57R2Lr3mRE][S:l2ceA9ufqrg][S:K2Y_4jkfTCg][A:m69vI9gh0FU]. O curso usa 25%
  como mínimo [C:2.4] e aceita 15% para o longo prazo quando há objetivos próximos
  competindo [C:Hangout 04].
- **Renda do trabalho é a principal alavanca até ~45 anos.** Investir multiplica, não cria
  [S:I57R2Lr3mRE][S:z99ri8YcCsY][A:iylbfrIKNmM][A:lrIdVsl7YGg]. O curso fala em "sistema de
  receitas" e "sistema de investimentos"; é mais rápido construir o primeiro [C:2.4][C:9.6].
  Renda extra e carreira: `aumento-de-renda`.
- **O começo pesa mais.** Os primeiros R$ 100 mil consomem ~40% do tempo até o milhão
  [S:_bJQDjRdYD8][S:GuunpX6hIVg]. Uma queda de 20% pede +25% para voltar; 50% pede +100%
  [C:9.1]. Proteja o capital inicial.

## Método 2 — Simulação em duas fases

**Entrada:** alvo (ver `numero-de-if.md`), aporte possível, saldo inicial.

1. **Acumulação.** Juros compostos com taxa real de até 8% a.a. e aporte constante em reais de
   hoje, sem reajustar o aporte [S:tI9je5sReX4][S:n6Z8_C-Q5b4]. Horizonte de até 10 anos admite
   a nominal de 11-12% segundo a fonte [S:0euKiWbce3A][S:3u68WrLiLv8]; horizonte longo, sempre
   real. Leitura de especialista: misturar nominal e real confunde o leitor; prefira real
   sempre e líquida de IR e custos.
2. **Renda.** Patrimônio final como valor inicial, sem aportes, com a taxa de retirada
   [S:x7Oa5DVEONY].
3. **Sensibilidade.** O resultado pode ficar perto de 6,5% real em vez de 8% [S:49qN6OBcjJs].
   Rode o pessimista e confirme que o orçamento aguenta.
4. **Ano a ano.** Comece menor e aumente o aporte sempre que a renda subir; só aportes
   crescentes mudam a fase tardia [S:u2Zp4txI2OA][S:GuunpX6hIVg].
5. **Revise todo ano com a rentabilidade real da carteira.** Média só depois de 5 anos;
   retorno composto (média geométrica), não aritmética [C:9.6]; desconto da inflação por
   (1 + retorno) ÷ (1 + IPCA) − 1 [S:lxwP6o6pEVY].

**Atalhos verificados a 8% real:** 10 anos aportando X/mês → renda de ~1,16 X/mês (R$ 3.000 →
R$ 540 mil → ~R$ 3,5 mil); 15 anos aportando metade do salário → renda próxima do salário
(R$ 3.000 → ~R$ 1,01 mi → ~R$ 6,5 mil) [S:u2Zp4txI2OA][S:I57R2Lr3mRE]. Metade do aporte não
dobra o prazo: R$ 4.500/mês → ~R$ 1 mi nominal em 10 anos; R$ 2.000/mês → ~15 anos
[S:lOOtX7Vm3Mw][S:JRPHmoZDfj8]. A 8% real são otimistas; refaça a 4-5%.

**Saída:** prazo e aporte compatíveis, ou o veredito de que a meta muda.

## Método 2B — Planilha de IF do curso (meta, acumulação, distribuição) [C:9.7]

**Quando preferir:** para fechar meta, prazo e duração do patrimônio num modelo só, com a taxa
tirada do backtest da própria carteira em vez de taxa genérica.

1. Taxa real líquida da carteira de longo prazo (no exemplo da aula, 6,5%, do backtest).
2. Meta como perpetuidade mensal: renda ÷ ((1 + taxa)^(1/12) − 1).
3. Acumulação mês a mês: saldo × (1 + taxa)^(1/12) + aporte, até 2.000 meses; primeiro mês que
   cruza a meta. Recalculado com os padrões (R$ 200 mil, R$ 500/mês, 6%): meta de R$ 1,03 mi em
   ~22,7 anos. O exemplo da aula (R$ 100 mil → R$ 950 mil em ~16 anos a 6,5%) não informa o
   aporte; pela conta, ~R$ 2.050/mês.
4. Distribuição: ver `taxa-de-retirada.md` (R$ 1,03 mi, R$ 6 mil/mês, 6% → ~31 anos).
5. Ao atingir a meta, adapte a carteira para fluxo (`carteira-de-renda-usufruto.md`).

**Leitura de especialista:** a taxa do backtest de 2006-2018 é teto; rode 4-5% também. O
script desta skill reproduz a acumulação (forma anual da meta, aporte no fim do mês) e dá a
grade de sensibilidade que a planilha não tem.

## Método 3 — Prazo pela taxa de poupança (FIRE)

Tabela que pressupõe 5% real, retirada de 4% e gasto = (1 − taxa de poupança); valores
recalculados conferem [S:K2Y_4jkfTCg]:

| Taxa de poupança | Prazo |
|---|---|
| 10% | ~51 anos |
| 25% | ~31,6 anos |
| 50% | ~16,4 anos |
| 60% | ~12,2 anos |
| 70% | ~8,6 anos |

Só se considere em regime FIRE a partir de ~50% poupado. Se o FIRE exige abrir mão de anos de
juventude com renda pouco acima do custo de vida, o autor considera a troca ruim: volte a 25% e
trate a IF como "liberdade de escolha", não parar de trabalhar [S:K2Y_4jkfTCg][A:j6z-8Sq2mU0].
O contraponto: o FIRE é matemática de taxa de poupança aplicável a metas parciais (reduzir a
jornada, "lean FIRE").

## Método 4 — Régua de patrimônio por idade

1. Use o salário anual **líquido** recebido.
2. Régua de "chegar bem": **1,5x aos 25, 4x aos 30, 12x aos 40, 29x aos 50**; pressupõe 25%
   investidos desde os 20 anos a ~8% real [S:1s52GX25UKw][A:m69vI9gh0FU]. A AUVP tem versão
   espelhada sem a âncora "aos 50" [A:m69vI9gh0FU].
3. Reserva de emergência fora; imobilizado conta, mas separado [A:m69vI9gh0FU].
4. Quem gasta menos da metade do que ganha divide a régua por dois [S:1s52GX25UKw].
5. Atrás da régua: suba aportes sem pular para 70%; dinheiro extra na velhice compra pouca
   qualidade de vida [S:1s52GX25UKw].

## Viabilidade na meia-idade

Consolida [S:iWH7kzcS3qQ][S:mXwwQxZ-9Qk][S:PdmvYvquD1c][C:Hangout 06].

1. Defina a idade de desaceleração; a empregabilidade cai perto dos 55 [S:mXwwQxZ-9Qk].
2. Patrimônio investível: entram imóveis de investimento; saem casa própria e carro
   [S:iWH7kzcS3qQ].
3. A fonte projeta com juro real de 8% a no máximo 10% [S:iWH7kzcS3qQ]; leitura de
   especialista: otimista demais para quem não pode errar — use 4-5%.
4. **Se não fecha:** trabalhe 5-10 anos a mais ou aporte mais. **Nunca aumente o risco.** Com
   dependentes, seguro de vida (ver `protecao-familiar-seguros`) [S:iWH7kzcS3qQ].
5. Transforme o fim de um gasto grande (filho formado, financiamento quitado) em aporte;
   considere monetizar a casa quitada mudando para região mais barata [S:PdmvYvquD1c]; perto da
   meta, migre aos poucos para ativos de renda.
6. Não conte com as regras atuais do INSS nem com a renda de um único imóvel [C:Hangout 06].
7. Quem começa aos 45 pode precisar poupar bem mais que 25% [S:mXwwQxZ-9Qk].

## Régua de rentabilidade real

Sempre líquida de IR, todas as taxas e inflação [C:Hangout 03]: abaixo de 3% a.a. é ruim;
3-6% satisfatório; acima de 6% na média de longo prazo, excelente (exige renda variável). A
maioria dos investidores fica em 3-4%. Leitura de especialista: com juro alto, o CDI líquido
sozinho alcança ~6,5% real; compare também com o CDI líquido do mesmo período.

## Regras de decisão

- Se tem menos de ~45 anos e aporta pouco, priorize aumentar a renda; acima de 45, acelere os
  aportes [S:I57R2Lr3mRE].
- Renda até ~R$ 5 mil: foco em ganhar mais; R$ 10-15 mil ou mais: o problema costuma estar nos
  gastos [S:_bJQDjRdYD8].
- Antes dos primeiros R$ 100 mil, fique conservador e foque no ritmo: o risco máximo antecipa
  o segundo milhão em no máximo ~1 ano, e uma perda cedo quebra o hábito [S:_bJQDjRdYD8].
- Se a renda aumentou, a diferença vai ao aporte por um tempo antes de subir o padrão
  [A:m69vI9gh0FU][S:1s52GX25UKw].
- Se tende a gastar o disponível, trave o longo prazo em títulos longos e mantenha a reserva
  separada (o "FGTS próprio") [A:MRG_IRtk5TQ][A:ih1BFuL8YmM].
- Se a renda vem de atividade arriscada (empresa própria), compense com carteira mais
  conservadora — sobreposição de risco [A:iylbfrIKNmM].
- Se há objetivos próximos competindo (casamento, terreno), reserve primeiro uma parcela fixa
  para o longo prazo (o curso fala em 15%) e não deixe um objetivo de médio prazo puxar outro
  indefinidamente [C:Hangout 04]. Leitura de especialista: 25% para o longo prazo; 15% só como
  fase curta.
- Se prestações passam de 30% da receita, a dívida vem antes de qualquer plano de IF [C:2.6]
  (`quitacao-dividas`).
- Se recebeu dinheiro extra (13º, bônus, herança), complete a reserva antes; com valores
  grandes, use estratégia com regras escritas, não a espera [C:Hangout 05][C:Hangout 06]
  (entrada de patrimônio grande: `alocacao-de-carteira`).
- Se o aporte necessário não cabe, troque aporte por prazo, ou mude meta, gasto ou renda —
  nunca "mais risco" [C:9.7][C:Hangout 08].

## Erros comuns

- Prometer 50-70% de poupança e desistir no primeiro deslize; faça redução de danos: 15% → 25%
  [S:I57R2Lr3mRE].
- Inflar o custo de vida a cada aumento ("pobre premium") [A:m69vI9gh0FU][S:Xq71gnJODwo].
- Arriscar o capital inicial "para aprender"; separe o dinheiro da aposentadoria do dos sonhos
  [S:0euKiWbce3A][A:gn90Hya--HE].
- Média aritmética de rentabilidades com anos de queda forte [C:9.6].
- Simular décadas com taxa nominal ou descontar a inflação duas vezes [S:P2yMS9jzRzo].
