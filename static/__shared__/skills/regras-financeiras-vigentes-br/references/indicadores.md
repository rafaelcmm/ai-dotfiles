# Indicadores de mercado e valores de referência

Leitura da API SGS do BCB em **2026-12-27**. Indicador é o número que mais envelhece: trate cada
linha como fotografia da data de referência.

## Tabela

| Indicador | Valor | Data de referência | Série SGS |
|---|---|---|---|
| Selic meta | **13,75% a.a.** | vigente desde o Copom de 04/11/2026; mantida em 09/12/2026 (283ª reunião) | 432 |
| CDI | **13,65% a.a.** (0,050788% a.d.) | 23/12/2026 | 4389 / 12 |
| IPCA mensal | **0,36%** | nov/2026 | 433 |
| IPCA 12 meses | **4,82%** | nov/2026 | 13522 |
| TR | 0,1686% | período 23/12/2026 a 23/01/2027 | 226 |
| Poupança (rendimento do período) | 0,6694% | aniversário em 23/12/2026 | 195 |
| Salário mínimo | **R$ 1.621,00** (2026); **R$ 1.743,00** a partir de 01/01/2027 | Decretos 12.797/2025 e 13.219/2026 | – |

- **Status:** CONFIRMADO (API SGS; Copom em V69; salário mínimo em V30).

## Reverificar

```bash
curl -s "https://api.bcb.gov.br/dados/serie/bcdata.sgs.432/dados/ultimos/1?formato=json"
```

Troque `432` pela série da tabela. A resposta traz `data` e `valor`; registre os dois.

- Copom: https://www.bcb.gov.br/api/servico/sitebcb/copom/comunicados_detalhes?nro_reuniao=283 (trocar o
  número da reunião).
- Calendário do Copom de 2027 (Comunicado BCB 45.452, de 23/06/2026): **26-27/01**, 16-17/03, 27-28/04,
  15-16/06, 03-04/08, 21-22/09, 26-27/10, 07-08/12.
  - https://www.bcb.gov.br/api/conteudo/app/normativos/exibeoutrasnormas?p1=Comunicado&p2=45452
- Salário mínimo: Planalto → decretos de dezembro de cada ano.
  - https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2025/decreto/d12797.htm
  - https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2026/decreto/d13219.htm

## Validade de cada indicador

| Indicador | Muda quando | Reverificar antes de usar se |
|---|---|---|
| Selic meta | a cada reunião do Copom | já passou a próxima reunião (a próxima é 26-27/01/2027) |
| CDI | diariamente, colado na Selic | a data de referência tem mais de 7 dias ou houve Copom |
| IPCA | mensalmente (divulgação por volta do dia 10) | saiu o IPCA do mês seguinte |
| TR e poupança | a cada aniversário | o período informado já terminou |
| Salário mínimo | 1º de janeiro | o ano mudou |

## Onde o salário mínimo entra

- DAS-MEI (5% do mínimo): `mei-e-simples.md`.
- Impenhorabilidade de 40 salários mínimos: R$ 64.840 em 2026, R$ 69.720 em 2027 (`fgc-e-protecao.md`).
- Faixas de custódia do Educa+ (4 SM) e do Renda+ (6 SM): `tesouro-e-renda-fixa.md`.

## Leituras derivadas (cálculo, não fato normativo)

- Juro real aproximado com Selic 13,75% e IPCA 12 meses 4,82%: (1,1375 / 1,0482) − 1 ≈ 8,5% a.a. bruto.
- Pós-fixado líquido de 15% de IR com CDI de 13,65% e IPCA passado de 4,82%: (1 + 0,1365 × 0,85) /
  1,0482 − 1 ≈ 6,5% a.a. Isso é retrato ex-post, não retorno real esperado: para isso use a taxa real da
  NTN-B ou a expectativa de inflação. Decisão de alocação fica em `alocacao-de-carteira`.
- Selic acima de 8,5% → poupança na regra TR + 0,5% a.m., que perde para o CDI líquido na maioria dos
  prazos. Qualquer conclusão dessas cai quando a Selic muda: refaça a conta com o número novo.
