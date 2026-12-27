# Proventos: dividendos, JCP, rendimentos de FII e a tributação de alta renda

Referência de profundidade da skill `ir-investimentos-pf`. Números **verificados em 2026-12-27 — reverificar via `regras-financeiras-vigentes-br`**. Escolha de ações pagadoras e armadilhas de yield ficam em `acoes-analise-fundamentalista`; triagem de FII em `fiis-fundos-imobiliarios`.

## Sumário
- Regras vigentes
- Retenção mensal de 10% sobre dividendos
- Imposto mínimo anual (IRPFM): método
- Redutor do art. 16-B
- JCP
- Rendimentos de FII
- Regras de decisão
- Erros comuns e correções às fontes
- Ressalvas

## Regras vigentes

| Provento | Regra | Norma | Status |
|---|---|---|---|
| Dividendos (até R$ 50 mil/mês da mesma PJ) | Sem retenção; isentos na DAA, **mas entram na base do IRPFM** | Lei 9.250, arts. 6º-A e 16-A (Lei 15.270/2025) | CONFIRMADO, desde 01/01/2026 |
| Dividendos acima de R$ 50 mil no mês, mesma PJ para a mesma PF | IRRF de **10% sobre o total** do mês, sem deduções; pagamentos do mês somados | Lei 9.250, art. 6º-A | CONFIRMADO |
| Lucros apurados até 2025, distribuição aprovada até 31/12/2025, pagos nos termos do ato | Fora da retenção e fora da base do IRPFM | Lei 15.270 | CONFIRMADO |
| Dividendos de empresa do Simples | Receita entende que a retenção se aplica; ADI 7.917 sem julgamento de mérito | P&R "Tributação de altas rendas", questão 10 | CONFIRMADO (entendimento da Receita; disputa pendente) |
| Remessa de dividendos ao exterior | IRRF de 10%, com exceções | Lei 9.249, art. 10, § 4º | CONFIRMADO |
| JCP | IRRF de **17,5%**, exclusivo na fonte | LC 224/2025, art. 8º | CONFIRMADO, desde 01/01/2026 |
| Rendimentos de FII/Fiagro | Isentos se: cotas só em bolsa/balcão, 100+ cotistas, cotista com menos de 10%, grupo ligado com menos de 30% | Lei 11.033, art. 3º, III | CONFIRMADO; também fora da base do IRPFM |

## Retenção mensal de 10% sobre dividendos

1. Some, por empresa pagadora, tudo o que ela pagou à PF no mês.
2. Se passar de R$ 50.000, a fonte retém 10% sobre o **total**, não sobre o excedente.
3. A retenção é antecipação: no ajuste anual ela abate o IRPFM, e o que sobrar volta (se a renda total ficar abaixo de R$ 600 mil, a retenção volta no ajuste) [S:SwOTqL0Q6Lg]. A mecânica exata da restituição no programa de 2027 não foi publicada; confira o P&R do exercício.

## Imposto mínimo anual (IRPFM): método

1. **Some a renda total do ano** (REND): salários, aluguéis, ganhos, dividendos, juros, tudo — **exceto** LCI, LCA, LIG, LCD, CRI, CRA, CDA, WA, CDCA, LH, CPR negociada no mercado financeiro, poupança, FII/Fiagro elegíveis, fundos de infraestrutura e da Lei 11.478, indenizações, isentos ou de alíquota zero (exceto ações e participações societárias, ou seja, **dividendos entram**) e dividendos de lucros até 2025 aprovados até 31/12/2025.
2. **Se REND ≤ R$ 600 mil**, não há IRPFM.
3. **Alíquota** = REND ÷ 60.000 − 10, em pontos percentuais, até o teto de **10%** a partir de R$ 1,2 milhão.
4. **IRPFM bruto** = alíquota × REND.
5. **Abata** o IRPF devido do ano, as retenções na fonte (inclusive os 10% de dividendos) e o redutor do art. 16-B.
6. **Saldo positivo** é imposto a pagar no ajuste; saldo negativo de retenções, restituição.

Exemplos recalculados em `modelos-de-calculo.md`.

O que os vídeos chamam de "limite de R$ 600 mil de dividendos isentos" simplifica: o limite é sobre a renda **total** [S:hwQgDhq74kg][S:01glnuBawPk].

## Redutor do art. 16-B

- Quando a carga da empresa (IRPJ + CSLL efetivos) somada ao IRPFM passa da alíquota nominal, o excesso é reduzido [A:mbwbRdenzCc].
- Tetos citados pelas fontes: 34% para não financeiras; 40% ou 45% para financeiras [A:mbwbRdenzCc][S:SwOTqL0Q6Lg]. O redutor está CONFIRMADO; os percentuais exatos **não foram relidos**.
- Consequência: para quem recebe de empresa que já paga a carga cheia, o adicional tende a ser residual. Para lucro presumido e Simples, a conta muda; isso é caso de contador.

## JCP

- Retido a 17,5% na fonte, tributação exclusiva: não volta no ajuste e não é compensado.
- Os vídeos citam 15% [S:01glnuBawPk][S:aja12kLTwiw]: **desatualizado**.
- Uma fonte secundária fala em vigência em 01/04/2026; pela leitura do art. 14 da LC 224, a data é 01/01/2026.

## Rendimentos de FII

- Isentos nas condições da tabela. Perde a isenção quem tem 10% ou mais das cotas, sozinho, ou grupo ligado com 30% ou mais.
- O fundo passa a sofrer IRRF definitivo de 5% sobre LCI/CRI/LCA/CRA/LIG novos a partir de 01/01/2027 (Lei 15.588): a distribuição continua isenta, mas encolhe (ver `fiis-fundos-imobiliarios`).
- Venda de cota: 20% (`apuracao-mensal-renda-variavel.md`).

## Regras de decisão

- **Se** uma mesma empresa paga à PF mais de R$ 50 mil num mês, **então** haverá retenção de 10% sobre o total, **porque** a regra soma os pagamentos do mês (Lei 15.270).
- **Se** a renda total do ano passa ou pode passar de R$ 600 mil, **então** simule o IRPFM antes de decidir composição de carteira e titularidade, **porque** FII elegível, LCI/LCA/CRI/CRA e poupança ficam fora da base e dividendos entram.
- **Se** está nessa faixa, **então** compare FII elegível, ETF de acumulação e holding como formas de diferir ou reduzir a base [S:SwOTqL0Q6Lg][S:hwQgDhq74kg][A:mbwbRdenzCc], com contador, **porque** cada caminho tem custo e risco próprios.
- **Se** a empresa pagadora já tem carga de IRPJ+CSLL perto do teto, **então** o adicional é residual pelo redutor.
- **Se** o casal concentra renda num só CPF, **então** reavalie: além do argumento da Receita [C:Hangout 03], concentrar pode empurrar esse CPF para o IRPFM; a titularidade também afeta partilha e sucessão (regime de bens).
- **Se** recebe JCP, **então** conte com 17,5% retido e definitivo.
- **Se** depende de dividendos de empresa do Simples, **então** trate a retenção como provável e acompanhe a ADI 7.917.

## Erros comuns e correções às fontes

| Afirmação | Fonte | Situação em 2026-12-27 |
|---|---|---|
| "Tributação de dividendos é só proposta" | [S:y4Bn5ifv7jQ] | Desatualizado: é lei desde 01/2026 |
| "15% sobre dividendos" | [S:BhTLyjGPgK0] | Proposta que não vingou; vigora 10% na fonte acima de R$ 50 mil/mês + IRPFM |
| "R$ 600 mil de dividendos isentos" | [S:hwQgDhq74kg][S:01glnuBawPk] | Simplificação: R$ 600 mil é sobre a renda total |
| JCP a 15% | [S:01glnuBawPk][S:aja12kLTwiw] | 17,5% desde 01/01/2026 |
| Ações pagadoras tratadas como isentas na carteira rentista | [C:9.7] | Anterior à Lei 15.270; para alta renda, refaça a conta |
| Dividendos em "Rendimentos Isentos" na DAA | [S:SbWukEU87QE] | Continua o lançamento usual até R$ 50 mil/mês; a ficha do IRPFM e das retenções no programa de 2027 ainda não foi publicada |

## Ressalvas

- O pequeno investidor está fora da retenção e do IRPFM; o ponto válido do autor é que as faixas não têm correção automática [S:SwOTqL0Q6Lg].
- Holding e reorganização societária para fugir da base: só com contador e advogado; zonas cinzentas podem ser contestadas (`planejamento-tributario-legal.md`).
- Cônjuge como sócio para dividir faixas envolve risco patrimonial em divórcio [S:hwQgDhq74kg][S:SwOTqL0Q6Lg].
