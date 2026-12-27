# Aplicações no exterior: apuração anual pela Lei 14.754

Referência de profundidade da skill `ir-investimentos-pf`. Números **verificados em 2026-12-27 — reverificar via `regras-financeiras-vigentes-br`**. Quando e quanto dolarizar, veículo e câmbio ficam em `investimento-exterior-etf`. Regras estrangeiras (retenção americana, estate tax, Irlanda) **não estão na base verificada**.

## Sumário
- Regras vigentes
- Método: apuração anual de uma conta no exterior
- Veículo e momento do imposto
- Entidades controladas, trusts e offshore
- Regras de decisão
- Erros comuns e correções às fontes

## Regras vigentes

| Regra | Valor | Norma | Status |
|---|---|---|---|
| Rendimentos de aplicações financeiras no exterior (ações, ETFs, REITs, renda fixa, ativos virtuais, contas remuneradas) | **15%** no ajuste anual, sem deduções, quando efetivamente percebidos (juros, dividendos, resgate, alienação, vencimento) | Lei 14.754/2023, arts. 2º a 9º; art. 3º, § 1º, I | CONFIRMADO, desde 01/01/2024 |
| Perdas | Compensam ganhos do mesmo ano e de anos seguintes | art. 9º | CONFIRMADO |
| Imposto pago no exterior | Crédito se houver tratado ou reciprocidade com o país | art. 4º | CONFIRMADO; aplicação ao caso dos EUA **não verificada** |
| Variação cambial isenta | Depósito **não remunerado** no exterior; moeda em espécie até US$ 5.000 por ano | Lei 14.754 | CONFIRMADO |
| Declaração | Ficha própria de aplicações no exterior na DAA | Lei 14.754 | CONFIRMADO |
| Isenção mensal (R$ 20 mil ou R$ 35 mil) | **Não existe** para aplicações no exterior | Lei 14.754; P&R 2026, pergunta 653 | CONFIRMADO |
| ETF ou BDR na B3 com ativos de fora | Não é "aplicação no exterior": segue a regra brasileira (15% no mês, DARF) | Lei 11.033 | ETF CONFIRMADO; BDR **não verificado** |
| IOF na remessa | 1,10% com finalidade de investimento; 3,5% transferência de disponibilidade e cartões; 0,38% residual | Decreto 6.306, art. 15-B (Decreto 12.499) | CONFIRMADO quanto ao texto; há DL 176/2025 e ADC 96 pendentes |

## Método: apuração anual de uma conta no exterior

1. **Inventarie** em 31/12 cada ativo e saldo: quantidade, custo de aquisição, rendimentos recebidos no ano (dividendos, juros), vendas e resgates.
2. **Converta para reais.** A regra de conversão (cotação e data de cada evento) está no P&R do ano; **não verificada** nesta base. Guarde os extratos da corretora com data e valor em moeda estrangeira.
3. **Classifique o que foi efetivamente percebido no ano**: dividendos e juros creditados, ganho em vendas e resgates. Valorização sem venda não é tributada.
4. **Some ganhos e rendimentos, abata perdas** do ano e o saldo de perdas de anos anteriores.
5. **Aplique 15%** sobre o saldo positivo.
6. **Abata o imposto pago no exterior** só se houver tratado ou reciprocidade aplicável e comprovação; se não houver, não abata.
7. **Lance na ficha de aplicações no exterior** da DAA, com os bens em Bens e Direitos pelo custo. O imposto é pago com o resultado da declaração.
8. **Registre as perdas remanescentes** para o ano seguinte.

Exemplo recalculado em `modelos-de-calculo.md`.

## Veículo e momento do imposto

- **ETF de ações na B3 e conta direta** pagam os mesmos 15% sobre o ganho; o ETF local recolhe por DARF no mês da venda, a conta direta no ajuste anual [S:NIeb4gzkfvM].
- **ETF de acumulação** (reinveste proventos) difere o imposto até a venda; por isso não serve como gerador de renda [S:NIeb4gzkfvM][C:9.7], mas é útil para quem está na faixa do IRPFM [S:SwOTqL0Q6Lg].
- **Dividendos americanos**: as fontes citam retenção de 30% nos EUA para estrangeiro e 15% via ETF domiciliado na Irlanda [S:5I7slt4c1Yg][S:NIeb4gzkfvM][S:2j3QywsgrZU]: **não verificado** (lei estrangeira). Se não houver crédito no Brasil, a retenção lá fora soma ao 15% daqui.
- **Estate tax americano** sobre ativos de situs americano acima de US$ 60 mil, 18% a 40% [A:i-Rd2OGF3lA]: **não verificado**. Para patrimônio relevante lá fora, especialista nos EUA e `protecao-familiar-seguros`.

## Entidades controladas, trusts e offshore

A Lei 14.754 tem regime próprio para entidades controladas no exterior e trusts. Os detalhes não foram lidos nesta base. Qualquer estrutura (offshore, trust, holding no exterior) é caso de contador e advogado com prática internacional; as fontes falam em compensar só acima de cerca de US$ 1 milhão lá fora [A:i-Rd2OGF3lA].

## Regras de decisão

- **Se** comprou qualquer ativo no exterior, **então** ele entra na declaração do ano seguinte, mesmo sem venda [S:KJaZpYsca64].
- **Se** vendeu com prejuízo lá fora, **então** registre: compensa ganhos do mesmo ano e seguintes.
- **Se** pensa em contar com crédito do imposto americano, **então** confirme tratado ou reciprocidade antes, **porque** sem eles não há crédito.
- **Se** recebe em dólar, **então** investir lá sem reconverter economiza IOF e spread [S:tSqsG1XdcEM], mas não muda o imposto brasileiro.
- **Se** a pessoa não aceita declarar ativos no exterior, **então** o máximo viável é ETF ou BDR na B3 [S:VBCLt7dsw8s]; deixar de declarar não é opção.
- **Se** pretende mudar de residência fiscal, **então** contador antes de sair, **porque** a saída fiscal tem regras próprias e há zonas cinzentas [S:LVmKHFUL3kY].

## Erros comuns e correções às fontes

| Afirmação | Fonte | Situação em 2026-12-27 |
|---|---|---|
| Faixas de 0 / 15 / 22,5% para o exterior | [S:Uht-dK2xd0Q] (MP 1.171/2023) | Superado: 15% fixo no ajuste anual |
| Isenção de R$ 35 mil/mês para o exterior | [S:Uht-dK2xd0Q] | Não aplicável a aplicações financeiras |
| "Imposto dos dois lados" | [C:9.2] | Anterior à lei; hoje há compensação de perdas e crédito condicionado a tratado/reciprocidade |
| "Investir direto lá fora não compensa pela burocracia" | [C:9.2][C:Hangout 05] | O argumento fiscal ficou mais fraco: apuração anual única com compensação de perdas |
| "Exterior protege do Estado" | [S:l-nYjy8uc94][S:Uht-dK2xd0Q] | Diversificação, não blindagem: segue tributado aqui |
| Não declarar porque "a Receita não fica sabendo" | erro comum [S:5I7slt4c1Yg][S:tSqsG1XdcEM] | Tudo é declarado no Brasil; a proteção real é estar em dia [C:Hangout 06] |
