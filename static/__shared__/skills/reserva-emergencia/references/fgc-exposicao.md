# Exposição ao FGC por conglomerado

Como mapear quanto da reserva (e da renda fixa bancária da família) está coberto pelo FGC,
por CPF e por conglomerado, e o que o caso Banco Master ensina. A análise de saúde do
emissor e de crédito privado em profundidade é de `renda-fixa-brasil`.

Regras: **verificado em 2026-12-27 — reverificar via `regras-financeiras-vigentes-br`.**

## Sumário

1. Regras vigentes
2. O que o FGC cobre e o que não cobre
3. Caso Banco Master: fatos e lições
4. Procedimento: mapa CPF × conglomerado × valor no vencimento
5. Regras de decisão para a reserva
6. Taxa fora da curva
7. Posições opinativas e contrapontos
8. Erros comuns

## 1. Regras vigentes

- **R$ 250.000 por pessoa** (CPF, ou CNPJ pela raiz) **por instituição ou conglomerado**,
  incluindo principal e rendimentos até a data da quebra (Regulamento do FGC, Anexo II da
  Res. CMN 4.222, art. 2º, consolidado com alterações de 2026).
- **Teto global de R$ 1.000.000** por credor contra o conjunto das instituições **a cada
  período de 4 anos consecutivos**. O que foi recebido do FGC consome esse teto.
- O FGC não usa intermediários e não cobra taxa para pagar; o pedido é feito pelo app do
  próprio FGC. Quem oferece "intermediação do FGC" é golpe (ver `golpes-e-ofertas-suspeitas`).
- Cooperativas de crédito têm fundo próprio, o FGCoop [S:1i92Sn4fCg0].
- O FGC é entidade privada mantida pelos bancos, não órgão público [S:1i92Sn4fCg0].

O curso fala em "R$ 250 mil por título/instituição" [C:9.2] [C:Hangout 09]: a leitura
correta é **por conglomerado**, com o teto de 4 anos. O material do curso é anterior ao
caso Master.

## 2. O que o FGC cobre e o que não cobre

**Cobre:** depósitos à vista (conta corrente), poupança, depósitos a prazo (CDB, RDB),
contas-salário, LC, LH, LCI, LCA, LCD e compromissadas de empresa ligada.

**Não cobre:** LIG (não consta da lista do regulamento, apesar de muitas fontes afirmarem o
contrário), CRI, CRA, debêntures, CCB, instrumentos subordinados, captações no exterior,
fundos de investimento, previdência. Título público não precisa de FGC: o risco é soberano.

Caixinha ou conta remunerada de banco digital: a cobertura depende de qual é o papel e quem
o emite (normalmente CDB/RDB do próprio banco, coberto). Leia o termo.

## 3. Caso Banco Master: fatos e lições

Fatos com fonte governamental:
- O BCB decretou em **18/11/2025** a liquidação extrajudicial do Banco Master, do Banco
  Master de Investimento, do Banco Letsbank e da Master Corretora. Depois vieram a Will
  Financeira (Will Bank), em 21/01/2026, e o Banco Master Múltiplo, em 17/03/2026.
- O FGC começou a pagar em **17/01/2026**: cerca de 2 meses depois da liquidação. Estimativa
  de R$ 40,6 bilhões para cerca de 800 mil credores, o maior acionamento da história do FGC.
- O limite aplicado foi de R$ 250 mil por CPF **por conglomerado**.
- Um vídeo citava liquidação em 11/11/2025 [A:gt76tbspLXo]; a data oficial é 18/11/2025.
- O total pago até nov/2026 (cerca de R$ 54,8 bi) aparece só na imprensa: não confirmado.

Lições práticas para a reserva:
1. Bancos do **mesmo conglomerado dividem** um único limite. O Will Bank pertencia ao grupo
   Master: quem tinha R$ 200 mil em cada um tinha R$ 250 mil cobertos, não R$ 400 mil.
2. O que passa do limite vira crédito na massa liquidanda, **sem prazo** para receber.
3. Mesmo coberto, o dinheiro ficou **cerca de 2 meses parado** e a rentabilidade do período
   se perdeu. Para reserva, isso é falha de liquidez, não só de rentabilidade.
4. Taxa muito acima do mercado com o argumento "tem FGC" é sinal de risco. O FGC cobre valor,
   não prazo nem rentabilidade futura [S:dezLFSuiZaM] [A:gt76tbspLXo] [A:daR4HMACpfM].
5. O teto de R$ 1 milhão em 4 anos limita quem pulveriza em vários bancos que quebram.
6. Golpes de "intermediação do FGC" acompanham as liquidações.

Reação regulatória (contexto, não muda a decisão da família): a Res. CMN 5.295/2026, em
vigor desde 01/06/2026, cobra contribuição adicional e exige alocação em títulos públicos de
quem capta muito com garantia do FGC em relação ao patrimônio, com escalonamento até
01/07/2028. A Res. 5.238/2025, com objetivo semelhante, foi revogada antes de vigorar.

## 4. Procedimento: mapa CPF × conglomerado × valor no vencimento

Consolida [S:1i92Sn4fCg0] [S:7OROKjIO4fY] [S:y4d-uZ8eF0w] [S:sUF31PQQdfE] [S:dezLFSuiZaM]
[C:9.2] [C:9.4] [C:Bônus 9].

1. **Liste cada aplicação bancária** da família (conta, poupança, CDB, RDB, LCI, LCA, LC,
   caixinha), com titular (CPF), instituição emissora e valor atual.
2. **Identifique o conglomerado** de cada emissor. Banco digital, financeira e banco de
   investimento podem ser do mesmo grupo de um banco maior. Confirme na relação de
   instituições associadas do FGC ou nas informações do BCB; o nome comercial não basta.
3. **Projete o valor no vencimento** (principal + juros). É ele, não o valor aplicado, que
   precisa caber em R$ 250 mil por CPF por conglomerado. Exemplo do canal: aplicar cerca de
   R$ 150 mil a juros altos para chegar perto de R$ 250 mil [S:1i92Sn4fCg0].
4. **Some por CPF × conglomerado** e marque o que passa do limite.
5. **Some por CPF no total**: o teto de R$ 1 milhão limita o que o FGC paga em 4 anos, não
   o que se pode aplicar; desconte o que o CPF já recebeu nesse período.
6. **Titularidade.** Conta conjunta divide o limite entre os titulares; contas individuais
   do casal dobram a cobertura [S:1i92Sn4fCg0]. Concentrar tudo num CPF reduz a cobertura
   [C:Hangout 03]. A conveniência fiscal e sucessória da titularidade é tema de contador e
   advogado.
7. **Acima do limite**, reduza a exposição ou passe a analisar o emissor (método de
   `renda-fixa-brasil`).
8. **Diversifique também dentro do FGC**: vários emissores reduzem o dinheiro parado se um
   quebrar [C:9.4] [C:Bônus 9].

Saída: tabela CPF × conglomerado × valor no vencimento × folga até o limite. Guarde-a fora
de repositório público (ex.: `~/financas/`, privado).

## 5. Regras de decisão para a reserva

- **A camada de liquidez diária da reserva não fica em banco de taxa alta**, mesmo dentro
  do FGC: numa liquidação, ela fica presa justamente quando é preciso. Prefira título
  público ou banco grande.
- **Camadas em conglomerados diferentes.** A camada 1 (banco com agência) e a camada 2
  bancária, se houver, ficam em grupos distintos; o Tesouro, por ser soberano, não entra no
  limite.
- **Se o valor no vencimento passa de R$ 250 mil por CPF no mesmo conglomerado, divida**,
  porque o excedente vira crédito na massa sem prazo [S:1i92Sn4fCg0].
- **Se um CPF tem mais de R$ 1 milhão em renda fixa bancária**, a quebra de vários
  emissores no mesmo período de 4 anos deixaria parte descoberta; acima disso, análise de
  emissor virou obrigatória [S:j7fDhCESNJo] [S:9uuwH4YUEZg].
- **Banco grande (S1)** não tem regra que garanta socorro acima do FGC; o FGC tem fôlego
  para bancos pequenos e médios, não para um sistêmico [S:1i92Sn4fCg0] [S:TLmowvoBFvI]. Para
  a reserva, o argumento prático é outro: banco grande dificilmente é liquidado de surpresa
  e tem agência.

## 6. Taxa fora da curva

Referências de mercado (heurísticas datadas) [A:gt76tbspLXo] [S:dezLFSuiZaM] [C:9.2]:
- grandes bancos pagam ~100% do CDI; médios, 105% a 110%;
- acima de ~120% do CDI é ação promocional ou alerta; o Master captava a 130-150%;
- CDB promocional costuma ter teto (ex.: 200% do CDI até R$ 5 mil, muito menos acima)
  [S:7OROKjIO4fY].

Para a reserva, a decisão é simples: taxa fora da curva não entra. Para o médio prazo, a
checagem completa do emissor (custo de captação, Basileia, lucro recorrente, sinais de
mercado) está em `renda-fixa-brasil`.

## 7. Posições opinativas e contrapontos

- **"O FGC não é garantia, porque é privado e pode mudar"** [S:mAD55BIwCRg]. Contraponto: o
  FGC pagou o caso Master dentro das regras. O risco real é passar do limite, o teto de
  4 anos e a demora, não a garantia desaparecer.
- **"Banco S1 não quebra; o governo seria obrigado a salvar"** [S:7OROKjIO4fY]
  [S:gb01p_axVSs]. Contraponto: nenhuma norma garante socorro acima do FGC.
- **"Respeitando o limite, vale emprestar a banco arriscado"** [S:sUF31PQQdfE], depois
  revista pelo próprio autor [S:dezLFSuiZaM]. Contraponto: perde-se ~2 meses de rendimento,
  consome-se o teto de 4 anos e, para a reserva, perde-se a liquidez.
- **Curso (pré-Master): CDBs de bancos médios a 106-115% do CDI** para objetivos de médio
  prazo, dentro do FGC e pulverizados [C:9.2] [C:Hangout 04] [C:Bônus 9]. Leitura: aceitável
  para médio prazo dentro do limite; nunca para a reserva.

## 8. Erros comuns

- Aplicar R$ 250 mil cheios num emissor: os juros estouram o limite [S:1i92Sn4fCg0].
- Ignorar que bancos do mesmo conglomerado dividem o limite [S:dezLFSuiZaM].
- Confundir corretora com emissor: o risco é de quem emitiu; a corretora é custodiante
  [S:7OROKjIO4fY] [S:gb01p_axVSs]. A parte exposta numa quebra de corretora é o saldo em
  caixa não aplicado [C:9.2].
- Achar que LIG, CRI, CRA ou debênture têm FGC.
- Achar que o FGC paga em dias, ou que paga a rentabilidade contratada até o vencimento.
- Concentrar o casal num CPF e perder metade da cobertura.
- Pagar alguém para "agilizar" o FGC.
