# Prazo, risco e função: quanto e qual renda fixa a família carrega

Legenda: **(v. 2026-12-27)** = número volátil; reverificar via `regras-financeiras-vigentes-br`.
Esta referência cobre a renda fixa **dentro** do plano. Alocação-alvo da carteira inteira,
backtest, carteiras-modelo e rebalanceamento ficam em `alocacao-de-carteira`; patrimônio-meta e
carteira rentista em `independencia-financeira`; tamanho da reserva em `reserva-emergencia`.

## Sumário

1. Princípios centrais
2. Regra de prazo (Fórmula 1-5-5+) aplicada à renda fixa
3. Método — montar o bloco de renda fixa por função
4. Planilha de composição de curto e médio prazo (modelo do curso)
5. As três famílias de renda fixa e os quatro riscos
6. Quanto de renda fixa ter (resumo; decisão em alocacao-de-carteira)
7. Juro real e metas
8. Contraindicações e situações especiais
9. Erros comuns de função e prazo

## 1. Princípios centrais

1. Renda fixa é empréstimo com regras definidas na contratação; pode dar prejuízo por venda
   antecipada e por calote [S:tKMe-Fa_fcg] [C:9.2] [C:1.4].
2. Cada dinheiro tem uma função, e a função com o prazo escolhe o título: liquidez pede
   pós-fixado; meta nominal com data pede prefixado até o vencimento; poder de compra no longo
   prazo pede IPCA+ sem cupom; renda pede fluxo [S:FFKGBZc6G_A] [S:JsEbJreftV4] [S:FCE2XAG06rU].
3. Estratégia antes do ativo: não existe "melhor investimento" universal; objetivo, prazo,
   tolerância e alocação vêm antes, e o título decorre [C:Hangout 05] [C:Hangout 12] [C:Bônus 9].
4. A meta é ganho real, não "bater o CDI" [A:cHgp-HpuNg8] [S:TLmowvoBFvI] [C:9.7] [C:Hangout 03].
5. Primeiro proteger, depois multiplicar: −10% exige +11,1% para recuperar; −20%, +25%; −50%,
   +100%; −90%, ×10 (1 ÷ (1 − queda) − 1) [C:9.1] [C:Hangout 12].
6. Uma fatia pós-fixada é amortecedor e munição: é a única classe que não cai de preço quando as
   outras caem e financia o rebalanceamento [C:Hangout 12].
7. Com sobra pequena, o maior retorno está em aumentar a renda; a renda fixa entra primeiro como
   reserva [C:1.4] [C:9.3] [C:Hangout 07] [C:Hangout 08] (ver `aumento-de-renda`).
8. Não existe almoço grátis: rentabilidade alta, garantida e sem risco é marca de pirâmide
   [S:72R4BqVn4rw] [S:NqdajK3xxsM].

## 2. Regra de prazo (Fórmula 1-5-5+) aplicada à renda fixa

Segundo o curso [C:9.1] [C:9.2] [C:9.3] [C:Bônus 9] [C:Hangout 04] [C:Hangout 13]:

- **Curto (até 12 meses):** só pós-fixado com liquidez diária (Tesouro Selic/Reserva, CDB ~100%
  do CDI com liquidez, fundo DI barato, LCI/LCA de CDI depois do prazo mínimo).
- **Médio (1 a 5 anos):** qualquer renda fixa (pós, pré ou IPCA+) com vencimento casado com a
  data; cabem CDBs sem liquidez de bancos médios dentro do FGC; nada de renda variável,
  multimercado ou fundo volátil.
- **Longo (mais de 5 anos):** alocação estratégica, que pode incluir renda variável
  (`alocacao-de-carteira`).

Notas: o curso usa limites um pouco diferentes conforme a aula (curto "até 1–2 anos", longo "10
anos ou mais" num hangout [C:Hangout 06]); adote 1 e 5 anos como padrão e alargue o curto com
renda instável. O veto a renda variável até 5 anos é coerente com o dado do curso de que ~20%
das janelas de 5 anos do Ibovespa (1996–2018) tiveram perda, contra 0% nas de 10 anos [C:9.4]. O
canal Sardinha usa corte mais longo (~10 anos) [S:rJ1Njsa2GrA]; a AUVP prefere CDI líquido a
IPCA+ longo abaixo de 5 anos [A:IdTttKoVQj0].

Regras de decisão derivadas:
- Se o objetivo vence em até 1 ano, então só pós-fixado líquido [C:9.1] [C:Bônus 9].
- Se vence entre 1 e 5 anos, então renda fixa com vencimento até a data, diversificada entre pós,
  pré e inflação [C:Hangout 04] [C:Hangout 13].
- Se o dinheiro já está numa aplicação volátil e o objetivo é de 1 a 4 anos, então resgate e
  realoque em renda fixa, mesmo após queda [C:Hangout 13].
- Se o prazo é menor que 30 dias, então evite produtos com IOF regressivo: em ~15 dias o IOF come
  metade do rendimento [S:piCLfWcA1JU] [S:gb01p_axVSs] [C:Hangout 10]. O IOF vale para toda renda
  fixa tributada (CDB, caixinha, Tesouro Selic, fundo DI); a poupança não paga IOF, mas só
  rende no aniversário mensal: dinheiro que sai em menos de 30 dias rende pouco em qualquer lugar
  [S:2d8RUQPeDKg].
- Se uma parte do dinheiro de renda variável passou a ter uso em menos de um ano, então mova essa
  parte para pós-fixado [C:9.6] [C:Hangout 13].
- Se está desempregado ou vivendo de seguro-desemprego, então fique só em renda fixa
  [S:rJ1Njsa2GrA]. Se é indisciplinado para segurar na queda, idem [S:ts4QXrnyp0Q].

## 3. Método — montar o bloco de renda fixa por função

Consolida [S:pVyWAtaWd88] [S:mx9eW_-GdSc] [A:IdTttKoVQj0] [S:2d8RUQPeDKg] [S:rJ1Njsa2GrA]
[S:OtPhGWqS0t4] [C:9.2] [C:9.3] [C:Bônus 9].

1. **Separe por função e prazo:** reserva e dinheiro sem destino → Tesouro Selic/Reserva ou CDB
   de liquidez diária de banco grande; objetivo com data → prefixado ou CDB que vença na data;
   5 anos ou mais e aposentadoria → IPCA+.
2. **Case o vencimento com o objetivo** (método completo em `tesouro-direto-por-objetivo.md`).
   Não coloque em título com carência o dinheiro que pode ser preciso antes [C:9.4].
3. **Identifique o emissor, não a plataforma;** FGC por conglomerado
   (`fgc-e-renda-fixa-bancaria.md`). Para eliminar o risco de crédito, título público; para
   reduzi-lo, FGC e vários emissores [C:9.4].
4. **Compare sempre o líquido** (`comparacao-liquida-e-gross-up.md`).
5. **Pense como o emissor:** o indexador que todos querem é o mais caro; mantenha indexadores
   variados [S:mx9eW_-GdSc].
6. **Leia o contrato;** escadas de vencimento reduzem o risco de reinvestimento [A:IdTttKoVQj0]
   [A:k6TxWN4LuRc].
7. **Mantenha uma fatia permanente em pós-fixado** na carteira de longo prazo; quando as outras
   caem juntas, o peso dela sobe (no exemplo do curso, de 10% para 13%–15%) e ela vira a fonte do
   rebalanceamento [C:Hangout 12].
8. **Dinheiro "para oportunidades" não é objetivo:** para consumo, crie o objetivo antes; para
   investimento, siga a alocação em vez de manter caixa esperando queda [C:Hangout 14].
9. **Priorize sem abandonar o longo prazo:** o ideal do curso é separar 15% da renda para o longo
   prazo e financiar os objetivos próximos com o resto; não deixe um objetivo de médio prazo
   suceder o outro indefinidamente [C:Hangout 04] [C:Hangout 09].

Todos os nomes de arquivo acima são referências desta skill, abertas pelo índice do SKILL.md.

## 4. Planilha de composição de curto e médio prazo (modelo do curso)

Paráfrase da lógica; o arquivo do curso não acompanha esta skill [C:9.3].

- **Entradas (uma linha por objetivo ou fração):** nome, valor-alvo, prazo (curto ou médio),
  família de renda fixa (pós, pré ou inflação), valor a investir hoje. Um objetivo pode virar
  várias linhas (ex.: "mudança" repartida entre pré, pós e IPCA+).
- **Fórmulas:** total = soma dos valores a investir hoje; peso da linha = valor ÷ total; por
  família, soma condicional e peso = soma da família ÷ total.
- **Saída:** composição da renda fixa de curto e médio prazo em R$ e %. Exemplo do curso: pós
  R$ 20 mil (50%), pré R$ 5 mil (12,5%), inflação R$ 15 mil (37,5%).
- **Limitação:** valor-alvo e prazo não entram no cálculo; a planilha não verifica se o dinheiro
  chega à meta nem se o vencimento casa com a data. Cheque com o método de escolha de título e uma
  calculadora de juros compostos.

Antes da planilha, o curso manda listar cada objetivo com data e equivalente financeiro (quanto
custa conquistar, não manter), valor aproximado, e auditar cada um contra a "escada de porquês"
da família, de preferência com o cônjuge [C:9.1] [C:Bônus 9].

## 5. As três famílias de renda fixa e os quatro riscos

Classificação do curso (seis famílias: pós-fixada, prefixada, inflação, ações Brasil, ações EUA,
FIIs; outros profissionais tratam multimercado como classe própria) [C:9.2]:

- **Pós-fixada** (Selic/CDI): sobe um pouco todo dia; sem risco de mercado.
- **Prefixada:** taxa conhecida na compra; oscila no caminho; exposta à inflação.
- **Inflação** (IPCA + taxa): protege poder de compra; a mais volátil das três.

Matriz dos quatro riscos [C:9.4]:
- **Mercado:** reduz-se com diversificação, mede-se pelo desvio-padrão; existe em pré e IPCA+ e
  em toda renda variável; não existe no pós-fixado.
- **Inflação:** atinge sobretudo o prefixado; o IPCA+ repõe pela parte indexada; o pós-fixado
  tende a acompanhar porque o BC sobe a Selic contra a inflação (ex. do curso: Selic 14% contra
  IPCA 10,62% em 2015–2016).
- **Crédito:** só no crédito privado, em qualquer indexador; reduz-se com FGC e pulverização;
  evita-se com título público.
- **Liquidez:** não conseguir vender quando precisa, ou só com desconto (CDB com carência de 2
  anos, papel pouco negociado); piora em crises.

Diversifique **dentro** da renda fixa por tipo (público × privado), vencimento, liquidez (diária,
1, 2, 3+ anos) e emissor [C:9.4]. Use a matriz como primeira leitura de carteira herdada ou
montada sem plano: para cada ativo, família e riscos presentes; para a carteira, riscos não
cobertos.

## 6. Quanto de renda fixa ter (resumo)

- Sardinha: mínimo de 10%–15%, recomendável 20%–25% para quem tem renda variável
  [S:xkBj0dGy92E]; depois dos 40, carteira de proteção com 50%–60% ou mais em renda fixa
  [S:iWH7kzcS3qQ] [S:mXwwQxZ-9Qk].
- AUVP: a renda variável precisa superar o IPCA+ soberano para merecer espaço [A:EnRfg7tKHLQ].
- Curso: carteiras-modelo ilustrativas de 70% (conservadora), 40% (moderada) e 0% (arrojada) em
  renda fixa, calibradas pela maior queda tolerável testada em backtest; mas sempre uma fatia
  pós-fixada [C:9.6] [C:Hangout 03] [C:Hangout 12].
- **Leitura de especialista:** a fatia definida pela maior queda tolerável é a mais defensável; a
  carteira "arrojada" sem renda fixa contradiz o próprio curso — mantenha um piso de pós-fixado. O
  rótulo de perfil não serve ("moderado" é 60% em renda variável numa aula e 5%–10% em ações num
  hangout [C:9.6] [C:Hangout 10]); vale a maior queda aceita. Detalhe e backtest em
  `alocacao-de-carteira`.

## 7. Juro real e metas

- Projete em juro real e em reais de hoje; ao viver de renda, gaste só a parte real do rendimento
  [S:TLmowvoBFvI].
- Juro real calcula-se por divisão: (1 + nominal) ÷ (1 + inflação) − 1 [C:Hangout 07].
- Régua do curso de rentabilidade líquida real de longo prazo: >6% excelente; 3%–6% satisfatório;
  <3% ruim [C:Hangout 03]. Com juro alto, o CDI líquido sozinho pode alcançar a régua; compare
  com o CDI líquido do período.
- Premissa de planejamento: 4%–5% real líquido; 6% como cenário otimista (ver divergências).

## 8. Contraindicações e situações especiais

- **Dívida cara em aberto:** nenhum título rende o que rotativo ou parcelamento caro custa;
  quitar vem antes de investir, exceto a reserva mínima [S:SpyWH9U15Ek] [C:Hangout 04]
  [C:Hangout 10]. Critério: dívida que custa mais que a Selic [A:7Jrmzp0EgRw]. Com dívida barata,
  investir pode ser melhor, mas o curso tende a recomendar quitar pela tranquilidade
  [C:Hangout 06]. Ver `quitacao-dividas`. Não quite zerando a reserva [C:Hangout 07].
- **Renda instável, autônomo ou MEI:** reserva maior (até 12× a despesa; 24 meses para renda
  anual/agro), liquidez pesa mais que taxa (desaconselha carência, LCI/LCA longas e IPCA+ fora do
  horizonte), aportes trimestrais ou anuais são aceitáveis; não imobilizar quase todo o capital
  em bem ilíquido [C:9.1] [C:Hangout 05] [S:umeZqmTh0c8] [A:k6TxWN4LuRc]. Empresa da família
  precisa de reserva própria [C:Hangout 09].
- **Sobra mensal pequena:** se os 15% da renda dão menos de R$ 1.000–2.000 por mês, o curso
  prioriza capacitação ou o próprio negócio, mantendo a reserva em renda fixa [C:9.3]
  [C:Hangout 08]. Contraponto: aportes pequenos e constantes em renda fixa real funcionam
  matematicamente; o argumento é motivacional [C:1.4].
- **Carteira pequena (até ~R$ 5–20 mil):** não divida em muitas classes [S:AlT-HEsYo4Y]; o curso
  discorda em parte: com título público, a divisão por família é possível desde cedo [C:9.6].
- **Entrada de patrimônio grande** (herança, venda de imóvel): fracionar via Tesouro Selic e o
  procedimento completo ficam em `alocacao-de-carteira`; o FGC deixa de ser proteção suficiente e
  a sucessão pede assessoria jurídica e tributária.
- **Risco regulatório:** isenções mudam (LCI/LCA em 2027, propostas sobre incentivadas) e as regras
  do FGC mudaram em 2026; planos longos precisam de folga [A:6JK77rbLwHc] [S:gb01p_axVSs].

## 9. Erros comuns de função e prazo

- Achar que renda fixa é dinheiro garantido ou sem risco de mercado [C:9.2] [C:9.4].
- Investir sem reserva e ter de resgatar na hora errada; usar a reserva para viagem, promoção ou
  Natal; não repô-la [C:9.1] [C:Hangout 04] [C:Hangout 07].
- Usar renda variável ou multimercado para objetivo de 1 a 5 anos [C:9.1] [C:Hangout 04]
  [C:Hangout 13].
- Deixar dinheiro parado em casa, na conta corrente ou no caixa da corretora [C:Hangout 10]
  [C:9.2].
- Ficar sem pós-fixado na carteira de longo prazo [C:Hangout 12].
- Mudar a alocação por eleição, manchete ou "meu perfil mudou" [C:9.3] [C:9.6] [C:Bônus 9].
- Encadear objetivos de médio prazo sem nunca começar o longo prazo [C:Hangout 04] [C:Hangout 09].
- Calcular metas com taxa nominal ou com taxa real bruta de IR [C:9.7].
