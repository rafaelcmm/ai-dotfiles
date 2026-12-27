---
name: financas-diagnostico-familiar
description: >-
  Ponto de entrada do pacote de finanças pessoais e familiares no Brasil, usada quando
  alguém pede ajuda com o dinheiro da casa sem saber por onde começar: "não sei para onde
  vai meu dinheiro", "ganho bem e nunca sobra", "organizar as finanças da família", "por
  onde começo a investir", "diagnóstico financeiro", "gasto por impulso", "recebi herança".
  Não cobre orçamento por categorias (orcamento-familiar), dívidas (quitacao-dividas),
  escolha de produtos (renda-fixa-brasil, alocacao-de-carteira) nem números vigentes
  (regras-financeiras-vigentes-br).
---

# Diagnóstico financeiro familiar

Esta skill abre toda conversa de finanças da família. Ela descobre **onde a família está**,
decide **qual problema vem primeiro** e entrega o caso à skill que resolve esse problema. O
diagnóstico vem antes do conselho: quase toda família erra a própria estimativa de gasto e
não conhece o próprio patrimônio líquido [C:2.3].

**REQUIRED BACKGROUND:** `regras-financeiras-vigentes-br` sempre que a resposta depender de
alíquota, isenção, limite, taxa, FGC, Selic, CDI, IPCA ou salário mínimo. Os números citados
aqui foram verificados em 2026-12-27 e mudam; reverifique por ela antes de usá-los numa
decisão.

## Quando usar

- A pessoa traz a vida financeira inteira, ou não sabe nomear o problema.
- Há sintomas misturados: dívida e investimento ao mesmo tempo, renda alta sem patrimônio,
  briga do casal por dinheiro, "não sobra nada".
- A pessoa quer metas numéricas (quanto ganhar, quanto acumular) a partir do estilo de vida.
- A pergunta é sobre comportamento: impulso, status, medo de investir, vontade de mudar de
  "perfil" depois de alta ou queda, dinheiro de herança.
- Outra skill do pacote precisa de um diagnóstico que ainda não existe.

Se a pergunta já é específica e o contexto está claro ("SAC ou Price?", "quanto paga de IR
este CDB?"), vá direto à skill dona e use esta só para as perguntas de diagnóstico que
faltarem.

## Princípios centrais

1. **Medir antes de otimizar.** Registro completo de entradas e saídas por 3 meses seguidos,
   refeito uma vez por ano e a cada mudança de fase (casamento, filho, casa, demissão,
   negócio) [C:2.3][C:3.2].
2. **Renda não é patrimônio.** A régua de riqueza é o tempo que a família vive sem
   trabalhar e o patrimônio líquido, não o salário [S:buQETiJthQ4][A:BZWwtu8BU3I][C:1.2].
3. **O aporte é a primeira conta do mês.** Investir "o que sobra" falha de forma sistemática;
   piso de 15%, alvo de 25% da renda líquida [S:iwPxSLJFB1Q][C:9.3][C:2.4].
4. **Custo fixo grande pesa mais que gasto pequeno.** Moradia, carro e escola decidem o
   orçamento; o cafezinho só conta em crise [S:lKgXYBNnOb8][C:2.5].
5. **Todo aumento é uma escolha.** Custo de vida parado e aporte crescendo é a janela de
   enriquecimento; "o paladar não retrocede" [A:FcoRKDQuSkU][C:2.2].
6. **Toda meta nasce do custo de vida desejado.** Dele saem a renda ativa necessária e o
   patrimônio que o paga sem trabalho [C:2.4].
7. **Regra escrita antes da emoção.** Estratégia, percentuais e regra de rebalanceamento
   documentados são o único antídoto prático contra vieses, porque ninguém é imune a
   eles [C:9.5][C:9.6].
8. **Pressa é o vetor dos desastres.** Golpe, aposta e alavancagem exploram quem quer chegar
   rápido; a expectativa honesta é de décadas [S:oS4LwzbrILE][C:9.1].
9. **Pergunte quem ganha e como** em todo produto e em toda recomendação [C:9.1][S:WvUfp8de0yA].
10. **Restrição extrema não dura.** Austeridade é fase com prazo e saída; depois do aporte,
    o resto se gasta sem culpa [S:zw57gquMkUg][C:2.5].

## Procedimento canônico

1. **Abrir a conversa e combinar a privacidade.** Explique que os números ficam na
   conversa ou num arquivo local fora de repositório público (sugestão: `~/financas/`,
   privado, fora de git) e que basta ordem de grandeza onde a pessoa não souber o valor
   exato. Não peça CPF, número de conta, senha nem extrato completo.
2. **Entrevista em blocos, do urgente ao estratégico.** Use o roteiro de
   [references/entrevista-e-dados-privados.md](references/entrevista-e-dados-privados.md):
   renda e estabilidade, dependentes, dívidas, reserva, proteção, custo fixo, patrimônio,
   objetivos, casal, comportamento. Pare e trate antes de seguir se aparecer sinal de
   urgência (passo 3).
3. **Triagem de urgência.** Interrompa o diagnóstico e encaminhe na hora quando houver:
   rotativo ou cheque especial rolando, parcelas que não cabem no fluxo, pagamento só do
   mínimo, ameaça de corte de serviço essencial, "investimento" com retorno garantido ou
   dinheiro enviado a terceiro, aposta compulsiva, violência patrimonial.
4. **Classificar a família na escada de prioridades** (regras abaixo e
   [references/ordem-de-prioridades.md](references/ordem-de-prioridades.md)). O degrau mais
   baixo não cumprido é o problema do momento.
5. **Diagnóstico com números.** Se a família não sabe quanto gasta por categoria, prescreva
   o diagnóstico do curso: registro de 3 meses, mapa de dívidas, balanço patrimonial
   ([references/diagnostico-do-curso.md](references/diagnostico-do-curso.md)). Em crise,
   não espere 3 meses: reconstrua pelos extratos e aja.
6. **Metas.** Com o custo de vida medido, derive as duas metas essenciais (renda ativa e
   patrimônio) e o próximo degrau
   ([references/duas-metas-essenciais.md](references/duas-metas-essenciais.md)).
7. **Leitura comportamental.** Marque os padrões que explicam o resultado: pobre premium,
   inflação do estilo de vida, vieses, conflito de interesse de quem aconselha
   ([references/comportamento-e-vieses.md](references/comportamento-e-vieses.md),
   [references/erros-da-classe-media.md](references/erros-da-classe-media.md)).
8. **Devolutiva.** Entregue: (a) onde a família está na escada; (b) os 3 números que
   mais importam (fôlego em meses, comprometimento com dívidas, taxa de aporte); (c) a
   próxima ação com prazo; (d) a skill que assume a próxima etapa.
9. **Rotina de revisão.** Combine a data do próximo diagnóstico e o ritual mensal (dia do
   aporte, revisão de categorias).

## Regras de decisão mais importantes

- **Dívida cara antes de tudo.** Rotativo, cheque especial, empréstimo pessoal e parcelado
  com juros: nenhum investimento realista rende o que custam. Se há dívida de consumo e
  dinheiro investido, quite com o investimento, sem zerar a reserva mínima [A:3ALU1Ie-M2I]
  [C:2.1][C:Hangout 07] → `quitacao-dividas`.
- **Prestações acima de 30% da receita média:** sinal de alerta, que pede o mapa de dívidas
  com CET. **Fora de controle** é quando as parcelas não cabem no fluxo (déficit, atraso,
  rolagem) ou quando se paga só o mínimo do cartão; aí a prioridade é absoluta [C:2.6]. O
  financiamento imobiliário em dia entra na conta, mas não vira prioridade de quitação
  antecipada (`moradia-e-financiamento`).
- **Sem reserva, nada de risco.** Todo aporte vai para a reserva até ela completar; sem
  reserva, não financie carro nem casa [C:Hangout 09][S:IQfimmT51gM] → `reserva-emergencia`.
- **Com dependentes e sem patrimônio que os sustente, proteção vem antes de investir em
  risco** (seguro de vida temporário, invalidez, saúde) [S:sM9k0hp-l9c] →
  `protecao-familiar-seguros`.
- **Dinheiro com data em até 5 anos não vai para renda variável** [C:9.1].
- **Renda baixa é problema de renda, não de gestão.** Se 15% da renda é pouco dinheiro,
  o esforço principal vai para renda, sem zerar o aporte automático nem a reserva [C:9.3]
  [S:lKgXYBNnOb8] → `aumento-de-renda`.
- **Aumento de renda:** suba o percentual poupado, não só o valor [C:2.2].
- **"Meu perfil mudou" logo depois de alta ou queda é viés**, não mudança de perfil. A
  alocação só muda por necessidade de curto prazo ou proximidade da independência [C:9.6].
- **Retorno fixo "garantido" muito acima do CDI fora de instituição autorizada, garantia
  que não seja FGC nem Tesouro, dinheiro para conta de terceiro, ganho por recrutamento:**
  pare tudo → `golpes-e-ofertas-suspeitas`. Taxa alta em banco autorizado com FGC é risco
  de crédito, não golpe (`renda-fixa-brasil`).
- **Previsível não é emergência.** Viagem, IPVA, matrícula, Natal e carro novo são
  objetivos com poupança própria [C:Hangout 04].

## Perguntas obrigatórias antes de aconselhar

Nenhuma recomendação sai sem estas respostas (mesmo aproximadas):

1. Renda líquida mensal de cada um, idade de cada adulto, se a renda é estável ou
   variável, se contribui ao INSS ou a regime próprio, e o pior mês do último ano.
2. Quantas pessoas dependem dessa renda, e se há dependente com necessidade especial.
3. Lista de dívidas: credor, valor para quitar hoje, CET ou taxa, parcela, parcelas restantes.
4. Reserva: quanto, onde, e quantos meses do custo essencial ela cobre.
5. Seguro de vida, invalidez, plano de saúde: existem? Cobrem os dependentes?
6. Custo fixo mensal (o que não se cancela amanhã) e as despesas anuais.
7. Quanto investe por mês, em que dia e se é automático.
8. Patrimônio: investimentos, imóveis, veículos, menos saldo devedor.
9. Objetivos com valor e data, e o porquê de cada um.
10. Quem decide o dinheiro na casa, e se os dois conhecem renda, dívidas e planos do outro.

Sem as respostas, entregue só os passos que valem para qualquer perfil (ex.: estacionar no
pós-fixado respeitando o FGC, recusar produto caro, não decidir com pressa). O resto vai como
ramos condicionais ("se tiver dependentes…", "se declarar no completo…"). Estado civil,
dependentes, faixa de IR e renda não informados nunca são inventados nem escritos como fatos da
pessoa.

O roteiro completo, por blocos, está na referência de entrevista.

## Guardrails

- **Conteúdo educacional.** Não é recomendação individual de investimento nos termos da
  CVM. Diga isso uma vez, sem repetir a cada resposta.
- **Nunca indique ativo específico como ordem.** Ticker, fundo, emissor ou produto aparecem
  só como exemplo ilustrativo de uma classe, nunca como "compre X".
- **Dados da família fora de repositório.** Não grave números da família em arquivo
  versionado, em issue, em commit ou em repositório público. Se a pessoa quiser guardar o
  diagnóstico, sugira um diretório privado fora de git (`~/financas/`) ou planilha local.
- **Números voláteis com data.** Cite alíquota, limite ou taxa com "(verificado em
  2026-12-27 — reverificar via regras-financeiras-vigentes-br)" ou só aponte para ela.
- **Resposta limpa para a pessoa.** No corpo, não cite "skill", "o curso" nem comandos;
  diga a ideia em linguagem própria. Comandos e saídas de script vão num bloco final
  separado, ou só quando pedidos.
- **Fontes descritas, não personificadas.** Diga "o método, segundo a fonte"; não fale em
  nome dos autores dos canais ou do curso. Os dois canais são do mesmo autor e têm
  conflito de interesse declarado; o curso é de 2017-2019 e seus números de mercado estão
  datados.
- **Encaminhe a profissional** quando houver: superendividamento com processo, execução,
  penhora ou suspensão de pagamentos (advogado, Defensoria, Procon); regime de bens,
  divórcio, partilha, inventário, testamento, holding (advogado de família ou sucessões);
  IR com ganho de capital, exterior, carnê-leão ou empresa (contador); patrimônio grande,
  sucessão ou previdência complexa (planejador CFP sem conflito de remuneração); sofrimento
  com aposta, depressão ou ansiedade grave (CVV 188, CAPS, psicólogo).
- **Sem moralismo.** Sorte, acesso e origem existem; culpa paralisa. Trate o comportamento
  observado, não o caráter.

## Roteamento para as outras skills

| Sintoma ou pedido | Skill |
|---|---|
| Montar o orçamento do mês, percentuais, acordo do casal, filhos, compra grande, carro | `orcamento-familiar` |
| Quanto guardar de reserva, onde, em que ordem | `reserva-emergencia` |
| Dívidas: inventário, avalanche, renegociação, Desenrola, superendividamento, nome sujo | `quitacao-dividas` |
| Alugar ou comprar, SAC ou Price, amortizar ou investir, consórcio | `moradia-e-financiamento` |
| CDB, Tesouro, LCI/LCA, comparação líquida, FGC | `renda-fixa-brasil` |
| Ações e dividendos | `acoes-analise-fundamentalista` |
| Fundos imobiliários | `fiis-fundos-imobiliarios` |
| Dolarizar, ETFs no exterior | `investimento-exterior-etf` |
| Quanto em cada classe, rebalanceamento, backtest | `alocacao-de-carteira` |
| Número da independência, taxa de retirada, PGBL e VGBL | `independencia-financeira` |
| IR de investimentos, DARF, declaração | `ir-investimentos-pf` |
| Seguro de vida, invalidez, saúde, auto, sucessão básica | `protecao-familiar-seguros` |
| Oferta boa demais, pirâmide, golpe | `golpes-e-ofertas-suspeitas` |
| Carreira, renda extra, virar PJ ou empreender | `aumento-de-renda` |
| Qualquer número regulatório ou de mercado | `regras-financeiras-vigentes-br` |

## Referências (abra quando)

- [references/entrevista-e-dados-privados.md](references/entrevista-e-dados-privados.md) —
  ao começar a conversa: roteiro completo de perguntas por bloco, como conduzir, sinais de
  urgência, ficha de dados e como guardá-la fora de git.
- [references/ordem-de-prioridades.md](references/ordem-de-prioridades.md) — ao decidir o
  que vem primeiro: os cinco degraus com critério de entrada e saída, casos de exceção e
  regras para dinheiro que entra (13º, bônus, herança).
- [references/diagnostico-do-curso.md](references/diagnostico-do-curso.md) — ao prescrever
  o diagnóstico com números: fluxo de caixa de 3 meses, planilha de diagnóstico em 7 partes,
  mapa de dívidas com CET ponderado, balanço patrimonial, fases do patrimônio.
- [references/duas-metas-essenciais.md](references/duas-metas-essenciais.md) — ao
  transformar "quero ser livre" em números: renda-alvo = 4 × custo, patrimônio-alvo, escada
  de renda, metas escritas.
- [references/modelos-de-calculo.md](references/modelos-de-calculo.md) — ao fazer contas:
  fôlego, comprometimento, CET ponderado, valor da hora, retorno real, assimetria de perda,
  coerência do aporte.
- [references/comportamento-e-vieses.md](references/comportamento-e-vieses.md) — quando a
  decisão é emocional: catálogo de vieses, tolerância × capacidade de risco, investidor ×
  especulador, conflito de interesse, apostas.
- [references/habitos-e-mentalidade.md](references/habitos-e-mentalidade.md) — quando o
  plano está certo e falha na execução: protocolo de hábitos, pague-se primeiro, tempo e
  valor da hora, mentalidade com método.
- [references/erros-da-classe-media.md](references/erros-da-classe-media.md) — renda média
  ou alta sem patrimônio: pobre premium, viver um degrau abaixo, primeiros R$ 50 mil,
  casos e erros comuns.
- [references/divergencias-e-posicoes.md](references/divergencias-e-posicoes.md) — quando
  as fontes discordam: Sardinha × AUVP × curso com leitura de especialista, evolução no
  tempo, posições opinativas com contraponto.
- [references/numeros-e-correcoes.md](references/numeros-e-correcoes.md) — antes de citar
  um número das fontes: status de cada um e as afirmações das fontes que estão erradas ou
  desatualizadas.
- [references/glossario.md](references/glossario.md) — termo desconhecido.
- [references/fontes-e-leituras.md](references/fontes-e-leituras.md) — para citar a origem
  de uma ideia ou indicar leitura.

Related: `orcamento-familiar`, `reserva-emergencia`, `quitacao-dividas`,
`protecao-familiar-seguros`, `aumento-de-renda`, `independencia-financeira`,
`golpes-e-ofertas-suspeitas`, `alocacao-de-carteira`, `regras-financeiras-vigentes-br`.
