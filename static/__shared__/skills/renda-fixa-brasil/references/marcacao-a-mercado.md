# Marcação a mercado e ciclo de juros

Legenda: **(v. 2026-12-27)** = número volátil; reverificar via `regras-financeiras-vigentes-br`.

## Sumário

1. Mecânica da "gangorra"
2. Método — ler e decidir sobre marcação a mercado
3. Regras de decisão por ciclo de juros
4. Exemplos históricos (só ilustram o mecanismo)
5. Erros comuns
6. Divergência entre as fontes e leitura de especialista

## 1. Mecânica da "gangorra"

- Segurança não é ausência de oscilação. Prefixados e IPCA+ oscilam todo dia; só entregam a taxa
  contratada no vencimento; a perda só se realiza na venda antecipada [S:AT1CSLrcL_I]
  [S:_PnvwMvYnNU] [S:8XP8HqFvQhI].
- Juro sobe, preço cai; juro cai, preço sobe. Quanto maior a **duration** (prazo médio ponderado
  do fluxo), maior o balanço [A:EnRfg7tKHLQ]. IPCA+ longo oscila quase como bolsa [C:9.4]
  [C:9.6].
- Pelo lado do emissor (leitura do curso): com aversão a risco o governo precisa oferecer taxa
  maior e o preço cai; com otimismo a demanda sobe e o preço sobe [C:Hangout 06].
- Pós-fixado (Tesouro Selic, CDI) é a única família de renda fixa praticamente sem risco de
  mercado; o Tesouro Reserva é colocado e resgatado ao par, sem marcação (v. 2026-12-27).
- Venda antes do vencimento recebe o preço de mercado; o Tesouro garante a recompra diária, mas
  não o preço de curva.
- Produto que "nunca oscila" está marcado na curva, não está sem risco [S:LhdcCpqQqH0]
  [C:Hangout 13].

## 2. Método — ler e decidir sobre marcação a mercado

Consolida [S:8XP8HqFvQhI] [S:AT1CSLrcL_I] [S:_PnvwMvYnNU] [S:ZMq8hAUT3ZA] [S:4pWt49P4RtU]
[A:EnRfg7tKHLQ] [C:9.2] [C:Hangout 06].

**Entrada:** posição em Prefixado ou IPCA+ (Tesouro).

1. **Mecânica do título:** o prefixado vale R$ 1.000 no vencimento; o IPCA+ vale R$ 1.000
   corrigidos pelo IPCA desde a criação, por isso custa mais de R$ 1.000.
2. **No extrato**, compare o valor de curva (taxa contratada) com o valor de mercado, ou sua taxa
   com a taxa ofertada hoje no mesmo título. As duas convergem no vencimento [C:Hangout 06].
3. **Abaixo da curva e sem precisar do dinheiro:** não faça nada; carregue até o vencimento.
4. **Bem acima da curva** (o título já entregou boa parte do retorno total):
   - vender pode compensar; desconte o IR da venda;
   - pese o **risco de reinvestimento**: a alternativa pode estar cara [A:EnRfg7tKHLQ];
   - mantido, o título passa a render daqui em diante só a taxa de mercado atual, não a
     contratada [C:Hangout 06].
5. **Regra de saída do curso (preferível à decisão discricionária):** se a valorização
   desequilibrou a carteira, venda **só a parte que excede o peso-alvo** da classe e realoque
   nas classes abaixo do alvo. Não venda tudo, não venda por previsão de juros [C:Hangout 06].
   Mecânica de rebalanceamento: `alocacao-de-carteira`.
6. **Especular com queda de juros** (só se a estratégia escrita autorizar uma parcela tática):
   - só título público (CDB e crédito privado não têm liquidez para isso);
   - só uma fração da parcela inflacionária;
   - prazo de 2 a 5 anos e estômago para a curva abrir mais antes de fechar [A:EnRfg7tKHLQ].
7. **Não use Tesouro Selic** para essa estratégia: ele quase não marca.

**Saída:** manter, realizar parcialmente para rebalancear, realizar tudo ou não entrar.

## 3. Regras de decisão por ciclo de juros

- Se o dinheiro pode ser preciso antes do vencimento, então não use prefixado nem IPCA+, porque
  podem estar abaixo da curva no dia [S:FFKGBZc6G_A] [S:iZQcONAnOts] [C:9.1].
- Se o horizonte é inferior a ~5 anos, então prefira CDI líquido a IPCA+ longo [A:IdTttKoVQj0].
- Se a Selic está alta e há tendência de corte confirmada, então prefixados e IPCA+ longos tendem
  a valorizar e o pós-fixado perde atratividade. Um único corte pode ser "voo de galinha"
  [S:ZMq8hAUT3ZA] [S:8XP8HqFvQhI].
- Se os juros estão em alta, então não compre prefixado longo para especular: o preço tende a
  cair e a taxa futura tende a ser melhor [S:8XP8HqFvQhI].
- Se a Selic está baixa, então prefira pós-fixado em prazos médios, porque a média brasileira
  tende a voltar a subir — premissa histórica, não lei [S:7OROKjIO4fY].
- Se o mercado inteiro espera queda de juros, então desconfie de prefixados baratos para o
  emissor: o indexador que todos querem é o mais caro. Mantenha indexadores variados
  [S:mx9eW_-GdSc].
- Se a decisão depende de prever juros, câmbio, eleição ou reforma, então não a tome fora da
  regra da alocação: o mercado já precifica o cenário e projeções como o Focus erram com
  frequência [C:Hangout 04] [C:Hangout 05] [C:Hangout 12]. As regras táticas acima valem só para
  a parcela que a estratégia escrita autorizar.
- Se a eleição se aproxima, então mantenha o plano: é risco conhecido a cada 4 anos
  [S:mx9eW_-GdSc] [C:Hangout 04] [C:Hangout 08] [C:Hangout 09].

Indicadores que mudam decisões de renda fixa (leitura, não gatilho): Selic e Copom (reunião a
cada ~45 dias; próximo Copom 26–27/01/2027, v. 2026-12-27); Focus (mediana semanal das
projeções, segundas-feiras) [A:s1e_oknEsP0]; PMI (acima de 50 = expansão; antecipa PIB e direção
dos juros) [A:XvF0J9Qcpag]; juro real (nominal deflacionado por divisão).

## 4. Exemplos históricos (só ilustram o mecanismo)

- Prefixado perto de 17% a.a. no início de 2016; taxa saltou ~2 p.p. num dia no Joesley Day
  (2017) [C:9.2].
- IPCA+ 2035 comprado a IPCA + 7,72% em 2016 negociava a IPCA + 5,23% em 2018 e quase dobrara de
  valor [C:Hangout 06].
- IPCA + 8% em 2026 tratado como taxa "excepcional" [A:EnRfg7tKHLQ]; taxa de momento,
  reverificar no site do Tesouro.
- Taxas de época do curso (prefixado ~7,9%–9,6%; IPCA+ ~4,8%–5,2%; NTN-F ~10%) estão
  **desatualizadas**; consulte as taxas do dia.

## 5. Erros comuns

- Confundir o valor de mercado com a curva contratada e achar que perderá se esperar o vencimento
  [C:Hangout 06].
- Achar que renda fixa não tem risco de mercado [C:9.2] [C:9.4].
- Vender IPCA+ ou prefixado antes do vencimento numa alta de juros, por pânico [C:9.2]
  [C:Hangout 06].
- Usar IPCA+ ou Prefixado como reserva [S:AT1CSLrcL_I].
- Especular com CDB ou crédito privado (sem liquidez de secundário).

## 6. Divergência entre as fontes e leitura de especialista

- O canal Sardinha, em vídeos antigos, descreve especular com título público como praticamente
  sem risco porque "basta esperar o vencimento" [S:8XP8HqFvQhI] [S:NInSiDEi_Y4]; ele mesmo
  reconhece depois que é especulação [S:cPw7F_IJze0].
- O AUVP classifica como especulação, limita a uma fração, com prazo de 2 a 5 anos, e acrescenta
  o risco de reinvestimento [A:EnRfg7tKHLQ].
- O curso não especula: leva ao vencimento e, se valorizou, vende só o excesso sobre o peso-alvo
  [C:Hangout 06] [C:9.6].
- **Leitura de especialista:** a regra do curso é a mais robusta para famílias, porque troca uma
  decisão discricionária (vender na hora certa) por um gatilho mecânico que obriga a vender alto
  e comprar baixo. A fração tática do AUVP só cabe se estiver escrita na estratégia. Contraponto
  ao "basta esperar": esperar tem custo de oportunidade e, no prefixado, risco de inflação; quem
  precisar antes realiza a perda [A:EnRfg7tKHLQ].
