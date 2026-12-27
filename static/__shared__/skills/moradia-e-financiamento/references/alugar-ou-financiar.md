# Alugar ou financiar a moradia

Método completo da decisão de moradia com orçamento igual, regras de decisão por fase de vida,
venda da casa própria, divergências entre as fontes e posições opinativas. Números voláteis
estão datados; reverifique-os via `regras-financeiras-vigentes-br` antes de usar.

## Sumário

1. [Princípios](#principios)
2. [Método: simulação com orçamento igual](#metodo-simulacao-com-orcamento-igual)
3. [Regras de decisão](#regras-de-decisao)
4. [Vender a casa ou viver de renda do imóvel](#vender-a-casa-ou-viver-de-renda-do-imovel)
5. [Números de referência](#numeros-de-referencia)
6. [Erros comuns](#erros-comuns)
7. [Ressalvas por perfil](#ressalvas-por-perfil)
8. [Divergências Sardinha × AUVP × curso](#divergencias-sardinha--auvp--curso)
9. [Evolução das posições do Sardinha](#evolucao-das-posicoes-do-sardinha)
10. [Posições opinativas e contrapontos](#posicoes-opinativas-e-contrapontos)

## Princípios

- **Fase de vida vem antes da taxa de juros.** Família definida, carreira madura e cidade onde
  se pretende ficar são pré-requisitos. Sem eles, o imóvel prende e descapitaliza; alugar e
  investir é a escolha. Com eles, roda-se a conta [S:JSFGOyw89Z0] [A:RAapILY2qFE]
  [A:8CitXBnyi3M] [S:VSkDMeOh7zg]. O curso trata alugar e investir como financeiramente
  superior em regra, mas aceita comprar antes pela segurança, "sem certo ou errado"
  [C:Hangout 04] [C:Hangout 06].
- **Só se compara com o mesmo dinheiro nos dois cenários.** O inquilino investe a entrada, os
  custos de compra e a diferença parcela − aluguel; o comprador investe a sobra quando o aluguel
  reajustado passa a parcela (na SAC, decrescente). Comparar "só financiar" com "alugar e
  investir" é o erro mais comum do debate [S:5CvA2PQscO4] [S:pEtCF3AkZ7M] [S:fk3a0N6fl_M]
  [S:zH-Hlv2vda4].
- **Custo fixo é o que leva à inadimplência quando a renda cai.** Moradia pura (aluguel ou
  parcela) em 20 a 25% da renda líquida; custo fixo total em 35 a 40% [S:dOmFFOecZG8]
  [S:De_nDBE-wig] [S:kQHA-Fx17fE]. O curso põe o alarme na soma das prestações de dívida:
  acima de 30% da receita média, endividamento fora de controle [C:2.6].
- **Decisão irreversível pede espera e teste do pior cenário** (desemprego, doença): se o pior
  cenário realista quebra a família, não compre [S:Dma8Akr0OJw] [S:Fh8tncW4yyE]. O curso
  aplica a regra dos 30 dias a qualquer compra relevante [C:3.2] [C:Hangout 01].
- **A ferramenta dá indício, não verdade**: projeta com indicadores passados [S:Glru1zkyS40].

## Método: simulação com orçamento igual

É a "calculadora alugar ou financiar" do Investidor Sardinha, consolidada de [S:5CvA2PQscO4]
[S:pEtCF3AkZ7M] [S:fk3a0N6fl_M] [S:zH-Hlv2vda4] [S:VSkDMeOh7zg] [S:Glru1zkyS40]
[S:0VnHw53dUgo] [S:t_kZSi26Jeg] [S:JSFGOyw89Z0], com o filtro de perfil da AUVP
[A:8CitXBnyi3M] [A:RAapILY2qFE] e as ressalvas do curso [C:Hangout 04] [C:Hangout 06]
[C:Hangout 01]. O script `python3 scripts/alugar_vs_financiar.py comparar` executa os passos 6
e 7 (ver `calculadoras-moradia.md`).

**Pré-condição:** entrada e custos de compra já guardados, fora da reserva de emergência. Sem
eles não há escolha: aluga-se [S:pEtCF3AkZ7M] [S:dOmFFOecZG8].

1. **Filtro de vida — as três perguntas** [S:JSFGOyw89Z0]: a família está definida? A
   carreira passou da metade do potencial? O bairro serviria de refúgio por muitos anos?
   Qualquer "não" adia a compra e mantém o investimento. A AUVP põe a fronteira em cerca de 30
   a 35 anos de idade [A:RAapILY2qFE].
2. **Teto de parcela.** Parcela pura em 20 a 25% da renda líquida; parcela mais contas da casa
   dentro dos 35% de custo fixo [S:dOmFFOecZG8]. Teto bancário usual: 30% da renda familiar
   [S:J6sjmko5Kv0] [A:8CitXBnyi3M]. Some a parcela nova às prestações existentes: acima de 30%
   da receita, o curso classifica como fora de controle [C:2.6]. Estourou: reduza o valor do
   imóvel, não estique o orçamento.
3. **Dados reais da região:** aluguel de imóvel equivalente (ordem de grandeza: 0,4 a 0,6% do
   valor ao mês); valorização medida num caso documentado de cerca de 10 anos, com valor de
   escritura e não de memória; índice de reajuste usado localmente (IGP-M ou IPCA)
   [S:JSFGOyw89Z0] [S:pEtCF3AkZ7M]. Para testar histórias de "comprei barato", corrija o valor
   pago pelo CDI na Calculadora do Cidadão do BCB [S:Ujth6vH3xr0].
4. **Dados do crédito:** entrada (20%, ou 30% em vários bancos fora do MCMV), ITBI + cartório +
   registro, prazo, CET da faixa de renda e sistema SAC [S:fk3a0N6fl_M] [S:0VnHw53dUgo]. Num
   financiamento de 30 anos o total pago passa de duas vezes o valor financiado
   [C:Hangout 02]. Detalhes do crédito: `condicoes-do-credito-mcmv-fgts.md`.
5. **Rentabilidade da carteira alternativa.** Taxa de longo prazo, nunca a Selic do dia. O
   canal usa 12% a.a. nominal; a AUVP recomenda 8% como premissa conservadora [S:HP5-1fzz5Tw]
   [S:nIR0hfCLCWI]. O curso trabalha em termos reais líquidos: 6 a 8% acima da inflação como
   expectativa, 6% moderado, 4% conservador [C:Hangout 10] [C:2.6]. Com IPCA 12 meses de 4,82%
   (nov/2026; verificado em 2026-12-27 — reverificar via regras-financeiras-vigentes-br), 12%
   nominal ≈ 6,8% real. Converta por divisão: (1 + nominal) ÷ (1 + inflação) − 1
   [C:Hangout 07]. Use a taxa **líquida de IR** (tabela regressiva em `renda-fixa-brasil`).
6. **Mesmo dinheiro nos dois cenários.** Inquilino investe entrada + custos no mês 1 e depois
   parcela − aluguel; comprador investe aluguel − parcela depois do ponto de virada
   [S:5CvA2PQscO4] [S:pEtCF3AkZ7M].
7. **Patrimônio final e sensibilidade.** Varie reajuste do aluguel (4 a 5%), valorização (em
   torno de 3%) e aluguel. Aluguel baixo em relação ao preço favorece alugar; alto favorece
   financiar [S:fk3a0N6fl_M] [S:t_kZSi26Jeg]. Ao relatar, dê o mês da virada de cada cenário
   rodado, um por um, como em `calculadoras-moradia.md` ("Leitura").
8. **Pondere o não financeiro:** escola dos filhos, adaptação do imóvel, risco de despejo,
   liquidez, e o teste da assimetria [S:VSkDMeOh7zg] [S:0VnHw53dUgo]. O curso dá peso
   explícito: mesmo quando a planilha favorece alugar, segurança, estabilidade e não ser
   despejado podem justificar comprar; o próprio autor do curso declara querer casa própria
   apesar de achar o aluguel financeiramente melhor [C:Hangout 06] [C:Hangout 04].
9. **Prioridades concorrentes.** Entre festa de casamento cara e entrada da casa, o curso
   prioriza o patrimônio [C:3.0]. Para o curso, a casa própria só deixa de ser passivo se houver
   plano de vendê-la, mudar para uma menor e embolsar a diferença [C:2.1].

**Saída:** decisão com números da própria região, sensibilidade lida e fatores não financeiros
nomeados.

## Regras de decisão

- Sem entrada e custos guardados → alugue [S:pEtCF3AkZ7M] [S:dOmFFOecZG8].
- Jovem, solteiro, incerto sobre cidade ou carreira → alugue e invista, porque o imóvel prende
  e repassar financiamento é caro [S:JSFGOyw89Z0] [A:RAapILY2qFE] [S:zH-Hlv2vda4].
- Família formada, renda estável, intenção de ficar → a casa própria é prioridade mesmo se a
  planilha favorecer o aluguel por pouco, porque protege contra desemprego, doença e anos ruins
  [S:0VnHw53dUgo] [S:pEtCF3AkZ7M] [A:8CitXBnyi3M]. O curso reconhece a escolha como legítima
  [C:Hangout 04] [C:Hangout 06].
- Classe média ou média-baixa com a entrada → financiar e investir a sobra tende a vencer,
  porque o aluguel sobe por índice e a parcela SAC cai [S:5CvA2PQscO4] [S:fk3a0N6fl_M]. O curso
  afirma o contrário como regra geral (ver Divergências).
- Muito capital ou imóvel caro (acima de cerca de R$ 500 a 600 mil, valor dos vídeos) → alugar
  tende a vencer, porque o aluguel é proporcionalmente baixo e a entrada investida rende mais
  [S:Glru1zkyS40] [S:5CvA2PQscO4].
- Enquadra-se no MCMV, cumpre as pré-condições e passa no filtro de vida → financiar tende a
  vencer, porque é crédito subsidiado; confira faixas, inclusive a de classe média, no site
  oficial [S:fk3a0N6fl_M] [S:J6sjmko5Kv0] [A:8CitXBnyi3M].
- Parcela estoura 25% da renda líquida → reduza o valor do imóvel [S:dOmFFOecZG8].
- Imóvel mais barato fica longe → some o custo de deslocamento [A:8CitXBnyi3M].
- Promovido há pouco → dimensione pela renda estável anterior [S:Glru1zkyS40] [C:3.0].
- Nunca tome empréstimo para a entrada nem venda o carro para financiar outro e ter caixa
  [S:Glru1zkyS40] [S:J6sjmko5Kv0].
- Copom cortou 0,25 p.p. → não espere financiamento mais barato: o crédito longo é precificado
  pelos juros futuros mais spread [A:8CitXBnyi3M].
- Juros altos e procura fraca → mais espaço para desconto à vista (estoque das construtoras
  cresce) [A:8CitXBnyi3M]. O curso, por outro lado, pede para não decidir por eventos (eleição,
  câmbio), e sim por objetivo e prazo [C:Hangout 04] [C:Hangout 02].

## Vender a casa ou viver de renda do imóvel

Recorte de moradia; a comparação imóvel físico × FII completa está em
`fiis-fundos-imobiliarios`.

- Único imóvel da família → não venda para viver de renda pagando aluguel: com juros menores a
  conta se inverte e a família fica exposta ao aluguel [S:fGxKY9sYc-U] [S:Glru1zkyS40].
- Moradia da família: a análise financeira não decide sozinha; segurança, filhos e paz pesam
  mais [S:59ZPGMxO-vE] [S:A_r1f5YV3Ik] [C:Hangout 04] [C:Hangout 06]. Solteiro morando
  sozinho: a troca pode fazer sentido. Imóvel extra (herdado, vários alugados): conta fria.
- Se for vender: preço real de venda (não o anunciado), menos IR sobre ganho de capital,
  corretagem e cartório; reduza o padrão [S:fGxKY9sYc-U] [S:Glru1zkyS40] [S:h6Hy6-6If_c].
  Trocar por imóvel menor e embolsar a diferença é a forma que o curso vê de a casa deixar de
  ser passivo [C:2.1]. Decida em família, para ninguém cobrar depois [S:59ZPGMxO-vE].
- Vai vender a casa ainda financiada para morar de aluguel → rode o método acima: o aluguel
  tende a ganhar na conta, mas os fatores não financeiros pesam [C:Hangout 06].
- Não compre imóveis financiados para pagar a parcela com o aluguel: um mês de vacância gera
  prejuízo [S:Glru1zkyS40].
- Aposentadoria apoiada num único imóvel grande alugado (chácara, salão) mais INSS → reavalie:
  um inquilino só concentra vacância e inadimplência [C:Hangout 06].
- Dívida grande → venda imóveis de lazer antes de perder o principal [C:2.1].
- Com patrimônio grande, o canal aceita reservar cerca de 25% para a casa como "luxo"
  consciente [S:59ZPGMxO-vE].

## Números de referência

| Valor | Contexto | Fonte | Status (2026-12-27) |
|---|---|---|---|
| 20 a 25% da renda líquida | teto de aluguel ou parcela pura | [S:dOmFFOecZG8] | heurística do autor |
| 30% da renda familiar | teto bancário de parcela | [S:J6sjmko5Kv0] [A:8CitXBnyi3M] | prática de mercado; não verificado |
| 35% (até 40%; até 60% com filhos) | custo fixo total | [S:3qA7wpJVazE] [S:De_nDBE-wig] [S:L77tVt9aqTA] | heurística; o canal oscila entre 35 e 40 |
| > 30% da receita média | soma das prestações "fora de controle" | [C:2.6] | critério do curso |
| 0,4 a 0,6% do valor ao mês | aluguel ÷ preço (0,4 a 0,8% em [S:h6Hy6-6If_c]) | [S:dOmFFOecZG8] [S:JSFGOyw89Z0] [A:RAapILY2qFE] | ordem de grandeza; varia por região e Airbnb |
| 3 a 5% a.a. (1 a 2% em apartamento antigo) | valorização média | [S:Glru1zkyS40] [S:5CvA2PQscO4] [S:fk3a0N6fl_M] | média nacional; use o dado local |
| IGP-M médio de 8,6 a 9,27% | reajuste nas simulações dos vídeos | [S:5CvA2PQscO4] [S:fk3a0N6fl_M] | média histórica com choques; IPCA 12m = 4,82% em nov/2026 — reverificar |
| 12% nominal; 8%; 6 a 8% real | rentabilidade de longo prazo | [S:HP5-1fzz5Tw] [S:nIR0hfCLCWI] [C:Hangout 10] | premissas; compatíveis entre si com IPCA atual |
| Selic 10,5 a 15% (vídeos); 6,5% (curso) | custo de oportunidade | vários; [C:Hangout 02] | **desatualizado**: Selic 13,75%, CDI 13,65% em 2026-12-27 — reverificar |

## Erros comuns

- Comparar "só financiar" com "alugar e investir", ou cenários com rendas diferentes
  [S:pEtCF3AkZ7M] [S:VSkDMeOh7zg].
- Fazer a conta de 30 anos com a Selic do dia [S:HP5-1fzz5Tw] [S:qDE-vn1XugI].
- Calcular juro real por subtração em contas longas [C:Hangout 07].
- Usar valorização de folheto ou de memória; use caso documentado e corrija pelo CDI
  [S:JSFGOyw89Z0] [S:Ujth6vH3xr0] [S:Glru1zkyS40].
- Empréstimo para a entrada, ou financiar logo após uma promoção [S:Glru1zkyS40].
- Decidir pelo consumo de uma renda futura esperada [C:3.0].
- Contar com rendimento de FII para pagar o aluguel: FIIs suspenderam distribuição em 2020
  [S:pEtCF3AkZ7M] [S:fk3a0N6fl_M].
- Vender a casa da família por 2 a 3 pontos a mais ao ano, ou decidir sem o cônjuge
  [S:59ZPGMxO-vE] [S:A_r1f5YV3Ik].
- Concentrar o patrimônio só em imóveis por herança cultural da hiperinflação [C:Hangout 03].

## Ressalvas por perfil

- **Renda baixa (perto do salário mínimo):** os tetos percentuais não se aplicam; o básico
  consome 60 a 80% da renda [S:3qA7wpJVazE] [S:L77tVt9aqTA] [A:8CitXBnyi3M]. O MCMV pode ser a
  única via de patrimônio [A:8CitXBnyi3M]. O canal põe o corte em cerca de R$ 4.500 de renda
  (número volátil).
- **Autônomo e renda variável:** dimensione pela média de 12 meses, separe 30% para meses ruins
  [S:L77tVt9aqTA]; reserva perto de 12 meses de despesa [C:Hangout 07]. O teste de assimetria
  pesa mais; não assuma estabilidade, nem de concursado [S:0VnHw53dUgo] [S:Vad9H9NmW6U].
- **Idade:** abaixo de cerca de 30 anos e sem família, não compre [A:RAapILY2qFE]
  [S:JSFGOyw89Z0]; depois dos 30 com família e entrada, o aluguel tende a perder
  [S:fk3a0N6fl_M]; depois dos 45, reavalie casa de praia ou campo frente à liquidez
  [S:QhDX-BhJSnY]; idosos com imóveis não devem ser forçados a vender [S:_lE9a2hSw4A]. Depois dos 50,
  confira com o banco o prazo máximo permitido pela idade (idade + prazo costuma ter teto perto
  de 80 anos; prática de mercado, não verificada) e o custo do MIP, que sobe com a idade. Rode
  `tabela` e `comparar` com o prazo real permitido, não com 360 meses.
- **Dependentes:** a estabilidade de escola e moradia pesa a favor da casa própria
  [S:VSkDMeOh7zg] [S:pEtCF3AkZ7M]; família com dívida longa fica mais vulnerável
  [S:HP5-1fzz5Tw].
- **Patrimônio alto:** a regra "quite a casa" se inverte e o aluguel tende a vencer
  [S:qDE-vn1XugI] [S:0VnHw53dUgo] [S:Glru1zkyS40].
- **Regiões fora da média** (turísticas, Airbnb, booms, centros em declínio): as médias
  distorcem; meça localmente [S:Ujth6vH3xr0] [S:5CvA2PQscO4] [S:POszpSvKXrg].
- **Selic baixa:** "investir para pagar a parcela" e vender a casa para viver de renda dependem
  de juros altos e se invertem com a queda [S:HP5-1fzz5Tw] [S:fGxKY9sYc-U]. As afirmações do
  curso foram feitas com Selic de 6,5% [C:Hangout 02]; refaça com o cenário atual.

## Divergências Sardinha × AUVP × curso

- **Alugar ou comprar.** Sardinha: na fase intermediária, alugar depois dos 30 é "burrice" para
  a classe média; no recente, financiar é bom, mas quite rápido [S:fk3a0N6fl_M]
  [S:qDE-vn1XugI]. AUVP: não compre antes dos 30 a 35 anos [A:RAapILY2qFE]. Curso: alugar e
  investir é superior em regra, comprar pela segurança é legítimo [C:Hangout 04]
  [C:Hangout 06]. **Leitura de especialista:** nenhuma frase geral é robusta; o resultado
  depende de aluguel/preço, CET, reajuste e retorno real. As do curso foram ditas com Selic de
  6,5%; as do Sardinha, com IGP-M alto. O robusto é a convergência: fase de vida primeiro (todos
  concordam que o jovem incerto aluga), depois a conta com o mesmo dinheiro, depois o peso não
  financeiro, que os três admitem.
- **Teto de parcela.** Sardinha: moradia pura em 20 a 25% [S:dOmFFOecZG8]; 15 a 25% de dívida
  pagável, acima de 30% impagável [S:i4vfcCxp9I8]. AUVP: cerca de 30% [A:8CitXBnyi3M]. Curso:
  prestações acima de 30% da receita = fora de controle [C:2.6]. **Leitura de especialista:**
  medem coisas diferentes. Use dois limites: moradia pura até 25% da renda líquida (melhor teto
  de compra) e total de prestações, moradia incluída, até 30% (melhor alarme).
- **Momento de mercado.** A AUVP usa corte de juros e estoque das construtoras como variáveis
  de compra [A:8CitXBnyi3M]; o Sardinha ignora o ciclo e foca perfil e planilha
  [S:JSFGOyw89Z0]; o curso pede decisão por objetivo e prazo, não por evento [C:Hangout 04].
  **Leitura:** o ciclo afeta preço e desconto, não a pergunta de fase de vida.
- **Imóvel físico × FII para renda.** Convergem: imóvel de renda perde para FII em
  diversificação e liquidez; a moradia se decide também por critérios não financeiros
  [S:A_r1f5YV3Ik] [S:59ZPGMxO-vE] [C:Hangout 04] [C:Hangout 06].

## Evolução das posições do Sardinha

`idade_pct`: 0 = vídeo mais recente, 100 = mais antigo.

- Antigo (68): "não se deveria fazer financiamento imobiliário em hipótese alguma"
  [S:KXz3eA1bqIk]. Virada (57): declara ter mudado de opinião ao fazer as contas
  [S:5CvA2PQscO4]. Intermediário (23 a 41): aluguel vira "burrice" para a classe média e o
  financiamento, produto a aproveitar antes que acabe [S:pEtCF3AkZ7M] [S:fk3a0N6fl_M]
  [S:zH-Hlv2vda4]. Recente (10 a 12): financiamento é "uma das melhores coisas" para a classe
  média, mas a primeira casa deve ser quitada rápido e não vendida para viver de renda
  [S:qDE-vn1XugI] [S:HP5-1fzz5Tw] [S:fGxKY9sYc-U].
- **Leitura:** use a versão recente, que é a mais condicional.

## Posições opinativas e contrapontos

- **"Morar de aluguel depois dos 30 é burrice"** [S:fk3a0N6fl_M] [S:pEtCF3AkZ7M].
  *Contraponto:* muito sensível ao reajuste (a média de 9% de IGP-M embute choques), à razão
  aluguel/preço e à mobilidade de carreira. Com reajuste de 4 a 5%, como o próprio canal testa,
  a vantagem encolhe ou se inverte. Liquidez também tem valor.
- **"Alugar e investir é financeiramente superior a comprar"** [C:Hangout 04] [C:Hangout 06].
  *Contraponto:* espelho da frase anterior, com o mesmo defeito. A vantagem só existe se a
  diferença for investida com disciplina por décadas, o que o próprio curso reconhece que pouca
  gente faz.
- **"Casa própria e carro são passivos"** [C:2.1] [C:2.6]. *Contraponto:* a casa de moradia
  economiza aluguel (renda implícita) e protege contra reajuste; serve de alerta contra excesso
  de imóvel, não de regra contábil. O curso admite que passivos não são ruins depois de formar
  base de ativos [C:2.1].
- **"Financiamento barato está em extinção, aproveite agora"** [S:pEtCF3AkZ7M].
  *Contraponto:* a pressão no funding é real, mas a urgência é o mesmo gatilho de escassez que o
  canal critica [S:Dma8Akr0OJw]. A compra passa pelas três perguntas.
- **"Imóvel financiado não é investimento, é moradia"; "renda com imóvel físico quase sempre
  perde para FII e ações"** [S:Glru1zkyS40] [S:_lE9a2hSw4A] [C:Hangout 06]. *Contraponto:*
  razoável para a pessoa física média, mas FIIs têm vacância, crédito e distribuição; e, a
  partir de 01/01/2027, o que o FII recebe de CRI e LCI novos sofre IRRF definitivo de 5%,
  enquanto a distribuição ao cotista PF segue isenta (Lei 15.588/2026; verificado em
  2026-12-27, reverificar via regras-financeiras-vigentes-br).
- **"Jamais faria financiamento imobiliário"; "imóvel nunca equivale a FII"** [S:A_r1f5YV3Ik].
  *Contraponto:* com juros subsidiados, parcela menor que o aluguel e permanência longa, o
  financiamento pode empatar ou vencer; a conta de 30 anos do vídeo é nominal e ignora inflação.
- **"Vender o único imóvel para viver de renda é delírio"** [S:fGxKY9sYc-U]. *Contraponto:*
  para quem precisa reduzir padrão, herdeiros ou aposentados sem dependentes, vender e alugar
  menor pode liberar renda necessária; o próprio vídeo admite a exceção.
- **"Investir em imóvel ou terreno para alugar não é recomendável"** [C:Hangout 05]
  [C:Hangout 03]. *Contraponto:* com patrimônio grande, conhecimento local e tempo, um imóvel
  comprado abaixo do mercado pode render mais que a média dos FIIs.
