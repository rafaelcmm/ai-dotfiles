# Método Clube do Valor: ranking por EV/EBIT (índice CDV)

Quando abrir: "método do Ramiro", "Clube do Valor", "índice CDV", "múltiplo do adquirente",
"Magic Formula", "ranking EV/EBIT", "seleção quantitativa", ou quando a pessoa quer ações
individuais sem fazer análise qualitativa. Descreve o método segundo a fonte [C:9.6 bônus 5.4]
[C:9.6 RR40][C:Hangout 11]; não é recomendação de usá-lo.

Legenda: † = número volátil, verificado em 2026-12-27 — reverificar via
`regras-financeiras-vigentes-br`.

## Sumário

- [O que é](#o-que-é)
- [Procedimento](#procedimento)
- [Modelo de cálculo em planilha](#modelo-de-cálculo-em-planilha)
- [Por que funcionaria, segundo o curso](#por-que-funcionaria-segundo-o-curso)
- [Quando preferir e quando não](#quando-preferir-e-quando-não)
- [Conflitos com o método de qualidade](#conflitos-com-o-método-de-qualidade)
- [Ressalvas](#ressalvas)

## O que é

Value investing quantitativo inspirado no múltiplo do adquirente de Tobias Carlisle e
próximo da Magic Formula de Greenblatt (que combina preço por EV/EBIT e qualidade por ROIC),
usando só a parte de preço. O curso usa a carteira teórica resultante ("Índice CDV") também
como proxy de ações Brasil no backtest de alocação (`alocacao-de-carteira`).

## Procedimento

1. Exportar o screening de todas as ações de um site de indicadores para uma planilha.
2. Eliminar liquidez média diária (2 meses) abaixo de R$ 150 mil (valor nominal de 2019,
   corroído pela inflação desde então; corrija antes de usar).
3. Eliminar margem EBIT zero ou negativa: único filtro de qualidade.
4. Eliminar EV/EBIT exatamente zero (dado faltando: valor de mercado ou lucro ausentes).
5. Ignorar o setor financeiro (bancos e seguradoras), para o qual o EV/EBIT não faz sentido.
6. Ranquear do menor EV/EBIT (o mais barato) para o maior. EV negativo com EBIT positivo vai
   para o topo.
7. Comprar as mais bem colocadas, em pesos iguais, no número de ações definido antes por
   escrito. A aula usa as 30 primeiras como universo e testa carteiras de 5 a 30 ações;
   pesos iguais dão de 3 a 10% por nome numa carteira de 10 a 30.
8. Não aplicar julgamento qualitativo: a empresa que "parece feia" ou está num escândalo
   fica, porque é por isso que está barata.
9. No início de cada trimestre, refazer o ranking: vender quem saiu, comprar quem entrou,
   sempre pesando corretagem e IR antes de cada troca.

O curso pede para aplicar o método só depois de entender risco, diversificação e vieses,
porque sem isso o investidor abandona a estratégia na primeira queda forte. Na aula ao vivo,
a mesma lógica responde a "como escolher ações e quando vender": um ranking por dados
fundamentalistas que dispensa acompanhamento diário e reduz o viés emocional [C:Hangout 11].

## Modelo de cálculo em planilha

- Entradas: screening completo (liquidez de 2 meses, margem EBIT, EV/EBIT, setor).
- Fórmulas: EV = valor de mercado (número de ações × preço) + dívida total − caixa;
  múltiplo = EV ÷ EBIT; filtros de liquidez, margem EBIT, EV/EBIT ≠ 0 e exclusão do setor
  financeiro; posição = ordem crescente do múltiplo.
- Saída: lista ordenada; as primeiras formam a carteira em pesos iguais, revista a cada
  trimestre.
- Custo da troca: vendas de ações acima de R$ 20 mil no mês tributam o ganho do mês inteiro
  a 15%† (isenção pelo volume vendido; Lei 11.033). Estime isso antes de adotar a troca
  trimestral; o histórico do método não inclui custos nem impostos.

## Por que funcionaria, segundo o curso

Lucros e retornos excepcionais atraem concorrência e regridem à média; os investidores
extrapolam o passado recente, o que deixa as baratas baratas demais (De Bondt e Thaler).
Resultados citados: em estudos americanos, o múltiplo do adquirente teria rendido cerca de
2% ao ano a mais que a Magic Formula, com quedas e volatilidade um pouco maiores; e um
backtest brasileiro da gestora do próprio autor (até cerca de 33% ao ano, perto de dois
terços dos meses positivos contra cerca de 60% do Ibovespa). O segundo número é
**autopromocional e não verificável**; não use como expectativa.

## Quando preferir e quando não

Preferir quando:
- a pessoa quer um processo que dispense opinião sobre empresas e aceita comprar o que
  assusta;
- a carteira comporta 15 a 30 nomes em pesos iguais;
- há tempo e disposição para revisão trimestral com trocas, e o custo tributário delas foi
  estimado.

Não preferir quando:
- a carteira é pequena (menos de 15 nomes): ETF amplo é melhor que qualquer seleção;
- a pessoa não aguentaria anos abaixo do índice sem abandonar o método;
- o objetivo é renda: o método exclui bancos e seguradoras e ignora DY;
- não tolera giro: vendas acima de R$ 20 mil no mês pagam 15%† sobre o ganho.

Regra de decisão: se adotou o ranking, não tire dele a empresa que assusta. Se não consegue
fazer isso, o método não é para você; quem veta as primeiras colocadas faz outro método,
sem histórico [C:9.6 bônus 5.4].

## Conflitos com o método de qualidade

- O ranking exclui bancos e seguradoras, primeiro setor da lista de pagadoras do Sardinha.
  Quem combina os dois precisa de régua própria para financeiras (P/VP, ROE contra Selic,
  payout).
- Saída: no método do curso não há leitura de RI nem quarentena; sai quem deixou o ranking.
  Escândalo não é motivo para tirar a empresa. Aplicar por cima os gatilhos qualitativos do
  Sardinha significa deixar de seguir o método que se diz testar.
- Estatais tendem a aparecer bem colocadas num ranking só por preço, pelo desconto de risco
  político [S:CMawPwARMso].
- Liquidez: o corte do curso amplia o universo para onde o prêmio de valor costuma estar
  (pequenas e esquecidas), mas aumenta o risco de liquidez, que o curso reconhece piorar em
  crises [C:9.4]. Para posições de poucos milhares de reais, o corte corrigido pela inflação
  basta; para maiores, o de R$ 2 mi/dia dos canais é mais seguro.

## Ressalvas

- Leitura de especialista: entre os métodos ativos, o quantitativo é mais replicável e menos
  sujeito a viés, mas gira mais (custo e IR) e se apoia em resultados divulgados pela
  gestora do autor. A nota do Sardinha é mais lenta e adaptável, mas depende do julgamento
  de quem a aplica. Nenhum dos dois tem evidência independente nesta base.
- O prêmio de valor teve longos períodos negativos; o método vende gestão do autor como
  alternativa, conflito de interesse [C:9.6 RR40].
- "A pessoa comum deve ter humildade e não tentar escolher empresas excepcionais" é um
  argumento forte que converge com Bogle [A:K0qNJ54ybrM]; levado ao fim, recomenda ETF
  amplo, e não um ranking que exige disciplina maior que a de um buy and hold de qualidade.
- Dados do curso são de 2018 e 2019; sites, liquidez e número de empresas mudaram. Fontes
  gratuitas de dados podem ter falhas que um screening cego herda.
- Leituras: *Quantitative Value* (Gray e Carlisle), *The Acquirer's Multiple* (Carlisle),
  De Bondt e Thaler sobre sobrerreação; ver `leituras-recomendadas.md`.
