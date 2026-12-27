# Teto de retorno plausível pela Selic vigente

Como transformar "quanto essa oferta promete" num veredito, usando o juro livre de risco do
momento como régua. Os números de mercado abaixo foram **verificados em 2026-12-27 —
reverificar via regras-financeiras-vigentes-br** antes de usar.

## Sumário

- Por que a régua é a Selic e não um número fixo
- Conversões (mensal, anual, % do CDI, líquido)
- Faixas de decisão
- A régua anual do curso e por que envelheceu
- Retorno realista de longo prazo (para comparar com promessas de carteira)
- Tabela de promessas típicas recalculadas
- Erros comuns

## Por que a régua é a Selic

O título público pós-fixado é o piso de risco doméstico. Quem promete muito acima dele está
assumindo risco que precisa ser nomeado, ou está mentindo [C:Hangout 14] [S:1iRqQ8uSEJk]. Os
vídeos usam "1% a 2% ao mês" como teto "normal", mas esse número depende da Selic da época
(os vídeos vão de Selic 5,25% a ~15%) [S:w1TjWFl5hns] [S:-BYwSXbfiXo] [S:2R0G4t-20ig]. Fixar um
número em reais ou em % sem olhar a Selic erra nos dois sentidos: com Selic baixa, 1% ao mês
garantido já é suspeito; com Selic alta, 1% ao mês é só o CDI.

Referência vigente: Selic meta 13,75% a.a. e CDI 13,65% a.a. em 23/12/2026; IPCA 12 meses 4,82%
(nov/2026) (verificado em 2026-12-27 — reverificar via regras-financeiras-vigentes-br).

## Conversões

- Mensal a partir do anual: (1 + anual)^(1/12) − 1. CDI de 13,65% a.a. ≈ **1,07% a.m. bruto**.
- Anual a partir do mensal: (1 + mensal)^12 − 1. 2% a.m. ≈ 26,8% a.a.; 3% a.m. ≈ 42,6% a.a.;
  10% a.m. ≈ 214% a.a.
- % do CDI: taxa anual prometida ÷ CDI anual. 2% a.m. ≈ 196% do CDI hoje.
- Líquido de IR (renda fixa tributada): CDI com IR de 15% ≈ 11,6% a.a. ≈ 0,92% a.m.; com 22,5%
  ≈ 0,84% a.m. As alíquotas estão em `regras-financeiras-vigentes-br`.
- Real: (1 + nominal) ÷ (1 + inflação) − 1, por divisão e não subtração [C:Hangout 07]. CDI
  líquido de 15% com IPCA de 4,82% ≈ 6,5% a.a. real.
- Promessa "por dia": use dias úteis (~252/ano). 1% ao dia útil ≈ 12x ao ano.

## Faixas de decisão

Leitura de especialista construída a partir das fontes; trate como triagem, não como regra
legal.

| Promessa (convertida) | Leitura | Próximo passo |
|---|---|---|
| Até ~100% do CDI | Faixa normal de renda fixa | Checar emissor e FGC na skill `renda-fixa-brasil` |
| ~100% a ~120% do CDI | Plausível em banco médio ou crédito privado; grandes pagam ~100%, médios 105–110% [A:gt76tbspLXo] [S:dezLFSuiZaM] | Saúde do emissor (`renda-fixa-brasil`) |
| ~120% a ~150% do CDI "com FGC" | Alerta forte: custo de captação alto obriga a ativos arriscados; o Master captava a 130–150% | `taxa-fora-da-curva-e-plataformas.md` |
| Acima de ~1,5x o CDI vigente (≈1,56% a.m. com CDI de 13,65%), **garantido**; 2% a.m. é piso absoluto em qualquer ciclo de juros, não substitui o 1,5x | Golpe até prova em contrário | Checklist completo; não investir |
| Alto mas **sem** garantia (plataformas de 19–24% a.a., P2P, crédito de empresa pequena) | Não é renda fixa no sentido de segurança; compare com renda variável [S:zuhCK2AovAQ] [C:Hangout 14] | Só depois de dívida cara quitada, reserva completa e renda estável: só o que se aceita perder, pulverizado |
| Ganho diário, semanal ou "por operação" fixo | Impossível pela conta composta | Reprovar |

A palavra que decide é **garantido**. Retorno alto com risco declarado pode ser legítimo (ações,
crédito arriscado). Retorno alto sem risco declarado não existe [S:72R4BqVn4rw] [S:NqdajK3xxsM].

## A régua anual do curso

O curso dá uma régua nominal: retorno realista no mercado entre 12% e 20% ao ano, até ~30% só
para quem é muito arrojado e 100% em ações, e mesmo isso improvável; acima disso é marketing que
explora a ganância [C:1.4]. A régua é de 2018–2019, com Selic de 6,5%: naquela época 12–20%
equivalia a ~2–3x o CDI. **Hoje o CDI sozinho já paga ~13,65% a.a. bruto**, então a régua
absoluta perdeu o sentido. Use a versão relativa: quanto acima do livre de risco, e com que
risco declarado.

## Retorno realista de longo prazo

Para julgar promessas sobre "carteiras", "robôs" ou "gestão":

- Meta realista do curso: 6% a 8% a.a. acima da inflação para carteira diversificada com renda
  variável [C:Hangout 10]; régua de retorno real líquido >6% excelente, 3–6% satisfatório, <3%
  ruim, e a maioria fica em 3–4% [C:Hangout 03].
- Os canais usam 6% real nos vídeos recentes e 8% nos antigos [S:akBtohs1BoQ] [A:3ZIpb-EzI8w]
  [S:aXttTDQrQiQ]. A AUVP dá ~5% como média histórica do juro real [A:EnRfg7tKHLQ].
- Leitura de especialista: quem promete consistentemente mais de ~8% real líquido, ou "nunca
  perder", está vendendo, não informando. Esperar 100–200% é especulação [S:HthTNiHjKWg].

## Tabela de promessas típicas recalculadas

| Promessa | Mensal | Anual | % do CDI (13,65%) | Veredito |
|---|---|---|---|---|
| "1% ao mês garantido" | 1,00% | 12,7% | ~93% | Normal hoje; suspeito se Selic estiver baixa |
| "2% ao mês garantido" | 2,00% | 26,8% | ~196% | Pirâmide até prova em contrário |
| "3% ao mês" | 3,00% | 42,6% | ~312% | Reprovar |
| "10% ao mês" (Avestruz Master) | 10% | ~214% | ~1.570% | Reprovar |
| "Invista 500, ganhe 300/mês" [C:1.2] | 60% | absurdo | — | Reprovar |
| "R$ 1.000 viram R$ 150.000 em 1 ano" [C:9.1] [C:9.5] | ~52% | 14.900% | — | Reprovar |
| "1% ao dia" [C:1.2] | ~23% | ~1.130% | — | Reprovar |
| CDB a 130–150% do CDI "com FGC" | 1,4–1,6% bruto | 17,7–20,5% | 130–150% | Alerta forte (ver caso Master) |

## Erros comuns

- Comparar promessa mensal com taxa anual, ou % do CDI com % ao mês.
- Usar a Selic do vídeo antigo como régua de hoje [S:J3b-PXE2OL4] [S:WKq7gqBj62Q].
- Esquecer o IR ao comparar com produto isento; esquecer que "líquido" da oferta pode ser
  bruto disfarçado.
- Achar que retorno alto "com contrato" é garantido: contrato não paga se o devedor não tem
  dinheiro [C:Hangout 14].
