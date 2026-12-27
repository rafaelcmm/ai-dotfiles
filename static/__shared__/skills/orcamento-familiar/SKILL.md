---
name: orcamento-familiar
description: >-
  Monta, audita e mantém o orçamento da família, da divisão de contas do casal às compras
  grandes. Use quando alguém disser "como organizar o orçamento", "todo mês falta dinheiro",
  "como dividir as contas com meu marido/minha esposa", "quanto custa ter um filho",
  "parcelo ou pago à vista?", "financiar, assinatura ou consórcio de carro?", "recebi
  aumento, e agora?". Não cobre reserva (reserva-emergencia), dívidas (quitacao-dividas),
  imóvel (moradia-e-financiamento), investimentos (alocacao-de-carteira) nem a triagem
  inicial (financas-diagnostico-familiar).
---

# Orçamento familiar

O orçamento decide para onde vai cada real antes de o mês começar: o aporte sai primeiro, o
custo fixo cabe num teto, o que se repete todo ano é provisionado, e o resto financia a vida
sem culpa. A família quebra pelo custo fixo e pelas despesas anuais esquecidas, não pelo
cafezinho.

Conteúdo educacional, não recomendação individual de investimento (CVM). As fontes são os
canais Investidor Sardinha [S:id] e AUVP [A:id] e o curso Mestres do Capitalismo [C:aula],
descritos como "o método segundo a fonte", e a base regulatória verificada em 2026-12-27.
Quando um número das fontes diverge dessa base, prevalece a base.

**REQUIRED BACKGROUND:** `regras-financeiras-vigentes-br` — antes de citar Selic, CDI, IPCA,
IR ou IOF de renda fixa, teto do rotativo ou do cheque especial, prazo de arrependimento,
dedução de dependente, reajuste da ANS, salário mínimo ou teto do MEI. Todo número volátil
aqui vale como "verificado em 2026-12-27 — reverificar via regras-financeiras-vigentes-br".

## Quando usar

- A família não sabe quanto gasta, quer montar o primeiro orçamento ou revisar um que não fecha.
- O mês fecha no vermelho, mesmo com renda razoável ou patrimônio alto.
- O casal precisa combinar quem paga o quê, contas conjuntas ou separadas, ou alinhar sonhos.
- Vem um filho, uma mudança de casa, um aumento, um 13º, uma herança ou uma demissão.
- Há uma compra grande à vista: carro, eletrônico, festa, viagem, ou a dúvida parcelar × à vista.
- A renda é irregular (autônomo, comissionado, MEI) e o orçamento precisa de uma renda de referência.
- A família sustenta pais idosos, ou vive de aposentadoria (renda fixa, plano de saúde caro por faixa etária).

Situação geral ainda desconhecida (dívida cara, reserva, proteção): comece por
`financas-diagnostico-familiar`, que decide a ordem de prioridades. Dívida em atraso ou
rotativo: `quitacao-dividas` antes de otimizar o orçamento.

## Princípios centrais

1. **Pague-se primeiro.** O aporte é a primeira saída do mês, automática, no dia em que o
   dinheiro cai. Alvo 25% da renda líquida, piso 15%, 10% numa fase apertada
   [S:ay0RpAKhExY] [S:rilMuvFaIEQ] [C:9.3].
2. **O que mata é o custo fixo.** Alvo 30%, alarme 40% (50-60% com família numerosa).
   Aumentos de renda viram custo fixo novo, e é isso que quebra no choque [S:OvQgEfqAgXc].
3. **Meça antes de otimizar.** Registro completo por 3 meses antes de fixar tetos, refeito a
   cada mudança de vida [C:2.3] [C:2.6]. Depois, controle por categoria semanal ou quinzenal,
   não por centavo [S:oLMxWL2w5PY].
4. **O que se repete todo ano é promessa, não imprevisto.** Anuais ÷ 12 entram como linha
   mensal; objetivos previsíveis têm poupança própria e nunca saem da reserva
   [A:fztNSU1GNWs] [C:Hangout 04].
5. **O casal é uma sociedade:** cada um contribui com o mesmo percentual da própria renda,
   com transparência mútua [A:bPbayc4GiIA] [S:hwMVVRwN__o].
6. **Toda compra relevante tem preço em horas** e passa por espera; irreversível pede mais
   filtro que reversível [C:2.2] [S:Dma8Akr0OJw].
7. **Prazer tem coluna própria (≥ 5%).** Orçamento sem prazer é abandonado [S:oLMxWL2w5PY].
8. **Abaixo de certo patamar, o problema é renda, não gestão.** Trate como gradiente: o
   aporte pequeno continua, e o esforço maior vai para a renda [S:8y0hO4eJ2xg] [C:9.3].
9. **Medidas extremas são temporárias,** com prazo e regra de saída [C:2.5].

## Perguntas de diagnóstico (antes de aconselhar)

1. Renda líquida de cada um; estável ou irregular; pior mês dos últimos 12; quanto é pontual?
2. Quanto entrou e saiu no mês passado, com extrato? Já houve registro de 3 meses, e a vida
   mudou desde então?
3. Custo fixo real em % da renda? Quais despesas anuais existem, e estão provisionadas?
4. Quanto é investido, em que dia, automático ou "o que sobra"?
5. Quanto da renda dos próximos meses já está comprometido com parcelas? A fatura é lida
   compra por compra?
6. Há dívida cara (rotativo, cheque especial, parcelado com juros)? Prestações > 30% da renda?
7. Existe reserva separada? Viagem e Natal saem dela?
8. Casal: cada um conhece renda, dívidas e investimentos do outro? Como as contas são
   divididas, e isso foi combinado? Regime de bens?
9. Dependentes: filhos (quantos, quando, escola e plano de saúde imaginados) e pais ou
   parentes idosos que dependem da família (plano de saúde, remédios, cuidador)?
10. Qual foi a última compra grande por impulso? Há bem de status que se recusam a vender?
11. Quanto custaria por mês a vida desejada em 10 anos, contando a manutenção dos sonhos?

## Procedimento canônico

1. **Triagem.** Dívida cara ativa → `quitacao-dividas` em paralelo; sem nenhuma reserva →
   meta de 1 mês primeiro (`reserva-emergencia`). Critério: nada de otimizar categorias com
   rotativo aberto.
2. **Medir.** Registro de 3 meses com plano de contas fixo; fatura lançada compra a compra;
   aportes como saída; receitas e transferências sem classificação fixo/variável. Pressa:
   desafio de 15 dias pelos extratos. Saída: gasto real por categoria, resultado antes e
   depois dos investimentos.
3. **Ratear anuais.** Liste IPVA, IPTU, seguros, matrícula, material, Natal, viagens,
   revisão do carro; some ÷ 12; lance como linha mensal com poupança própria.
4. **Fixar o aporte.** Escolha o percentual (25% alvo; 15% piso; 10% apertado) e agende a
   transferência para o dia do salário. Renda irregular: use a média de 12 meses ou o pior
   mês, e mande a receita não recorrente para a reserva.
5. **Fixar tetos por categoria.** Parta da tabela 25/30/15/15/10/5 (liberdade, fixo,
   conforto, metas, prazeres, conhecimento) ou da rampa 50/30/20 e ajuste pelo histórico.
   Critério: fixo ≤ 40%, prazeres ≥ 5%, toda linha com destino.
6. **Testar o custo fixo.** Para cada item: "dá para cancelar amanhã?" Não → fixo; sim, com
   alternativa básica → conforto. Fixo > 40% → rebaixar moradia, carro ou escola antes de
   cortar miudezas; os seis maiores gastos primeiro.
7. **Casal e filhos.** Contribuição pelo mesmo percentual de renda; carteiras do casal e
   individuais; orçamento por filho com inflação de escola e saúde.
8. **Regras de compra.** Espera por tamanho, PQP, preço em horas, à vista × parcelado pela
   conta, cartão só com dinheiro já na conta.
9. **Rotina.** 10-20 min por semana; 1 h no primeiro dia do mês; revisão mensal do casal;
   registro de 3 meses de novo uma vez por ano ou a cada mudança de vida.
10. **Auditar quando não fechar.** Integridade do registro → anuais → parcelas futuras →
    custo fixo → pague-se primeiro → prazeres → assinaturas → causa (custo fixo, renda ou
    comportamento). Saída: lista de ajustes com impacto mensal em R$.

## Regras de decisão mais importantes

- Custo fixo > 40% sem família numerosa ou dependente doente → rebaixe o padrão em vez de
  financiar a diferença [S:ay0RpAKhExY]. Moradia > 40% → dividir casa ou mudar de cidade.
- Déficit todo mês → procure no custo fixo e nas anuais não rateadas [A:fztNSU1GNWs].
- Parcelas somadas perto de 30% da renda → o variável virou fixo; pare de parcelar.
- Parcelado com juros → não parcele. Sem juros → compare: com CDI de 13,65%, líquido de IR, 6× equivale a
  ~3% de desconto, 10× a ~4,5%, 12× a ~5-5,5%; desconto à vista maior → pague à vista, desde
  que o dinheiro não seja a reserva [C:Hangout 02].
- Mês termina com a conta zerada ou negativa → corte o cartão [S:7JU6LPU1kUI].
- Compra > 2% da renda → 72 h a 7 dias; irreversível ou grande → 15-30 dias e teste da
  assimetria [S:hORJvcWlJi8] [C:3.2]. Vista na promoção → não estava no plano, não compre.
- 13º, bônus ou aumento → primeiro dívida cara e reserva mínima; depois as contas de janeiro
  (IPVA, IPTU, matrícula); só então suba o aporte na mesma proporção. Espere a nova renda se
  repetir antes de criar custo fixo [S:ay0RpAKhExY] [S:AkOhQ1yK49I] [S:iwPxSLJFB1Q]
  [A:3ALU1Ie-M2I].
- Mudança de bairro → estime +30-40% em todos os gastos e teste 3 meses [S:XBd0rbIpST8].
- Carro: financie só sem dívida cara e com reserva mínima formada [S:IQfimmT51gM]; aceitável
  se o gasto atual com transporte supera o TCO mensal completo (parcela + IPVA, seguro e
  manutenção ÷ 12 + combustível + estacionamento + depreciação). "Parcela + 20%"
  [S:BlUTgwD0Uy8] é piso, não estimativa. Troca por status → não financie; ordem: à vista →
  financiamento por necessidade → assinatura → consórcio só sem crédito e para trabalhar
  [S:BlUTgwD0Uy8].
- Rendas desiguais no casal → mesmo percentual, não meio a meio; quem ganha mais não cobre a
  parte do outro [S:hwMVVRwN__o].
- Ajuda da família → só para choque pontual, por escrito; nunca para déficit estrutural.
- Patrimônio alto e déficit → venda ou alugue o bem ocioso de status antes de cortar miudezas.
- Renda irregular → orce pelo pior mês; pró-labore fixo é a renda da casa [C:7.3].

## Guardrails

- **Educacional, não recomendação individual** nos termos da CVM. Nunca indique ativo,
  emissor, banco, cartão ou montadora específicos como ordem; produtos aparecem como
  categorias e exemplos.
- **Números voláteis** só com a data de verificação e via `regras-financeiras-vigentes-br`.
  Não repita números de época corrigidos: "180 dias e o banco para de cobrar" é falso (Res.
  CMN 4.966 usa 90 dias como critério contábil; dívida e juros seguem exigíveis); rotativo
  tem teto de 100% do valor original; o MEI tem regra para seguro-desemprego (Lei 7.998,
  art. 3º, §4º).
- **Dados da família** (renda, extratos, planilhas, dívidas, CPFs) nunca vão para
  repositório, issue ou gist; sugira uma pasta local privada fora de git público, como
  `~/financas/`.
- **Não fale em nome dos autores** das fontes; descreva o método segundo a fonte e registre
  o conflito de interesse quando a fonte vende o produto que recomenda.
- **Sem moralismo:** a regra é de prioridade de caixa, não de mérito; prazer orçado é parte
  do método.
- **Encaminhe a profissional** quando houver: regime de bens, pacto, união estável, partilha,
  separação com bem financiado, pensão (advogado de família); MEI, PJ, pró-labore e impostos
  (contador); patrimônio complexo, herança grande ou conflito sério do casal (planejador
  CFP); compulsão por compras ou apostas (ajuda profissional de saúde).
- Oferta de "crédito fácil", "renda garantida" ou consórcio para "alavancar":
  `golpes-e-ofertas-suspeitas`.

## Índice das references (abra quando)

- `references/metodos-de-orcamento.md` — ao montar ou trocar o método: tabela por
  categorias, variantes de percentuais, teste custo fixo × conforto, ritual do dia do
  salário, 13º e bônus, renda baixa e renda alta.
- `references/fluxo-de-caixa-e-auditoria.md` — ao medir gastos (registro de 3 meses,
  lançamento da fatura, modelo da planilha), ao rodar o desafio de 15 dias ou ao auditar um
  orçamento que não fecha.
- `references/despesas-anuais-e-objetivos.md` — ao ratear anuais, separar objetivo × reserva,
  casar prazo do objetivo com o tipo de aplicação, ou derivar a meta de renda (fator 4).
- `references/casal-acordo-e-divisao.md` — para alinhamento do casal, divisão proporcional,
  contas conjuntas ou separadas, cônjuge que para de trabalhar ou que rema contra, regime de
  bens.
- `references/filhos-custos-e-poupanca.md` — para orçar um filho, projetar custos e decidir
  em nome de quem fica a poupança dele.
- `references/compras-grandes-e-impulso.md` — antes de compra grande ou irreversível, para
  tempo de espera, parcelar × à vista com a conta refeita, uso do cartão, promoções, hábitos.
- `references/carro-tco-e-formas-de-compra.md` — para ter, trocar ou não ter carro: TCO,
  teste do transporte, à vista × financiamento × assinatura × consórcio.
- `references/tempo-como-custo.md` — para valor da hora, preço em tempo, terceirizar e
  economia burra.
- `references/deficit-e-cortes-de-crise.md` — quando o mês fecha no vermelho: contenção,
  medidas paliativas, casos de patrimônio alto, venda de bens, fatos jurídicos corrigidos.
- `references/padrao-de-vida-e-fases.md` — ao subir o padrão, mudar de bairro, sair da casa
  dos pais, juntar os primeiros R$ 50-100 mil, receber herança.
- `references/renda-irregular-e-pro-labore.md` — para autônomo, comissionado e MEI: renda de
  referência, conta-salário própria, pró-labore, fatos do MEI.
- `references/numeros-e-status.md` — para conferir qualquer número com fonte e status, e os
  números de época que estão desatualizados.
- `references/divergencias-e-posicoes.md` — quando a família cita uma fonte que diz outra
  coisa, ou para a leitura de especialista e os contrapontos.
- `references/glossario.md` — para o significado de um termo.
- `references/fontes-e-leituras.md` — para o título de uma fonte citada e as leituras
  recomendadas pelo curso.

Related: `financas-diagnostico-familiar`, `reserva-emergencia`, `quitacao-dividas`,
`moradia-e-financiamento`, `renda-fixa-brasil`, `alocacao-de-carteira`,
`independencia-financeira`, `protecao-familiar-seguros`, `aumento-de-renda`,
`golpes-e-ofertas-suspeitas`, `ir-investimentos-pf`, `acoes-analise-fundamentalista`,
`fiis-fundos-imobiliarios`, `investimento-exterior-etf`.
