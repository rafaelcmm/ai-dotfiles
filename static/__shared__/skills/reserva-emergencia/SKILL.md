---
name: reserva-emergencia
description: >-
  Dimensiona, monta e protege a reserva de emergência da família, inclusive de autônomo, PJ
  e MEI. Use quando alguém disser "quanto devo ter de reserva", "onde deixar minha reserva",
  "6 ou 12 meses?", "Tesouro Selic, CDB de liquidez diária ou poupança?", "caixinha serve de
  reserva?", "usei a reserva, e agora?", "sou autônomo, quanto guardar?", "FGC cobre
  quanto?", ou quando a família cai no cheque especial a cada imprevisto. Não cobre comparar
  renda fixa para investir (renda-fixa-brasil), orçamento (orcamento-familiar) nem dívidas
  (quitacao-dividas).
---

# Reserva de emergência

A reserva é o seguro da família contra o imprevisto: dinheiro líquido, sem oscilação, em
mais de um lugar, dimensionado sobre o custo de sobreviver, não sobre o salário. Sem ela,
todo imprevisto vira dívida cara e todo investimento é vendido na hora errada.

Conteúdo educacional, não recomendação individual de investimento (CVM). As fontes são os
canais Investidor Sardinha [S:id] e AUVP [A:id] e o curso Mestres do Capitalismo [C:aula],
descritos como "o método segundo a fonte", e a base regulatória verificada em 2026-12-27.

**REQUIRED BACKGROUND:** `regras-financeiras-vigentes-br` — antes de citar limite do FGC,
custódia, alíquota de IR ou IOF, regra da poupança, impenhorabilidade, regras do Tesouro
Reserva ou teto do MEI. Todo número volátil aqui vale como "verificado em 2026-12-27 —
reverificar via regras-financeiras-vigentes-br".

## Quando usar

- A família não tem reserva, tem uma de tamanho desconhecido ou quer saber se basta.
- A reserva está em lugar errado: renda variável, IPCA+, prefixado, CDB sem liquidez,
  um único banco, banco de taxa alta, ou parada em conta corrente.
- A reserva foi usada e é preciso decidir o que conta como emergência e como repor.
- Despesas anuais (IPVA, IPTU, matrícula, Natal) estão saindo da reserva ou do cartão.
- A renda é de autônomo, PJ, MEI, comissionado ou empresário, ou alguém vai empreender.
- A renda fixa bancária da família pode estar passando do limite do FGC num conglomerado.

Se a situação geral da família ainda não é conhecida, comece por
`financas-diagnostico-familiar`, que decide a ordem entre dívida cara, reserva, proteção e
investimento.

## Princípios centrais

1. **Múltiplo do custo essencial, não do salário.** Base: o que a família manteria
   desempregada [S:bOEmfru9qTQ] [S:mAD55BIwCRg]. Calcular sobre o salário infla a meta e
   atrasa anos o início dos investimentos.
2. **O multiplicador sai da estabilidade da renda e da rede de proteção.** 6 meses para
   renda estável, 12 para renda própria [S:bOEmfru9qTQ] [A:PxCnAE98aOE]; o curso usa uma
   escala de 3 a 12 [C:9.1]. Com dependentes ou renda única, piso de 6.
3. **Liquidez real vem antes de rentabilidade.** Só pós-fixado, sacável no mesmo dia, parte
   dela sacável num domingo sem celular [S:HTfQxGnp8zs] [C:9.1]. O rendimento perdido é o
   prêmio do seguro.
4. **Nunca 100% num lugar.** Camadas em instituições diferentes cobrem Pix noturno
   limitado, bloqueio de conta, banco digital instável e sistema fora do ar
   [A:x34UK8AcKD0] [S:AT1CSLrcL_I].
5. **O FGC protege valor, não liquidez.** Limite por CPF **por conglomerado**, teto global a
   cada 4 anos, e cerca de 2 meses de dinheiro parado numa liquidação (caso Master).
6. **A reserva vem antes de qualquer objetivo e só serve para imprevisto.** Com dívida
   cara, monte 1 mês de partida, quite a dívida e depois complete a reserva; sem dívida
   cara, todo aporte e todo extra vão para ela até completar. Depois de usada, é reposta
   antes de tudo [C:Hangout 07] [C:Hangout 09] [C:Hangout 12].
7. **O que se repete todo ano não é emergência, é promessa.** Despesas sazonais têm
   provisionamento próprio [S:9AiKziP-JLg] [C:Hangout 04].
8. **FGTS, seguro-desemprego e limite de cartão não são reserva** [S:bOEmfru9qTQ].

## Perguntas de diagnóstico (antes de aconselhar)

Peça os dados em tempo de execução; não presuma.

1. Qual é o custo essencial mensal, tirado do extrato de 3 meses e não de memória?
2. Como é a renda de cada um: CLT, servidor, autônomo, PJ, MEI, comissão? Qual foi o pior
   mês dos últimos 12? Quanto é recorrente e quanto é pontual?
3. Quem depende da renda? Há dependente com doença, pais idosos, renda única no casal?
   Há rede familiar que ajudaria numa crise? Se o provedor morrer ou ficar incapaz, o
   outro consegue movimentar a reserva?
4. A profissão é fácil de recolocar na cidade? Há segunda renda independente?
5. Existe reserva? Quanto, em que produtos, em quantas instituições e conglomerados? Há
   banco com agência? Dá para sacar parte num domingo, sem celular?
6. Há dívida cara (rotativo, cheque especial, empréstimo pessoal)? Quitá-la zeraria a reserva?
7. A reserva já foi usada? Para quê? Foi reposta? Viagem, Natal, IPVA saem dela?
8. Algum CPF passa de R$ 250 mil num conglomerado, contando os juros até o vencimento? Há
   conta conjunta? Alguém já recebeu do FGC nos últimos 4 anos?
9. Para autônomo ou empresário: a empresa tem conta e reserva próprias? Há pró-labore fixo?
   Quantos meses de fôlego a reserva pessoal dá?
10. Há plano de saúde e seguro dos bens caros, ou a reserva cobre esses riscos sozinha?

## Procedimento canônico

1. **Medir o custo essencial.** Some moradia, alimentação básica, contas, saúde,
   dependentes, transporte necessário, prestações que não se suspendem e o rateio mensal das
   anuais essenciais. Fica fora: lazer, conforto cancelável, aportes. Sem registro de 3
   meses, trate o número como provisório (método em `orcamento-familiar`).
2. **Escolher o multiplicador** pela tabela de `references/dimensionamento.md`: 3-4 só para
   servidor estável sem dependentes; 6 como piso com dependentes ou renda única; 9-12 para
   renda variável; 12 ou mais para autônomo e empresário. Ajuste para cima sem rede
   familiar ou com profissão de recolocação lenta.
3. **Calcular a meta e o prazo.** Meta = custo essencial × multiplicador. Prazo ≈ meta ÷
   aporte mensal. Defina os marcos: 1 mês (partida), 3, 6, meta.
4. **Encaixar na ordem de prioridades.** Reserva de partida de 1 mês antes de atacar a
   dívida cara; depois quitação; depois completar a reserva. Enquanto ela não existe: nada
   de financiar carro ou casa, nem risco grande (demissão voluntária, empreender).
5. **Direcionar o fluxo.** Aporte automático no dia do salário. Respeitada a ordem do
   passo 4 (partida → dívida cara → completar), o aporte e o 13º, bônus e receita não
   recorrente vão 100% para a reserva até a meta.
6. **Distribuir em camadas.** Espécie mínima; ~1 mês (ou ~1/3 numa reserva de 12) em banco
   com agência diferente do banco do dia a dia; o restante em Tesouro Selic, Tesouro
   Reserva ou CDB de liquidez diária de banco grande.
7. **Mapear o FGC.** Tabela CPF × conglomerado × valor no vencimento; nenhuma camada
   bancária da reserva em banco de taxa fora da curva; camadas em conglomerados distintos.
8. **Separar o provisionamento sazonal.** Anuais listadas pelo extrato de 12 meses, somadas,
   ÷ 12, em subconta separada da reserva.
9. **Escrever a regra de uso e de reposição** para a família (o que é emergência, ordem de
   saque, reposição obrigatória) e o gatilho de revisão: uma vez por ano e a cada mudança de
   vida.
10. **Completa a meta, redirecionar o aporte** para os objetivos e o longo prazo
    (`alocacao-de-carteira`, `independencia-financeira`).

## Regras de decisão mais importantes

- Se a renda é estável, então 6 meses; se é instável, 12; servidor estável sem dependentes
  pode ficar perto de 3 [S:bOEmfru9qTQ] [C:Hangout 07] [C:Hangout 08].
- Se há dependentes ou renda única, então nunca abaixo de 6, porque a reserva cobre doença e
  família, não só demissão [S:HTfQxGnp8zs] [A:PxCnAE98aOE].
- Se o dinheiro pode ser preciso a qualquer momento, então só pós-fixado com liquidez
  diária; prefixado e IPCA+ podem estar abaixo da curva no dia da necessidade
  [S:FFKGBZc6G_A] [C:9.1].
- Se pensou em CDB de banco pequeno, LCI/LCA, CRI, CRA, debênture, FII, ações ou
  multimercado para a reserva, então não, porque falta liquidez, FGC ou estabilidade
  [S:HTfQxGnp8zs] [S:mAD55BIwCRg] [C:Hangout 04].
- Se a taxa do CDB está muito acima dos pares, então ele não entra na reserva, mesmo dentro
  do FGC: numa liquidação o dinheiro fica preso [S:dezLFSuiZaM] [A:gt76tbspLXo].
- Se o valor no vencimento passa do limite do FGC por CPF no mesmo conglomerado, então
  divida entre grupos ou titulares [S:1i92Sn4fCg0].
- Se o gasto é previsível (viagem, Natal, IPVA, carro novo, promoção), então é objetivo com
  poupança própria, não saque da reserva [C:Hangout 04] [C:Hangout 07].
- Se a reserva foi usada, então reponha até o patamar antes de voltar aos outros objetivos
  [C:Hangout 07].
- Se quitar uma dívida zera a reserva e há risco de cair no cheque especial, então espere a
  próxima entrada [C:Hangout 07].
- Se a renda é irregular, então toda receita não recorrente vai para a reserva e o fôlego
  (reserva ÷ custo fixo) é acompanhado [C:Hangout 01].
- Se é dono de negócio, então reserva pessoal e reserva da empresa separadas, com pró-labore
  fixo [C:7.3] [C:Hangout 11].

## Guardrails

- **Educacional, não recomendação individual** nos termos da CVM. Nunca indique banco,
  emissor, fundo ou ETF específico como ordem; nomes de produto são categorias e exemplos.
- **Números voláteis** só com a data de verificação e via `regras-financeiras-vigentes-br`;
  pontos marcados como não confirmados (regras fiscais e de custódia do Tesouro Reserva) não
  são afirmados como fato.
- **Dados da família** (renda, saldos, bancos, CPFs, mapa do FGC) nunca vão para repositório,
  issue ou gist; sugira guardá-los numa pasta local privada fora de git público, como
  `~/financas/`.
- **Encaminhe a profissional** quando houver: penhora, bloqueio judicial ou dúvida de
  impenhorabilidade (advogado); seguro-desemprego negado com CNPJ ativo, titularidade e
  sucessão das contas, separação PF/PJ com impostos (contador ou advogado); patrimônio
  complexo ou conflito sério no casal sobre a reserva (planejador CFP).
- Ofertas de "taxa garantida para sua reserva" ou de "intermediar o FGC": tratar com
  `golpes-e-ofertas-suspeitas`.

## Índice das references (abra quando)

- `references/dimensionamento.md` — ao calcular a meta: base de cálculo, o que entra no
  custo essencial, tabela de multiplicador por perfil, marcos, fôlego, prazo de construção,
  caso do curso refeito.
- `references/construcao-e-uso.md` — ao montar o plano de construção, decidir 100% × 50/50,
  usar 13º/bônus, classificar um gasto como emergência, sacar, repor, ou quando a crise chegou
  sem reserva.
- `references/onde-guardar-camadas.md` — ao escolher onde guardar: camadas, tabela produto a
  produto, mecânica do Tesouro Selic e do Tesouro Reserva, IR/IOF na reserva,
  impenhorabilidade, risco operacional.
- `references/fgc-exposicao.md` — ao mapear o FGC: regras, produtos cobertos, caso Master,
  procedimento CPF × conglomerado, taxa fora da curva.
- `references/despesas-sazonais.md` — ao separar anuais e objetivos de curto prazo da
  reserva, ou para quem vive de renda (provisionamento anual).
- `references/autonomos-e-empresarios.md` — para renda própria: multiplicador, receita não
  recorrente, reserva da empresa, pró-labore, reserva antes de empreender, seguro-desemprego
  com MEI.
- `references/divergencias-e-posicoes.md` — quando a família cita uma fonte que diz outra
  coisa, ou para ver a leitura de especialista e os contrapontos.
- `references/numeros-de-referencia.md` — para conferir qualquer número com fonte e status,
  incluindo os números de época corrigidos.
- `references/glossario-e-fontes.md` — para termos, leituras recomendadas e títulos das
  fontes citadas.

Related: `financas-diagnostico-familiar`, `orcamento-familiar`, `quitacao-dividas`,
`renda-fixa-brasil`, `protecao-familiar-seguros`, `aumento-de-renda`,
`moradia-e-financiamento`, `alocacao-de-carteira`, `independencia-financeira`,
`golpes-e-ofertas-suspeitas`, `ir-investimentos-pf`.
