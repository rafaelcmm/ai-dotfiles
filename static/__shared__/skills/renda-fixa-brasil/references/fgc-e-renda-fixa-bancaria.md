# FGC, emissor bancário e renda fixa bancária (CDB, LCI, LCA, LCD, poupança)

Legenda: **(v. 2026-12-27)** = número volátil; reverificar via `regras-financeiras-vigentes-br`.
Tamanho e desenho da reserva de emergência ficam em `reserva-emergencia`.

## Sumário

1. Produtos bancários e o que o FGC cobre
2. Regras do FGC
3. Método — dimensionar dentro do FGC
4. Método — checar o emissor e a "taxa fora da curva"
5. Lições do caso Banco Master
6. LCI, LCA e LCD: prazo mínimo, carência, safra fiscal
7. Poupança
8. Mercado secundário de CDB
9. Regras de decisão de emissor
10. Erros comuns
11. Ressalvas

## 1. Produtos bancários e o que o FGC cobre

O risco é de **quem emitiu**, não de onde você comprou. A corretora é custodiante e pode ser
trocada; saldo parado na conta e CDB do mesmo banco são o mesmo risco de crédito [S:7OROKjIO4fY]
[S:1i92Sn4fCg0] [S:gb01p_axVSs]. Os ativos ficam custodiados na B3 em nome do investidor; numa
quebra de corretora, a parte exposta é o **saldo em caixa não aplicado** [C:9.2]
[C:9.2-corretoras] [C:Hangout 03].

Cobertos pelo FGC (Regulamento, art. 2º, consolidado; v. 2026-12-27): depósitos à vista, de
poupança e a prazo (CDB, RDB), contas-salário, LC, LH, **LCI, LCA, LCD** e compromissadas de
empresa ligada.

**Não cobertos:** **LIG** (corrigido: não consta da lista do art. 2º), instrumentos
subordinados, captações no exterior, depósitos judiciais; e todo crédito não bancário (CRI, CRA,
debêntures, CCB, fundos). Cooperativa de crédito é coberta pelo **FGCoop**, não pelo FGC; o
cooperado é sócio [S:1i92Sn4fCg0].

O FGC é entidade **privada** mantida pelos bancos, não órgão público [S:1i92Sn4fCg0]. Não usa
intermediários nem cobra para pagar: "intermediação do FGC" é golpe que acompanha liquidações
(ver `golpes-e-ofertas-suspeitas`).

## 2. Regras do FGC

(v. 2026-12-27; Res. CMN 4.222, Anexo II, art. 2º, §§ 2º e 3º, com alterações da Res. CMN
5.279/2026)

- **R$ 250 mil por CPF (ou CNPJ pela raiz) por instituição ou conglomerado**, incluindo
  principal e rendimentos até a data da quebra.
- **Teto global de R$ 1 milhão** por credor contra o conjunto das instituições, **a cada quatro
  anos consecutivos**. O que foi usado do FGC reduz o saldo disponível.
- O FGC cobre **valor, não prazo nem rentabilidade futura**: o dinheiro fica parado semanas ou
  meses e a taxa contratada se perde [S:dezLFSuiZaM] [A:gt76tbspLXo] [A:daR4HMACpfM].
- Conta conjunta divide o limite entre titulares; contas individuais do casal dobram a cobertura
  [S:1i92Sn4fCg0].
- Res. CMN 5.295/2026 (vigente desde 01/06/2026): contribuição adicional e alocação obrigatória
  em títulos públicos para instituições que captam muito com garantia do FGC em relação ao
  patrimônio, escalonada até 01/07/2028. A Res. 5.238/2025 foi revogada antes de vigorar.
- O FGC tem fôlego para quebras de bancos pequenos e médios; para banco sistêmico não há regra
  que garanta socorro [S:1i92Sn4fCg0] [S:TLmowvoBFvI].

## 3. Método — dimensionar dentro do FGC

Consolida [S:1i92Sn4fCg0] [S:7OROKjIO4fY] [S:y4d-uZ8eF0w] [S:sUF31PQQdfE] [S:dezLFSuiZaM]
[C:9.2].

**Entrada:** aplicações em CDB, LCI, LCA, LCD, RDB, LC ou poupança.

1. **Identifique emissor e conglomerado.** Bancos do mesmo grupo dividem **um único** limite (o
   Will Bank pertencia ao grupo Master). O curso fala em "R$ 250 mil por título/instituição": a
   leitura correta hoje é por CPF por conglomerado, somando todos os títulos.
2. **Projete o valor no vencimento.** Principal + juros até a data precisam caber em R$ 250 mil
   (ex.: aplicar ~R$ 150 mil a juros altos para chegar perto do teto) [S:1i92Sn4fCg0].
3. **Some todos os emissores** contra o teto de R$ 1 milhão em 4 anos e desconte o que já foi
   pago pelo FGC nesse período.
4. **Conta conjunta** divide o limite; considere contas individuais.
5. **Cooperativa:** FGCoop, regras próprias.
6. **Acima do teto**, aplique o método da seção 4 a cada banco.
7. **Diversifique dentro do FGC:** vários emissores reduzem o tempo de dinheiro parado se um
   quebrar [C:9.4] [C:Bônus 9]. Confira o segmento prudencial do banco no BCB [S:pVyWAtaWd88].

**Saída:** mapa CPF × conglomerado × valor no vencimento. Guarde-o fora de repositório público
(ex.: pasta privada `~/financas/`).

## 4. Método — checar o emissor e a "taxa fora da curva"

Consolida [S:dlkqTvoUBLs] [S:sUF31PQQdfE] [A:gt76tbspLXo] [A:daR4HMACpfM].

**Entrada:** CDB ou LCI acima de ~110%–120% do CDI, ou exposição acima do FGC.

1. **Compare com os pares:** grandes bancos ~100% do CDI; médios 105%–110%. Acima de 120% é ação
   promocional ou alerta [A:gt76tbspLXo] [S:dezLFSuiZaM]. O curso exibia, em 2019, CDBs de bancos
   médios entre 106% e 115% do CDI como opção normal de médio prazo [C:9.2] [C:Hangout 03];
   compatível com o teto.
2. **Calcule o custo de captação.** A 130% do CDI (CDI de 13,65% a.a., v. 2026-12-27), o banco
   paga ~18% a.a. e precisa de ativos muito arriscados para fechar a conta; no auge do caso
   Master, com Selic perto de 15%, passava de 20%.
3. **Olhe os números:** lucro recorrente e de caixa (não reavaliação contábil); índice de Basileia
   com folga sobre o mínimo (~11%–12% citado, depende dos adicionais; não reverificado);
   imobilização baixa (limite de 50%); ativos ilíquidos (precatórios, FIDCs) [S:dlkqTvoUBLs].
4. **Sinais de mercado:** crescimento explosivo de captação; rating especulativo; plataformas
   suspendendo a distribuição; muitos papéis do mesmo banco no secundário a taxas muito altas;
   grandes vencimentos concentrados em ano de juro alto [A:daR4HMACpfM] [S:dlkqTvoUBLs].
5. **Mecanismo de quebra:** CDB em % do CDI encarece para o banco quando a Selic sobe; banco
   quebra por liquidez, não por lucro [A:daR4HMACpfM].

**Saída:** aceitar dentro do FGC, reduzir a exposição ou recusar.

## 5. Lições do caso Banco Master

Fatos (v. 2026-12-27): liquidação extrajudicial do Banco Master S/A, Master de Investimento,
Letsbank e Master Corretora em **18/11/2025** (um vídeo cita 11/11/2025 [A:gt76tbspLXo]: a data
oficial é 18/11); FGC começou a pagar em **17/01/2026** (~2 meses), estimativa de ~R$ 40,6 bi
para ~800 mil credores, limite por CPF **por conglomerado**, pedido pelo app do FGC. Will Bank
liquidado em 21/01/2026 e Banco Master Múltiplo em 17/03/2026. Total pago de ~R$ 54,8 bi até
nov/2026: só imprensa, não confirmado. O Master captava a 130%–150% do CDI.

1. Bancos do mesmo conglomerado dividem um limite.
2. O que passa do limite vira crédito na massa liquidanda, sem prazo para receber.
3. Taxa muito acima do mercado com o argumento "tem FGC" é sinal de risco.
4. O teto de R$ 1 milhão em 4 anos limita quem pulveriza em vários bancos que quebram.
5. Golpes de "intermediação do FGC" acompanham as liquidações.

## 6. LCI, LCA e LCD: prazo mínimo, carência, safra fiscal

- **Prazo mínimo de vencimento** (corrigido; v. 2026-12-27; Res. 4.410 e 5.006 com redação da
  Res. CMN 5.215/2025): **LCI** 6 meses em geral, 36 meses se atualizada mensalmente por índice
  de preços; **LCA** 6 meses em geral, 12 meses se atualizada por índice de preços. Antes de
  22/05/2025 o mínimo era 9 meses. Os "30–60 ou 60–90 dias de carência" citados no curso
  [C:Bônus 9] [C:Hangout 10] **não valem**; confira sempre a oferta.
- **Carência × vencimento:** carência é o período sem poder resgatar; vencimento é o fim do
  título. Carência não é "prazo para não perder dinheiro" [C:Hangout 10].
- **LCD:** alíquota 0% para PF, vencimento mínimo 12 meses, coberta pelo FGC (v. 2026-12-27).
- **Safra fiscal:** emitida **e** integralizada até 31/12/2026 = isenta; emitida **ou**
  integralizada desde 01/01/2027 = IRRF 5%. Conta completa em
  `comparacao-liquida-e-gross-up.md` (abrir pelo SKILL.md).

## 7. Poupança

- Regra (depósitos desde 04/05/2012; v. 2026-12-27): com Selic meta acima de 8,5% a.a., TR +
  0,5% ao mês; com Selic até 8,5%, TR + 70% da Selic mensalizada. Depósitos até 03/05/2012:
  sempre TR + 0,5% a.m. Hoje vale TR + 0,5% (0,6694% no aniversário de 23/12/2026). Isenta de
  IR para PF.
- **Impenhorabilidade** (confirmada; v. 2026-12-27): até 40 salários mínimos (CPC, art. 833, X),
  exceto contra dívida de alimentos e sobre o que exceder 50 SM mensais. O STJ (Tema 1.285,
  nov/2026) estendeu a proteção a conta-corrente, espécie, fundos e outras aplicações com perfil
  de reserva contínua; não vale para aplicações especulativas nem sobras de meses anteriores em
  conta-corrente. 40 SM = R$ 64.840 em 2026 e R$ 69.720 em 2027.
- Leitura: rende abaixo do CDI líquido na maioria dos prazos e perdeu para a inflação em vários
  anos [S:pVyWAtaWd88]. Serve como camada de saque presencial da reserva; a impenhorabilidade só
  pesa para quem tem risco judicial real. O curso a aceita só como "melhor que nada"
  [C:Hangout 04] [C:Hangout 10].

## 8. Mercado secundário de CDB

- A taxa alta do secundário vem do desconto aceito por quem vendeu; muitos papéis do mesmo banco
  à venda a taxas altas é sinal de estresse [S:dlkqTvoUBLs].
- CDB sem liquidez diária: só dinheiro que fica até o vencimento; a venda antecipada sai com
  desconto ou não é possível [S:tKMe-Fa_fcg] [S:3Z9m_b5NJUs] [C:9.4].
- CDB não aceita recompra do mesmo papel: cada aporte compra um título novo [C:Hangout 12].
- CDB promocional tem teto (ex.: 200% do CDI até R$ 5 mil e muito menos acima) [S:7OROKjIO4fY]
  [S:dezLFSuiZaM]. Leia o contrato [S:2d8RUQPeDKg].
- Mínimo comum de CDB em corretora ~R$ 5 mil: condição comercial do emissor, varia por oferta.

## 9. Regras de decisão de emissor

- Se o valor no vencimento passa de R$ 250 mil por CPF no mesmo conglomerado, então divida
  [S:1i92Sn4fCg0].
- Se a taxa está muito acima dos pares, então pergunte onde o banco aplica para pagá-la antes de
  aceitar [A:gt76tbspLXo].
- Se for comprar CDB de banco em dificuldade, então fique bem abaixo do teto e use dinheiro que
  pode ficar ~2 meses parado [S:dezLFSuiZaM].
- Se quer mais retorno que um CDB de banco sólido, então não compre CDB de banco frágil apoiado
  só no FGC; crédito privado analisado é opção apenas para quem sabe fazer a triagem
  (`credito-privado-e-plataformas.md`) [S:2d8RUQPeDKg].
- Se a família já passa de R$ 1 milhão em renda fixa bancária, então leve o excesso ao Tesouro
  Direto; crédito privado só como parcela pequena e triada [S:j7fDhCESNJo] [S:9uuwH4YUEZg].
- Se o saldo está parado na conta da corretora, então aplique-o [C:9.2] [C:9.2-corretoras].

## 10. Erros comuns

- Investir R$ 250 mil cheios em um emissor (os juros estouram o limite); ignorar o conglomerado
  [S:1i92Sn4fCg0] [S:dezLFSuiZaM].
- Confundir corretora com emissor; achar o FGC órgão público; achar banco mais seguro que
  corretora [S:1i92Sn4fCg0] [C:Hangout 03].
- Cair em CDB promocional sem ler o teto.
- Concentrar os investimentos do casal num CPF: perde cobertura do FGC e trava a liquidez da
  família se o titular morrer.
- Achar que LIG tem FGC.

## 11. Ressalvas

- Patrimônio acima de R$ 1 milhão em renda fixa bancária: o FGC deixa de ser a proteção
  principal; o título público passa a ser o lastro [S:9uuwH4YUEZg].
- "Banco S1 não quebra; o governo seria obrigado a salvar" [S:7OROKjIO4fY] [S:gb01p_axVSs] é
  opinião; nenhuma norma garante socorro acima do FGC. Planeje o limite também em banco grande.
- As regras do FGC mudaram em 2026; reverifique antes de planos longos.
