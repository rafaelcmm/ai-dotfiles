# Separar PF e PJ, pró-labore e distribuição de lucros

## Sumário

- Princípio
- Método passo a passo
- Tributação da retirada (pró-labore × lucros)
- Modelo: ponto de equilíbrio com pró-labore
- Erros comuns

Fontes: [C:7.3][C:7.5][C:Hangout 11][C:Hangout 12][S:lATzqSBAKOQ][S:17M_jUr4PvM]
[S:7wpcGSsShmk]. Números: verificado em 2026-12-27 — reverificar via
`regras-financeiras-vigentes-br`.

## Princípio

Empresa e família são entidades separadas. O negócio paga ao dono um pró-labore previsto
nas contas; lucro distribuído é outra coisa. Misturar as contas é, segundo o curso, o erro
que mais fecha pequenas empresas [C:7.3]. Os canais dizem o mesmo: separe as contas PJ e PF
e tire só o pró-labore ou a retirada definida [S:lATzqSBAKOQ][S:17M_jUr4PvM]. Vale também
para o autônomo sem CNPJ: trate a atividade como empresa.

## Método passo a passo

1. **Contas bancárias e registros separados.** A empresa nunca paga diretamente o custo de
   vida do dono [C:7.3].
2. **Pró-labore é despesa fixa** (despesa com pessoal). **Distribuição de lucros** é
   movimentação não operacional, de tempos em tempos (trimestral ou anual) [C:7.3][C:7.5].
3. **Escada de pró-labore por faixa de faturamento,** até chegar ao salário justo. Exemplo
   do curso: até R$ 5 mil de faturamento, R$ 1.000; de R$ 5 a 10 mil, R$ 1.500; e assim por
   diante. Confira se cada degrau não destrói a margem [C:7.3].
4. **Lance o pró-labore futuro nas projeções** mesmo enquanto ele é zero; sem isso, ponto
   de equilíbrio e ROI parecem melhores do que são [C:7.3].
5. **Evite "mês bom eu tiro mais, mês ruim seguro meu custo"** e não trate como pró-labore
   "tudo o que sobra no mês": drena o caixa nos meses bons e esconde margens ruins
   [C:7.3][C:Hangout 11].
6. **Reserva da empresa primeiro.** Se os sócios já têm reserva pessoal, podem reduzir ou
   suspender o pró-labore por alguns meses para formar a reserva do negócio, e depois
   reinvestir a maior parte da sobra [C:Hangout 11]. Empresa que empata todo mês precisa
   revisar preço, estrutura de custos e produtividade antes que um imprevisto force
   empréstimo caro [C:Hangout 12]. Tamanho da reserva pessoal em `reserva-emergencia`.
7. **Some a tributação da PF à decisão** (abaixo) e refaça a mistura pró-labore × lucros com
   o contador.
8. **Feche o caixa** semanalmente e revise os números todo mês
   (`controle-financeiro-do-negocio.md`) [C:7.3].

## Tributação da retirada

O curso é anterior às regras abaixo e trata a distribuição só como movimentação de caixa.

- **Pró-labore:** entra na tabela mensal do IRPF, com redutor que zera o imposto até R$ 5.000
  de rendimento tributável e reduz parcialmente até R$ 7.350 (Lei 15.270/2025, CONFIRMADO).
  INSS fora do Simples: a empresa paga 20% sobre o pró-labore e o sócio 11%, retido pela
  empresa (Lei 8.212; Lei 10.666, CONFIRMADO). No Simples, depende do anexo: reverificar.
  O pró-labore com INSS mantém a cobertura previdenciária do dono [S:7wpcGSsShmk].
- **Lucros e dividendos:** IRRF de 10% sobre o total quando a mesma PJ paga mais de R$ 50
  mil no mês à mesma pessoa física (CONFIRMADO). Exceção: lucros apurados até 2025 com
  distribuição aprovada até 31/12/2025, pagos nos termos originais.
- **Empresa do Simples:** a Receita entende que a retenção se aplica; a ADI 7.917 teve
  liminar negada e o mérito está pendente no STF (posição da Receita CONFIRMADA; desfecho em
  aberto).
- **Imposto mínimo (IRPFM):** renda total acima de R$ 600 mil/ano; alíquota cresce até 10%
  a partir de R$ 1,2 milhão; dividendos entram na base; apuração na declaração de 2027
  (ano-calendário 2026). Há redutor quando a carga da PJ somada à da PF passa da nominal.
- **Regra de decisão:** vai distribuir lucros altos → simule a retenção de 10% acima de R$ 50
  mil/mês por fonte e o imposto mínimo anual antes de fixar a política de retirada.
  Detalhe tributário da PF em `ir-investimentos-pf`; caso concreto, contador.

## Modelo: ponto de equilíbrio com pró-labore [C:7.3]

- **Entradas:** faturamento, custos fixos (incluindo o pró-labore da escada), custos
  variáveis, margem de contribuição percentual.
- **Cálculo:** ponto de equilíbrio = fixos (com pró-labore) ÷ margem percentual.
- **Saída:** o faturamento mínimo para pagar o pró-labore definido. Sem o pró-labore nos
  custos, a margem aparece maior do que é.
- **Exemplo ilustrativo:** fixos de R$ 4.000 + pró-labore de R$ 1.500, margem de 60% →
  ponto de equilíbrio ≈ R$ 9.167/mês.

## Erros comuns [C:7.3][C:Hangout 11]

- Misturar contas PF e PJ, sobretudo quando "a empresa é a pessoa".
- Não prever pró-labore, ou fixar um pró-labore irreal logo no primeiro mês.
- Retiradas altas e variáveis em vez de escada fixa.
- Distribuir lucro sem reserva da empresa.
- Virar PJ sem pró-labore, seguro ou reserva maior [S:7wpcGSsShmk].
- Ignorar a retenção de 10% e o imposto mínimo ao planejar distribuições altas.
