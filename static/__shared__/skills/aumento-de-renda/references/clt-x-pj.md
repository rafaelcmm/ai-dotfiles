# CLT ou PJ: comparação de propostas

## Sumário

- Método
- Como ler a proposta
- O que a base de fatos muda no exemplo do canal
- Proteções obrigatórias de quem vira PJ
- Pejotização
- Erros comuns

Fontes: [S:7wpcGSsShmk], [A:ih1BFuL8YmM], [C:7.3], [C:Hangout 11]. Números regulatórios:
verificado em 2026-12-27 — reverificar via `regras-financeiras-vigentes-br`.

## Método

1. **Some o pacote CLT anual:** salário × 12, 13º, férias + 1/3, FGTS (depósito mensal sobre o salário; percentual fora da base de fatos, reverificar) e
   benefícios (alimentação, transporte, plano de saúde), considerando dependentes. Some o
   IRPF e o INSS **descontados** para chegar ao líquido anual. O canal também cita o
   rendimento do FGTS como argumento; não verificado na base. Inclua também o valor
   esperado das proteções na demissão: multa rescisória do FGTS e seguro-desemprego
   (reverificar valores via `regras-financeiras-vigentes-br`).
2. **Calcule o faturamento PJ equivalente.** Ele precisa cobrir:
   - impostos da PJ: MEI se a atividade e o faturamento couberem; senão Simples (anexo
     conforme o CNAE) ou Presumido (ver `formalizacao-e-regime-tributario.md`);
   - contador;
   - pró-labore com INSS (para manter cobertura previdenciária) e o IRPF dele;
   - seguro de vida e invalidez; plano de saúde (ver `protecao-familiar-seguros`);
   - férias não remuneradas (o mês sem faturar);
   - reserva maior, pela ausência de seguro-desemprego (ver `reserva-emergencia`).
3. **Margem de referência do canal:** 25% sobre o PJ equivalente (heurística).
4. **Compare líquido com líquido**, não bruto com bruto, e no mesmo horizonte anual.

## Como ler a proposta [S:7wpcGSsShmk]

- PJ que não cobre o PJ equivalente com folga tende a não compensar: os benefícios perdidos
  superam a diferença. O canal cita R$ 500 a R$ 1.000 acima do salário CLT; em salários
  maiores a folga necessária é proporcionalmente maior. Recuse ou renegocie.
- PJ imposta, com horário fixo e subordinação, é sinal de alerta (e passivo trabalhista para
  a empresa).
- PJ negociada em que os dois lados ganham tende a valer.
- Entra na conta a estabilidade da demanda: um único contratante é risco de concentração.

## O que a base de fatos muda no exemplo do canal

O vídeo calculava, para CLT de R$ 5 mil com dois dependentes, empate do PJ acima de ~R$ 77,8
mil/ano, com Simples de 9,30%. Esse cálculo é **de outra época e precisa ser refeito**:

- **IRPF desde 01/2026:** redutor zera o imposto mensal até R$ 5.000 de rendimento
  tributável e reduz parcialmente até R$ 7.350 (Lei 15.270/2025, CONFIRMADO). Isso melhora o
  lado CLT nessa faixa, e também o pró-labore do PJ.
- **INSS do pró-labore fora do Simples:** a empresa paga 20% e o sócio 11% (retido),
  CONFIRMADO. No Simples as regras dependem do anexo: reverificar com contador.
- **Simples:** alíquotas nominais por anexo de 4% a 33%, efetiva menor (CONFIRMADO). Os
  9,30% do vídeo não foram confirmados: use o anexo do CNAE real e verifique o Fator R (ver
  `formalizacao-e-regime-tributario.md`).
- **MEI:** teto de R$ 81 mil em 2026, R$ 110 mil em 2027 e R$ 140 mil a partir de 2028
  (LC 238/2026, CONFIRMADO). Muitas atividades intelectuais não cabem no MEI: confira o CNAE.
- **Salário mínimo** (base do DAS-MEI e do piso do INSS): R$ 1.621 em 2026, R$ 1.743 em 2027.
- Distribuição de lucros alta (> R$ 50 mil/mês da mesma PJ) tem retenção de 10% na fonte
  sobre o total pago no mês (Lei 15.270/2025; detalhe em `separacao-pf-pj-e-pro-labore.md`).

Tabela completa em `numeros-de-referencia.md`. Para a conta individual, encaminhe a contador.

## Proteções obrigatórias de quem vira PJ

Desde o primeiro mês:

- conta PJ separada, pró-labore fixo e reserva da empresa (ver
  `separacao-pf-pj-e-pro-labore.md`);
- contribuição ao INSS: no MEI, os 5% do salário mínimo dão benefícios de um salário mínimo e
  contam para a aposentadoria por idade (idade mínima mais tempo mínimo, regra da EC 103/2019);
  benefício acima do mínimo exige contribuir sobre valor maior fora do DAS. O complemento até
  20% do mínimo (Lei 8.212, art. 21, §3º) só serve a contagem recíproca e regras de transição
  (verificado em 2026-12-27 — reverificar via `regras-financeiras-vigentes-br`; caso concreto
  com advogado previdenciário); com pró-labore, o benefício segue o salário de contribuição.
  Previdência própria e seguro de invalidez cobrem a diferença (`protecao-familiar-seguros`);
- seguro de vida e invalidez; plano de saúde;
- provisão para férias e 13º: um PJ entrevistado separava 10% da renda para férias e 20%
  para aposentadoria [A:ih1BFuL8YmM];
- reserva de ~12 meses de custo, contra 6 da CLT [S:zw57gquMkUg] (ver `reserva-emergencia`).

## Pejotização

Contratar como PJ quem trabalha como empregado (subordinação, horário, pessoalidade) para
reduzir encargos. Gera passivo trabalhista para a empresa [S:7wpcGSsShmk]. Para o
trabalhador, o risco é aceitar perder direitos sem compensação no preço. Dúvida concreta de
vínculo: advogado trabalhista.

## Erros comuns

- Olhar só o valor mensal, sem pró-labore, seguro, saúde nem reserva [S:7wpcGSsShmk].
- Comparar bruto PJ com líquido CLT.
- Usar alíquota de Simples de um vídeo em vez do anexo do próprio CNAE.
- Esquecer que o MEI não dispensa o IRPF da pessoa física [C:7.4].
- Abrir MEI logo após demissão sem considerar o seguro-desemprego (regra em
  `formalizacao-e-regime-tributario.md`).
