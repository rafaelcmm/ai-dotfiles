# SAC, Price, CET, amortizar ou investir, portabilidade

Estrutura do financiamento já contratado ou em contratação: sistema de amortização, custo
efetivo, indexador, seguros, a regra do spread para amortizar ou investir, como amortizar e
portabilidade. Números voláteis datados; reverifique via `regras-financeiras-vigentes-br`.

## Sumário

1. [Estrutura do financiamento](#estrutura-do-financiamento)
2. [Método: amortizar ou investir](#metodo-amortizar-ou-investir)
3. [Como amortizar](#como-amortizar)
4. [Portabilidade e renegociação](#portabilidade-e-renegociacao)
5. [Números de referência](#numeros-de-referencia)
6. [Erros comuns](#erros-comuns)
7. [Divergências e leitura de especialista](#divergencias-e-leitura-de-especialista)
8. [Posições opinativas e contrapontos](#posicoes-opinativas-e-contrapontos)

## Estrutura do financiamento

- **Compare custo efetivo, nunca taxa nominal nem parcela.** O CET soma juros, IOF, seguros e
  tarifas e é a única taxa comparável entre ofertas. Escolher pela menor parcela alonga o prazo
  e multiplica os juros totais [S:KXz3eA1bqIk] [S:BlUTgwD0Uy8] [S:t_kZSi26Jeg].
- **SAC na dúvida.** Amortização constante, juros e parcela decrescentes; as últimas parcelas
  são quase só amortização. A Price (parcela fixa, começo quase só juros) só serve a quem
  precisa de parcela fixa ou a prazos curtos [S:zH-Hlv2vda4] [S:J6sjmko5Kv0]. Com a mesma
  taxa, a Price não é mais cara: soma mais juros porque o saldo cai mais devagar. A SAC vence no
  risco (saldo menor mais cedo, parcela que cai enquanto renda e aluguel sobem) e quando o banco
  cobra taxa menor nela. A primeira
  parcela SAC é maior: confira se cabe no teto de 25% (ver `alugar-ou-financiar.md`).
- **Indexador:** prefira TR ou prefixado e evite IPCA [S:J6sjmko5Kv0] [A:8CitXBnyi3M]. A TR
  fica perto de zero com Selic baixa, mas não é zero com Selic alta (0,1686% ao mês no período de
  23/12/2026 a 23/01/2027, cerca de 2,0% a.a. se mantida; verificado em 2026-12-27, reverificar
  via regras-financeiras-vigentes-br). Ao simular, some uma estimativa da TR à taxa.
- **Seguros MIP e DFI** são obrigatórios. O MIP quita só em morte ou invalidez permanente,
  **não em desemprego**; o DFI cobre danos ao imóvel [S:0VnHw53dUgo] [S:J6sjmko5Kv0]. Por isso
  a reserva de emergência e o seguro de renda são decididos à parte (ver
  `reserva-emergencia` e `protecao-familiar-seguros`).
- **Garantia:** o imóvel fica em alienação fiduciária até a quitação e é retomável na
  inadimplência [S:jRyY2sQeE24] [A:8CitXBnyi3M]. A impenhorabilidade do bem de família (Lei
  8.009/1990) não protege contra a dívida do próprio financiamento: é a exceção do art. 3º,
  II; IPTU e condomínio também são exceções (inciso IV) (CONFIRMADO em 2026-12-27; ver V3 em
  `regras-financeiras-vigentes-br`).
- Num financiamento de 30 anos, o total pago passa de duas vezes o financiado [C:Hangout 02].
  Gere a tabela com `python3 scripts/alugar_vs_financiar.py tabela` para o caso real.

## Método: amortizar ou investir

Consolida a regra do spread CET × rendimento líquido [S:qDE-vn1XugI], a amortização pelo prazo
[S:J6sjmko5Kv0], antecipar as últimas parcelas na SAC [S:KXz3eA1bqIk], "amortizar ou investir"
[S:HP5-1fzz5Tw], a gestão do financiamento após contratado [A:8CitXBnyi3M] e, do curso, a
saída do financiamento longo [C:Hangout 02] e as respostas sobre amortização [C:Hangout 04]
[C:Hangout 06]. O subcomando `amortizar` do script faz os passos 1 a 4.

1. Obtenha o **CET do contrato** e a tabela de evolução do saldo (extrato do banco).
2. Calcule a **taxa líquida** de um investimento de baixo risco e liquidez comparável: taxa
   bruta menos IR regressivo (22,5% até 180 dias; 20% até 360; 17,5% até 720; 15% acima de 720
   — Lei 11.033, art. 1º; CONFIRMADO em 2026-12-27). Correção: [S:qDE-vn1XugI] diz que passar
   de 365 dias leva a 15%; o correto é 17,5% até 720 dias.
3. **CET > taxa líquida → amortize.**
4. **CET < taxa líquida → pode manter investido**, com duas condições: disciplina para não gastar
   o caixa e monitoramento para quitar quando o spread acabar [S:qDE-vn1XugI] [A:8CitXBnyi3M].
   O curso inclui na comparação o retorno de investir em si mesmo (aumentar a renda)
   [C:Hangout 06].
5. **Filtro de perfil, que prevalece sobre a matemática na casa única de família de classe
   média: quite.** Alavancagem fica para patrimônio alto ou imóvel de investimento
   [S:qDE-vn1XugI] [S:HP5-1fzz5Tw] [S:0VnHw53dUgo]. O curso, na prática, recomenda quitar
   mesmo dívida barata pela tranquilidade, ainda que possa ser financeiramente pior
   [C:Hangout 06] [C:Hangout 04].
6. **Reserva antes da amortização.** 13º e bônus vão primeiro para a reserva de emergência, se
   ela não existe; depois para amortizar ou outro objetivo [C:Hangout 06].
7. **Revise a cada ciclo de juros** (ver Portabilidade).

**Saída:** decisão por spread, ajustada pelo perfil, com a reserva preservada.

## Como amortizar

- **Escolha "reduzir prazo", não "reduzir prestação".** Na SAC as últimas parcelas são quase só
  amortização, então cada valor extra apaga vários meses [S:KXz3eA1bqIk] [S:J6sjmko5Kv0]
  [C:Hangout 02]. Exceção prática: quando a parcela atual aperta o orçamento acima do teto,
  reduzir a prestação é gestão de risco, não otimização (leitura de especialista).
- **Fontes:** 13º, bônus, sobras e FGTS (regras de uso em `condicoes-do-credito-mcmv-fgts.md`).
  Valores pequenos e recorrentes já têm efeito grande [S:HP5-1fzz5Tw].
- **Conta de bolso da SAC:** valor extra ÷ amortização mensal = número de parcelas finais
  eliminadas; os juros evitados são os que essas parcelas carregariam. Exemplo do curso:
  amortização mensal de R$ 400, adiantar R$ 4 mil elimina 10 parcelas e cerca de R$ 9 mil de
  juros [C:Hangout 04]. A economia real sai da tabela do contrato.
- **Aumente a renda para acelerar:** renda maior, poupança recorrente e amortizações
  extraordinárias pelo prazo é a receita do curso para sair de 30 anos [C:Hangout 02]
  (ver `aumento-de-renda`).

## Portabilidade e renegociação

- Com juros caindo, peça portabilidade para outra instituição, ou use a ameaça dela para
  negociar; se a taxa não cair, amortize pontualmente [A:8CitXBnyi3M] [S:5CvA2PQscO4].
- **Norma (CONFIRMADO em 2026-12-27):** Res. CMN 5.057/2022, alterada pelas Res. 5.112/2023 e
  5.265/2025. A portabilidade é gratuita: os custos "não podem ser repassados ao devedor"
  (art. 15), com infraestrutura do Open Finance. Reverificar via
  regras-financeiras-vigentes-br.
- Na portabilidade compare o **CET novo com o saldo devedor e o prazo restante**, não só a taxa;
  confira seguros do novo banco e custos de registro.
- Para crédito com garantia real, cote em várias instituições: o relacionamento bancário pesa
  pouco ali [A:8CitXBnyi3M].
- Renegociação só vale se baixar o CET **e** o saldo total atualizado; proposta que só baixa a
  parcela costuma esconder prazo maior ou taxa pior [C:2.1].
- Um corte de 0,25 p.p. na Selic não barateia o financiamento: o crédito longo segue juros
  futuros mais spread [A:8CitXBnyi3M].

## Números de referência

| Valor | Contexto | Fonte | Status (2026-12-27) |
|---|---|---|---|
| CET 8,2 a 12,5% a.a.; ~13% em banco privado | crédito imobiliário classe média | [S:fk3a0N6fl_M] [S:t_kZSi26Jeg] [A:8CitXBnyi3M] | volátil; refazer com cotação atual |
| total pago > 2× o financiado | 30 anos | [C:Hangout 02] | depende da taxa; recalcular |
| R$ 4 mil = 10 parcelas e ~R$ 9 mil de juros | amortização mensal de R$ 400 | [C:Hangout 04] | ilustrativo |
| IR 22,5 / 20 / 17,5 / 15% | rendimento líquido da alternativa | Lei 11.033 | CONFIRMADO; reverificar |
| IOF regressivo nos primeiros 30 dias | resgate curto | Decreto 6.306, art. 32 | CONFIRMADO; reverificar |
| Selic 13,75%; CDI 13,65%; IPCA 12m 4,82%; TR 0,1686% a.m. | custo de oportunidade e indexador | API SGS do BCB | dez/2026; reverificar |
| Poupança TR + 0,5% a.m. com Selic > 8,5% | indexador/alternativa | Lei 8.177, art. 12 | CONFIRMADO; reverificar |

## Erros comuns

- Comparar financiamento por parcela ou taxa nominal; peça o CET [S:KXz3eA1bqIk]
  [S:5CvA2PQscO4].
- Amortizar reduzindo a prestação sem necessidade de caixa [S:J6sjmko5Kv0] [C:Hangout 02].
- Quitar e zerar a reserva, caindo depois no cheque especial [C:Hangout 07].
- Achar que o MIP cobre desemprego [S:0VnHw53dUgo].
- Esperar o próximo corte da Selic para contratar [A:8CitXBnyi3M].
- Comparar "juros economizados" com "rendimento" em valores nominais de datas diferentes: a
  comparação certa é por valor futuro no mesmo horizonte, que o script já faz.

## Divergências e leitura de especialista

- **Amortizar ou investir.** Sardinha: regra do spread, mas quite a casa de moradia mesmo assim
  [S:qDE-vn1XugI]. AUVP: ambígua, de "nenhuma rentabilidade vence os juros do financiamento,
  quite primeiro" [A:RAapILY2qFE] a "com financiamento a ~13% e Selic perto de 15%, mantenha
  investido e amortize pontualmente" [A:8CitXBnyi3M]. Curso: mesma regra do spread, mas na
  prática quitar pela tranquilidade, e "quitar é o melhor investimento" [C:Hangout 06]
  [C:Hangout 04]. **Leitura de especialista:** Sardinha e curso dizem o mesmo; a frase
  absoluta "quitar é sempre o melhor investimento" é falsa como regra geral (com CET abaixo do
  juro líquido de títulos públicos, investir vence na conta). Robusto: spread como regra,
  filtro de perfil para a casa única da família, reserva antes de amortizar.
- **Ordem entre quitar, reserva e investir.** Curso: quitar dívidas, inclusive o imobiliário,
  antes de investir [C:Hangout 04]; dinheiro extra vai primeiro à reserva [C:Hangout 06]; pode
  usar a reserva para quitar se não empurrar a família ao cheque especial [C:Hangout 07].
  **Leitura:** para o imobiliário barato, "quitar antes de investir" é a parte frágil; ordem
  robusta é reserva, depois amortização acelerada conforme o spread. A ordem geral entre
  dívidas fica em `quitacao-dividas`.
- **Evolução do Sardinha:** de contra todo financiamento (vídeo antigo) [S:KXz3eA1bqIk] a
  "financie, mas quite a primeira casa rápido" (recente) [S:qDE-vn1XugI] [S:HP5-1fzz5Tw].

## Posições opinativas e contrapontos

- **"A casa quitada é a primeira prioridade da vida de quem tem família"** [S:0VnHw53dUgo].
  *Contraponto:* sem reserva, a família que põe toda a liquidez na amortização fica com casa e
  sem caixa. Ordem técnica: reserva primeiro, depois quitação acelerada.
- **"Quitar dívidas é o melhor investimento, inclusive o financiamento imobiliário"**
  [C:Hangout 04]. *Contraponto:* vale para dívida cara; para o imobiliário barato depende do
  spread. O próprio curso formula a regra do spread em outro hangout e admite que quitar pode
  ser pior [C:Hangout 06].
- **Produto ligado ao autor** (ETF de Selic do próprio grupo como "superior" ao Tesouro Selic
  para guardar a sobra) [S:BlUTgwD0Uy8] [S:qDE-vn1XugI]. *Contraponto:* conflito de interesse;
  compare custo total. Detalhe em `renda-fixa-brasil`.
