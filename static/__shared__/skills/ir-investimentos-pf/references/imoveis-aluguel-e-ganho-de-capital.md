# IR sobre imóveis da pessoa física: carnê-leão de aluguel e ganho de capital na venda

Referência de profundidade da skill `ir-investimentos-pf`. A tabela mensal e o redutor foram **verificados em 2026-12-27 — reverificar via `regras-financeiras-vigentes-br`**. As regras de carnê-leão (deduções, código, prazo) e de ganho de capital imobiliário **não foram lidas na base verificada**: tudo o que vem marcado **não verificado** deve ser conferido no P&R do ano e no programa GCAP antes de usar. Decidir entre imóvel físico e FII fica em `fiis-fundos-imobiliarios`; alugar x comprar moradia em `moradia-e-financiamento`.

## Sumário
- Aluguel recebido: carnê-leão
- Método: carnê-leão mensal e ajuste anual
- Holding para imóveis de aluguel
- Venda de imóvel: ganho de capital
- Regras de decisão
- Erros comuns

## Aluguel recebido: carnê-leão

- Aluguel recebido de **pessoa física** é tributável pela tabela progressiva mensal, recolhido pelo próprio locador no carnê-leão (definição da base: [S:h6Hy6-6If_c]). Aluguel pago por **pessoa jurídica** tem IR retido pela fonte.
- Tabela mensal vigente: `regras-financeiras-vigentes-br` (verificado em 2026-12-27); a faixa "isento até R$ 1.903,98" de [S:h6Hy6-6If_c] está desatualizada.
- Redutor mensal da Lei 15.270 (até R$ 5 mil zera; decresce até R$ 7.350): CONFIRMADO para rendimentos tributáveis mensais; a aplicação ao carnê-leão do caso concreto é **não verificada** — o Carnê-Leão Web calcula.
- Deduções usuais do aluguel: IPTU, condomínio e taxa de administração da imobiliária **pagos pelo locador**, além de dependentes, pensão e INSS de autônomo no mês (**não verificado** na base).
- Código e prazo usuais: recolhimento até o último dia útil do mês seguinte ao recebimento (**não verificado**).

## Método: carnê-leão mensal e ajuste anual

1. **Registre cada recebimento** de aluguel no mês (Carnê-Leão Web, no e-CAC), com o CPF do locatário.
2. **Lance as deduções** cabíveis que o locador pagou (IPTU, condomínio, administração), com comprovante.
3. **Calcule** pela tabela mensal; o sistema aplica deduções e redutor. Exemplo: aluguel líquido de R$ 3.000, sem deduções, dá 15% × 3.000 − 394,16 = R$ 55,84 antes do redutor e de deduções.
4. **Pague o DARF** gerado pelo sistema até o vencimento.
5. **Importe o carnê-leão na DAA.** O aluguel **soma** com salário e outras rendas tributáveis no ajuste: quem já está em 27,5% pelo salário paga no ajuste a diferença entre a alíquota marginal e o que recolheu mês a mês. O imposto mensal baixo não é o custo final.
6. **Vários imóveis**: todos os aluguéis do mês somam na mesma base. Imóvel comum do casal: o aluguel pode ser dividido entre os carnê-leões dos cônjuges (ver `declaracao-anual.md`).

## Holding para imóveis de aluguel

- Segundo a fonte, uma holding no lucro presumido paga cerca de 11-14,5% sobre o aluguel, contra até 27,5% no carnê-leão [S:hwQgDhq74kg][S:LVmKHFUL3kY]. O percentual é **não verificado**: a presunção de 32% para serviços em geral (IRPJ e CSLL) está CONFIRMADA, o enquadramento da locação nela não foi verificado, e a carga final depende de PIS/COFINS, que se extinguem em 2027 com a entrada da CBS, e da retenção de 10% sobre dividendos acima de R$ 50 mil/mês ao sócio.
- Com um imóvel só, compare antes com vender e comprar FIIs elegíveis, cujos rendimentos são isentos [S:hwQgDhq74kg][S:LVmKHFUL3kY].
- Holding não serve a qualquer patrimônio; o próprio autor só a oferece a partir de R$ 3 milhões [S:LVmKHFUL3kY]. Envolve ITBI, ITCMD, custos contábeis e regime de bens: advogado e contador. Regime da PJ em `aumento-de-renda`.

## Venda de imóvel: ganho de capital

Toda esta seção é regra usual da Receita, **não verificada** na base de 2026-12-27.

1. **Ganho** = valor de venda − custo de aquisição (preço declarado + benfeitorias comprovadas e declaradas + custos de corretagem pagos pelo vendedor).
2. **Alíquotas progressivas de ganho de capital**: 15% até R$ 5 milhões de ganho; 17,5% de 5 a 10 milhões; 20% de 10 a 30 milhões; 22,5% acima.
3. **Isenções e reduções usuais**: único imóvel até R$ 440 mil sem outra venda nos últimos 5 anos; venda de imóvel residencial com reaplicação do valor em outro residencial em até 180 dias; fatores de redução para imóveis antigos; bens de pequeno valor até R$ 35 mil no mês.
4. **Apure no GCAP** (programa da Receita) e pague o DARF até o último dia útil do mês seguinte à venda; importe na DAA.
5. **Imóvel herdado ou doado**: o custo é o valor declarado na transmissão; a diferença tributada pode ser cobrada na transmissão ou na venda futura. Caso de contador e advogado.

## Regras de decisão

- **Se** recebe aluguel de pessoa física, **então** carnê-leão todo mês, mesmo que o valor seja baixo, **porque** a soma entra no ajuste anual.
- **Se** compara imóvel alugado com FII, **então** compare líquido de IR, vacância, manutenção e administração; o aluguel paga IR progressivo e o rendimento de FII elegível é isento [S:h6Hy6-6If_c][S:59ZPGMxO-vE].
- **Se** tem vários imóveis de aluguel e alíquota marginal de 27,5%, **então** estude holding com contador; **se** tem um só, compare com FIIs.
- **Se** vai vender imóvel, **então** simule o ganho no GCAP e verifique as isenções antes de fechar o negócio, **porque** a de reaplicação tem prazo.
- **Se** vendeu imóvel para comprar FIIs ou ações, **então** a isenção de reaplicação (se existir no caso) exige outro imóvel residencial, não ativos financeiros.

## Erros comuns

- Achar que aluguel baixo "não precisa de carnê-leão".
- Esquecer que o aluguel soma com o salário no ajuste.
- Deduzir despesa paga pelo inquilino.
- Usar o preço anunciado, não o valor líquido, na comparação imóvel x FII [S:h6Hy6-6If_c][S:59ZPGMxO-vE].
- Não declarar benfeitorias com comprovante, perdendo o custo maior na venda.
