# Onde guardar a reserva: camadas de liquidez

Critérios, desenho em camadas, avaliação produto a produto, tributação aplicada à reserva,
impenhorabilidade e risco operacional. A comparação líquida geral entre produtos de renda
fixa é de `renda-fixa-brasil`; a exposição ao FGC por conglomerado está em
`fgc-exposicao.md`.

Todo número marcado com data é volátil: **verificado em 2026-12-27 — reverificar via
`regras-financeiras-vigentes-br`** antes de usar.

## Sumário

1. Critérios, em ordem de importância
2. Desenho em camadas
3. Produto a produto
4. Tesouro Selic e Tesouro Reserva: mecânica que importa para a reserva
5. Tributação e custos aplicados à reserva
6. Impenhorabilidade
7. Risco operacional
8. Conflito de interesse nas recomendações de produto
9. Erros comuns

## 1. Critérios, em ordem de importância

1. **Liquidez real**: dinheiro disponível no dia, inclusive fora do horário bancário e com
   o celular perdido ou o CPF bloqueado [S:bOEmfru9qTQ] [S:HTfQxGnp8zs] [A:x34UK8AcKD0].
2. **Sem oscilação**: só pós-fixado. Prefixado e IPCA+ podem estar abaixo da curva no dia
   da necessidade [S:FFKGBZc6G_A] [S:iZQcONAnOts] [C:9.1]. Na matriz de riscos do curso, o
   pós-fixado é a única família sem risco de mercado [C:9.4].
3. **Risco de crédito mínimo**: título público ou banco sólido dentro do FGC. O FGC protege
   valor, não prazo: numa liquidação, o dinheiro fica parado semanas ou meses
   (`fgc-exposicao.md`), e isso é incompatível com reserva.
4. **Diversificação operacional**: mais de uma instituição e mais de um meio de acesso
   [A:x34UK8AcKD0] [S:hemwQ8pH9ME] [S:AT1CSLrcL_I].
5. **Rentabilidade, por último.** Não exija rentabilidade da reserva: o rendimento perdido
   é o prêmio do seguro [C:9.1] [C:9.3].

## 2. Desenho em camadas

Síntese das fontes; o curso não trata de camadas, as fontes do canal sim.

| Camada | Para quê | Onde | Tamanho de referência |
|---|---|---|---|
| 0. Espécie | Noite, feriado, sistema fora do ar | Em casa, valor pequeno | Mínimo operacional |
| 1. Banco com agência | Saque presencial com documento, caução, Pix noturno limitado, bloqueio do banco principal | Conta ou poupança em banco grande, **diferente** do banco do dia a dia | ~1 mês, ou ~1/3 de uma reserva de 12 meses |
| 2. Liquidez diária | Grosso da reserva | Tesouro Selic, Tesouro Reserva, CDB de liquidez diária de banco grande | O restante |

Fontes das camadas:
- Sardinha recente: cerca de um terço em conta ou poupança de banco com agência, em
  instituição diferente da conta do dia a dia; o resto em Tesouro Selic, CDB de liquidez
  diária de banco grande ou ETF de Tesouro Selic (este nunca com a reserva inteira); uma
  pequena quantia em espécie [S:bOEmfru9qTQ] [S:IQfimmT51gM] [S:HTfQxGnp8zs].
- Sardinha em vídeo de poupança: ~1 mês em banco grande com agência e ~1 mês em espécie
  [S:tB5U_PCRCXk] [S:AT1CSLrcL_I].
- AUVP: diversificar instituições [A:x34UK8AcKD0].
- Curso: tudo em pós-fixado líquido, de preferência "no banco", separado da carteira, e
  contra guardar valores relevantes em casa [C:9.1] [C:9.3] [C:Hangout 10].

**Leitura de especialista.** O critério técnico do curso (pós-fixado, liquidez diária, sem
oscilação) é o núcleo correto; as camadas do Sardinha resolvem o risco operacional que o
curso ignora. Espécie, só o mínimo operacional — 1 mês inteiro em casa expõe a roubo e
perde para a inflação. Os valores entre camadas são julgamento, não regra.

**Separação da carteira.** A reserva fica fora da carteira de investimentos e, de
preferência, fora da corretora onde a família opera renda variável, para não ser
"emprestada" a uma oportunidade [C:9.3]. Conta conjunta ou individual: reserva individual é
legítima desde que o cônjuge saiba [S:ESr-BXtmj4A]; para o efeito no FGC, ver
`fgc-exposicao.md`.

**Acesso do cônjuge.** Saldo em conta individual de quem morre ou fica incapaz entra no
inventário e pode ficar indisponível por meses. Mantenha ao menos a camada 1 acessível ao
outro cônjuge (conta em nome de cada um ou conta conjunta) e um registro de onde está cada
parte. O efeito do regime de bens, da conta conjunta e da procuração no caso concreto é
tema de advogado.

## 3. Produto a produto

| Produto | Serve para a reserva? | Por quê |
|---|---|---|
| **Tesouro Selic** | Sim, camada 2 | Soberano, recompra diária pelo Tesouro, oscilação pequena. Resgate só em dia útil e com corte de horário (seção 4) [S:NInSiDEi_Y4] [S:tB5U_PCRCXk] |
| **Tesouro Reserva** | Sim, camada 2; candidato forte, sem concentrar nele enquanto houver um só distribuidor e as regras fiscais não estiverem confirmadas | 100% da Selic, 24x7, sem marcação a mercado (seção 4). Leitura de especialista: confirmar a regra fiscal antes de concentrar |
| **CDB de liquidez diária** de banco grande | Sim, camada 2 | FGC dentro do limite, resgate imediato; compare a taxa com o Tesouro Selic, porque banco grande pode pagar menos que a própria poupança [C:Hangout 02] |
| **Caixinha / conta remunerada** de banco digital | Parcial | Em geral é CDB ou RDB do próprio banco (confira o emissor); só com banco sólido e sem ser a única camada, porque banco digital é pior para recuperar acesso [S:AT1CSLrcL_I] [C:Hangout 09] |
| **Poupança** em banco com agência | Sim, camada 1 | Isenta, impenhorável até 40 SM, rende menos; o curso aceita como melhor que dinheiro parado [C:Hangout 08] [C:Hangout 04] |
| **Fundo DI** | Aceitável se barato | O curso aceita fundo DI de taxa baixa; com taxa acima de ~1% a.a., compare com o Tesouro Selic direto [C:9.1] [C:Hangout 13]. Tem come-cotas |
| **ETF de Tesouro Selic** | Só como parte da camada 2 | Liquidação de bolsa (D+2 no ciclo à vista da B3, não verificado nesta base), só em dia útil; tem taxa de administração; a vantagem fiscal alegada depende do prazo médio da carteira (seção 5); produto ligado ao autor do canal [S:bOEmfru9qTQ] |
| **Espécie** | Camada 0, mínima | Ver seção 2 |
| **LCI / LCA** | Não | Prazo mínimo de vencimento (seção 5); as emitidas ou integralizadas a partir de 01/01/2027 pagam IRRF de 5%; mesmo "de CDI", só depois do prazo mínimo |
| **Prefixado, IPCA+, Renda+, Educa+** | Não | Marcação a mercado [S:AT1CSLrcL_I] [S:_PnvwMvYnNU] |
| **CDB sem liquidez, CDB de banco pequeno/médio de taxa alta** | Não | Falta liquidez ou o banco pode ser liquidado com o dinheiro preso [S:HTfQxGnp8zs] [S:mAD55BIwCRg] |
| **CRI, CRA, debênture, CCB, crédito privado, P2P** | Não | Sem FGC e sem liquidez [S:mAD55BIwCRg] |
| **FII, ações, multimercado, cripto** | Não | Oscilam; multimercado e renda variável ficam fora de qualquer objetivo de 1 a 3 anos [C:Hangout 04] |
| **FGTS, seguro-desemprego, limite do cartão ou cheque especial** | Não contam | Só cobrem demissão ou são dívida [S:bOEmfru9qTQ] [S:HTfQxGnp8zs] |
| **Cooperativa de crédito** | Com cautela | Garantida pelo FGCoop, não pelo FGC; o cooperado é sócio [S:1i92Sn4fCg0] |

## 4. Tesouro Selic e Tesouro Reserva: mecânica que importa para a reserva

Verificado em 2026-12-27 — reverificar via `regras-financeiras-vigentes-br`.

**Tesouro Direto em geral**
- O Tesouro garante a recompra diária dos títulos.
- Pedido de resgate **antes das 13h** em dia útil e condições normais cai em **D+0**;
  depois disso, em D+1.
- Janela de operação: das 9h30 de um dia às 5h do seguinte; pedidos entre 18h e 5h, ou em
  fim de semana e feriado, usam os preços de abertura do dia útil seguinte.
- Não há mais investimento mínimo fixo (o antigo piso de R$ 30 caiu em 18/11/2024); a compra
  respeita o fator de divisibilidade do título; limite de R$ 2 milhões por mês.
- Custódia B3 de **0,20% a.a.**; no Tesouro Selic, isenta até **R$ 10 mil por CPF**,
  cobrando-se só o excedente. O 0,3% citado no curso é de época [C:Hangout 07].
- Compra via banco pode ter taxa da instituição além da custódia: o regulamento permite taxa
  do agente pactuada e informada antes; não há valor oficial. O curso cita ~0,5% a.a., número
  não verificado [C:Hangout 04]. Corretora sem taxa costuma sair mais barata.
- Greves já tiraram o sistema do ar por dias [S:AT1CSLrcL_I]: razão das camadas 0 e 1.

**Tesouro Reserva** (lançado em 11/05/2026)
- Confirmado: rende pela Selic, colocado e resgatado ao par (sem marcação a mercado), opera
  24x7, aplicação mínima de R$ 1, limite de R$ 500 mil por mês, no início só pelo app do BB,
  via Pix.
- **Não confirmado** em fonte primária: isenção de custódia até R$ 10 mil, regras de IR e
  IOF e vencimento. Não afirme esses pontos à família sem reverificar.
- O 24x7 confirmado em fonte oficial é **só** do Tesouro Reserva; os demais títulos seguem a
  janela acima.
- Para o canal, o Reserva tira utilidade do Selic na reserva, mantida a regra de não deixar
  100% num lugar [S:FFKGBZc6G_A]. Leitura de especialista: ele resolve a liquidez de fim de
  semana, mas, por ser distribuído por um só banco no início, continua sujeito a falha do app
  e bloqueio de conta; a camada 1 em outra instituição segue necessária.

## 5. Tributação e custos aplicados à reserva

Verificado em 2026-12-27 — reverificar via `regras-financeiras-vigentes-br`.

- **IR regressivo** sobre o rendimento de CDB, Tesouro e fundos: 22,5% até 180 dias, 20% até
  360, 17,5% até 720, 15% acima. A reserva nova paga a alíquota mais alta; não há o que
  otimizar, porque liquidez vem antes. Incide só sobre o rendimento e é retido na fonte.
- **IOF regressivo** nos resgates antes de 30 dias, limitado ao rendimento (96% no 1º dia
  até zero no 30º). Reserva usada logo após o aporte rende quase nada; não é perda de
  principal.
- **Poupança**: rendimento isento para PF. Com Selic acima de 8,5% a.a., rende TR + 0,5% ao
  mês (cerca de 0,67% no período de 23/12/2026).
- **Ilustração (cálculo desta base, datado):** CDI de 13,65% a.a. dá cerca de 10,6% líquido
  com IR de 22,5% e 11,6% com 15%; a poupança anualizada dá cerca de 8,3% isenta. Com IPCA
  de 4,82% em 12 meses, o real (por divisão) fica perto de 5,5% / 6,5% / 3,3%. A poupança
  perde, mas menos do que a família imagina; por isso é aceitável como camada 1.
- **ETF de renda fixa**: IRRF de 25% (prazo médio da carteira até 180 dias), 20% (181 a 720)
  ou 15% (acima de 720). Não é "15% fixo" automaticamente, como afirma o vídeo do autor do
  produto [S:bOEmfru9qTQ]; depende da carteira do ETF.
- **LCI e LCA**: prazo mínimo de vencimento de 6 meses em regra (LCI atualizada por índice de
  preços: 36 meses; LCA por índice de preços: 12 meses). Os "30 a 90 dias de carência"
  citados no curso são de época [C:Bônus 9] [C:Hangout 10]. Emitidas ou integralizadas a
  partir de 01/01/2027 pagam IRRF de 5%. Nenhuma dessas regras as torna aptas para reserva.
- **Fundo DI**: come-cotas em maio e novembro; rentabilidade divulgada já é líquida da taxa
  de administração. Tetos de referência do curso: ~0,4% a.a. adequado, 1% caro, 2,5%
  abusivo [C:Hangout 13].

## 6. Impenhorabilidade

Verificado em 2026-12-27 — reverificar via `regras-financeiras-vigentes-br`; caso concreto,
advogado.

- A poupança é impenhorável até **40 salários mínimos** (CPC, art. 833, X): R$ 64.840 com o
  mínimo de 2026 e R$ 69.720 com o de 2027 (cálculo).
- Não vale contra dívida de pensão alimentícia, nem sobre o que exceder 50 salários mínimos
  mensais.
- O STJ (Tema repetitivo 1.285, nov/2026) estendeu a proteção de até 40 SM a dinheiro em
  espécie, em conta-corrente, em fundo ou em outro investimento com **características de
  reserva contínua e duradoura**; não a aplicações especulativas e de alto risco, nem a
  sobras de meses anteriores largadas na conta. Poupança usada como conta-corrente continua
  protegida.
- Leitura de especialista: uma reserva identificável como reserva (aplicação conservadora,
  separada, estável) se beneficia dessa leitura; misturada com carteira especulativa,
  perde o argumento. É motivo adicional para separar a reserva.

## 7. Risco operacional

O curso não trata dele; o canal e a AUVP sim [A:x34UK8AcKD0] [S:hemwQ8pH9ME]
[S:AT1CSLrcL_I] [S:HTfQxGnp8zs].

- Limite noturno de Pix e de transferência.
- Bloqueio de conta ou do CPF (fraude, ordem judicial, erro cadastral).
- Banco digital instável ou difícil de recuperar acesso sem agência.
- Celular roubado ou perdido no momento da emergência.
- Hospital que exige caução.
- Sistema do Tesouro fora do ar.

Resposta: camadas em instituições diferentes, ao menos um banco com agência, um meio de
acesso que não dependa do celular principal, e um familiar de confiança que saiba onde está
a reserva.

## 8. Conflito de interesse nas recomendações de produto

- Os vídeos do canal sobre onde deixar a reserva recomendam o ETF do grupo do próprio autor
  e trazem preferências de banco (Caixa acima do BB, desconfiança de alguns grandes)
  [S:bOEmfru9qTQ] [S:IQfimmT51gM]. O ganho técnico (camadas, risco operacional) chegou junto
  com o produto. Critério neutro: ter agência, instituição separada e FGC ou soberano.
- O curso também vende produtos (planilha, mentoria, gestão) e o autor declara o viés de
  gestor [C:9.1] [C:Bônus 9].
- A skill nunca indica banco, emissor ou produto específico como ordem; os nomes acima são
  categorias.

## 9. Erros comuns

- Reserva inteira num só lugar, ou em FII, ação ou CDB sem liquidez [A:x34UK8AcKD0]
  [S:HTfQxGnp8zs].
- Usar IPCA+ ou prefixado como reserva e vender no vermelho em pânico [S:AT1CSLrcL_I]
  [S:_PnvwMvYnNU] [C:9.2].
- Deixar a reserva parada em conta corrente ou no caixa da corretora [C:Hangout 10] [C:9.2].
- Comprar CDB de taxa "fora da curva" para a reserva porque "tem FGC" [S:dezLFSuiZaM]
  [A:gt76tbspLXo].
- Pagar taxa de banco para comprar Tesouro, ou fundo DI caro [C:Hangout 04] [C:Hangout 13].
- Achar que LCI/LCA "de CDI" é líquida antes do vencimento mínimo.
- Pôr a reserva na mesma corretora e na mesma tela da renda variável.
