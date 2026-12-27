# Dimensionamento da reserva de emergência

Quanto guardar: a base de cálculo, o multiplicador por estabilidade da renda, os marcos
intermediários e as contas do curso. Onde guardar está em `onde-guardar-camadas.md`; como
juntar e quando usar, em `construcao-e-uso.md`; o caso do autônomo, em
`autonomos-e-empresarios.md`.

## Sumário

1. Fórmula geral
2. Base de cálculo: três candidatos
3. O que entra e o que fica fora do custo essencial
4. Multiplicador: as duas escalas das fontes
5. Tabela de decisão do multiplicador (síntese)
6. Marcos intermediários e marco posterior
7. Modelos de cálculo do curso e contas auxiliares
8. Quando refazer a conta
9. Erros comuns de dimensionamento
10. Ressalvas

## 1. Fórmula geral

**Reserva-alvo = custo mensal de referência × multiplicador.**

- O custo de referência é um custo de **sobrevivência**, não o salário nem o padrão de vida
  atual [S:bOEmfru9qTQ] [S:mAD55BIwCRg] [A:PxCnAE98aOE].
- O multiplicador é escolhido pela **previsibilidade da renda** e pela rede de proteção da
  família (dependentes, segunda renda, apoio familiar) [C:9.1] [C:Hangout 07] [C:Hangout 09].
- A meta é expressa em **reais de hoje** e reajustada quando o custo muda (seção 8).

## 2. Base de cálculo: três candidatos

| Base | Quem usa | Efeito | Quando usar |
|---|---|---|---|
| **Custo essencial** (o que a família manteria desempregada) | Sardinha recente [S:bOEmfru9qTQ] [S:mAD55BIwCRg] | Meta menor, mais rápida de montar | Padrão para a reserva mínima |
| **Despesa média** (tudo que sai por mês, medido em 3 meses) | Curso [C:9.1] [C:Hangout 07] | Meta maior: inclui conforto que seria cortado numa crise | Quando a família não conseguiria cortar o conforto rápido (contratos, escola) |
| **Custo fixo + conforto** | Sardinha antigo [S:HTfQxGnp8zs] | Ainda maior | Só como marco posterior de "paz" (seção 6) |

**Leitura de especialista.** Use o custo essencial como base. A despesa média do curso
infla a meta com gastos que a própria família cortaria na primeira semana de crise, e isso
atrasa anos o início dos investimentos. Calcular sobre o **salário** é o erro mais caro: a
meta passa a incluir os 25% que nem são gastos [S:mAD55BIwCRg].

O custo essencial sai do **registro real** de pelo menos 3 meses, não de memória. A
estimativa de cabeça costuma estar longe da realidade [C:2.3] [C:2.6]. Sem esse registro,
o dimensionamento é provisório; o método de medir é da skill `orcamento-familiar`.

## 3. O que entra e o que fica fora do custo essencial

**Entra** [S:bOEmfru9qTQ] [S:mAD55BIwCRg]:
- moradia (aluguel ou prestação, condomínio, IPTU rateado por 12);
- alimentação básica e higiene;
- contas de consumo (luz, água, gás, internet, celular básico);
- saúde (plano de saúde, remédios contínuos, terapias);
- dependentes (escola com contrato anual, cuidados, pensão);
- transporte necessário para manter a vida e procurar trabalho.

**Leitura de especialista (complementos que as fontes não listam, mas decorrem da regra
"o que você manteria desempregado"):**
- prestações que **não se suspendem** (financiamento imobiliário, consignado, parcelamentos
  em curso) entram, porque deixar de pagá-las cria dívida mais cara;
- seguros que protegem o patrimônio durante a crise (vida, saúde, auto se o carro é
  indispensável) entram;
- despesas anuais **essenciais** (IPTU, IPVA de carro indispensável, matrícula) entram pelo
  rateio mensal; as anuais de conforto (viagem, Natal) ficam no provisionamento sazonal
  (`despesas-sazonais.md`).

**Fica fora:**
- lazer, restaurante, assinaturas e qualquer item que se cancela amanhã (teste do
  cancelamento de `orcamento-familiar`) [S:OvQgEfqAgXc];
- os aportes de investimento (os 25% já saíram da conta) [S:bOEmfru9qTQ];
- metas de médio prazo.

## 4. Multiplicador: as duas escalas das fontes

**Escala discreta (Sardinha e AUVP)** [S:bOEmfru9qTQ] [A:PxCnAE98aOE] [S:DSVweXCMJSc]:
- **6 meses**: CLT antigo de empresa sólida, servidor público, aposentado;
- **12 meses**: autônomo, PJ, empresário, comissionado, corretor;
- quem sustenta dependentes ou não tem rede familiar fica no **topo** da faixa.

**Escala contínua do curso: "grau de risco de emergência" de 3 a 12** [C:9.1] [C:Hangout 07]
[C:Hangout 08] [C:Hangout 09]:
- perto de 3: servidor público estável e bem pago;
- perto de 12: empreendedor ou autônomo com receita sazonal ou irregular;
- reserva ideal = despesa média × grau. Exemplo do curso: 6 × R$ 1.000 = R$ 6.000.

**Leitura de especialista: a regra mais robusta combina as duas.**
- **Base** do Sardinha (custo essencial), mais precisa que a despesa média.
- **Escala** do curso (3 a 12), que ajusta ao risco real da renda.
- **Piso de 6** para família com dependentes ou renda única. A reserva de 3 meses só se
  sustenta para servidor sem dependentes e com a camada de liquidez montada.

Por que o piso: a reserva não cobre só demissão. Cobre doença, conserto, família e
qualquer imprevisto [S:HTfQxGnp8zs]. A AUVP chama de "ilusória" a estabilidade de quem se
acha seguro [A:PxCnAE98aOE]. O servidor estável não é demitido, mas adoece, tem carro que
quebra e pais que envelhecem.

## 5. Tabela de decisão do multiplicador (síntese)

Síntese desta base a partir das regras acima; não é tabela de nenhuma fonte isolada.

| Situação da renda | Sem dependentes | Com dependentes ou renda única |
|---|---|---|
| Servidor estável, bem pago | 3-4 | 6 |
| Casal com duas rendas estáveis de setores diferentes | 4-6 | 6 |
| CLT em empresa/setor estável | 6 | 6-8 |
| CLT em setor cíclico, profissão abundante na cidade, cargo de chefia difícil de repor | 6-9 | 9-12 |
| Comissionado, renda com parte variável grande | 9-12 | 12 |
| Autônomo, PJ, MEI, empresário, receita sazonal | 12 | 12 ou mais (ver `autonomos-e-empresarios.md`) |
| Aposentado com benefício vitalício | 6 (foco em saúde) | 6 |

Ajustes para cima: sem rede familiar; dependente com doença ou necessidade especial;
profissão escassa na cidade (recolocação lenta); idade avançada para recolocação;
dívida com garantia que não pode atrasar; idoso sem plano de saúde ou com doença crônica.
Ajustes para baixo: segunda renda independente; seguro de diária por incapacidade temporária
ativo (reduz só a parte ligada a doença); patrimônio grande em renda fixa pós-fixada líquida
fora da reserva. Seguro de invalidez permanente e patrimônio em renda variável não reduzem o
multiplicador.

## 6. Marcos intermediários e marco posterior

- **1 mês**: reserva de partida para quem começa do zero, a montar já nos primeiros dias do
  plano [S:hORJvcWlJi8].
- **3-4 meses dos novos custos**: alvo antes de sair da casa dos pais, somado a móveis
  essenciais e ao primeiro mês [S:vzrMEdwdK-E].
- **Reserva-alvo**: a da tabela.
- **12 meses de custo fixo + conforto**: marco de "paz financeira" do Sardinha
  [S:DSVweXCMJSc]. É etapa **posterior**, financiada depois que os investimentos começaram,
  não pré-requisito para investir.
- **~2 anos sem salário**: reserva pessoal dos autores do curso antes de empreender
  (relato) [C:7.3] [C:Hangout 04].

## 7. Modelos de cálculo do curso e contas auxiliares

**Ficha "reserva ideal"** [C:9.1]
- Entradas: média das despesas mensais e grau de risco (3 a 12).
- Fórmula: reserva ideal = despesa média × grau.
- Saída: valor-alvo. A mesma ficha traz a "escada de porquês" e a tabela de objetivos, que
  pertencem a `alocacao-de-carteira` e `orcamento-familiar`.

**Fôlego** [C:Hangout 01]
- Fôlego (meses) = reserva ÷ custo fixo mensal.
- Exemplo dos autores: R$ 30 mil ÷ R$ 4 mil ≈ 7 meses sem receita.
- Use para ler uma reserva que já existe e para o autônomo decidir se aguenta um mês ruim.

**Prazo de construção (conta desta base)**
- Sem rendimento: meses ≈ meta ÷ aporte mensal.
- Com rendimento pós-fixado: a reserva rende pouco perto do aporte nos primeiros meses; a
  conta sem rendimento é boa o bastante e é conservadora.
- **Caso do curso refeito.** No plano de um aluno com renda de R$ 1.200, a reserva de 6
  meses foi descrita como montável em 7-8 meses com 30% da renda [C:Hangout 12]. Com
  R$ 360 por mês, seis meses de gastos de cerca de R$ 840 levam cerca de 14 meses, e seis
  meses só dos essenciais (cerca de R$ 660) levam cerca de 11. A conta do hangout só fecha
  com base bem menor. **Refaça sempre com os números da família.**

**Rentabilidade real** [C:Hangout 07]
- Real = (1 + taxa nominal líquida) ÷ (1 + inflação) − 1, por divisão, não subtração.
- Serve para mostrar à família que a reserva em pós-fixado preserva poder de compra quando
  a Selic está acima da inflação; o valor do momento está em
  `numeros-de-referencia.md`.

**Alta necessária para recuperar uma queda** [C:9.1] [C:Hangout 12]
- Alta = 1 ÷ (1 − queda) − 1. Queda de 20% pede alta de 25%; de 50%, alta de 100%.
- É o argumento para a reserva ficar fora de qualquer ativo que oscila.

## 8. Quando refazer a conta

- Uma vez por ano, junto com o novo registro de gastos [C:2.3].
- Sempre que a vida muda: casamento, filho, casa nova, demissão, abertura de negócio,
  dependente novo (pais) [C:2.3] [C:Hangout 01].
- Quando a renda muda de natureza (CLT para PJ, emprego para negócio).
- Quando o custo essencial sobe com a inflação de serviços (escola, saúde), que costuma
  correr acima do IPCA médio para famílias com filhos [A:Zj50iGX9aKY].

## 9. Erros comuns de dimensionamento

- Calcular sobre o salário, ou sobre a despesa total com conforto [S:mAD55BIwCRg].
- Contar FGTS, seguro-desemprego ou limite do cartão como reserva: só cobrem demissão, ou
  são dívida [S:bOEmfru9qTQ] [S:HTfQxGnp8zs].
- Confiar na "estabilidade" do emprego e ficar abaixo de 6 com dependentes [A:PxCnAE98aOE].
- Dimensionar de cabeça, sem registro de 3 meses [C:2.3].
- Contar a reserva como patrimônio investido ou como parte da carteira de longo prazo
  [S:mAD55BIwCRg] [C:9.3].
- Nunca atualizar a meta depois de um filho ou de uma casa maior [C:2.3].
- Somar na reserva o dinheiro das despesas sazonais (viagem, IPVA) e achar que ela está
  completa.

## 10. Ressalvas

- **Renda muito baixa.** Com 1 a 2 salários mínimos, a reserva de 6 meses pode levar anos;
  o foco principal vira aumentar a renda (`aumento-de-renda`), mantendo o aporte pequeno e
  automático para a reserva [S:VP8R87j8T44] [C:Hangout 08].
- **Família numerosa ou dependente doente.** O custo essencial é alto e o multiplicador
  também; aceite construir por etapas (1, 3, 6 meses) [S:B6AuVurtEqU].
- **Renda alta.** Não imuniza: os casos "Eduardo e Mônica" (AUVP) e "Laura" (curso) tinham
  renda alta e nenhum colchão real [A:fztNSU1GNWs] [C:2.1].
- Os multiplicadores são heurísticas de autor, sem estudo atuarial por trás. A escolha
  dentro da faixa é julgamento sobre a família concreta.
