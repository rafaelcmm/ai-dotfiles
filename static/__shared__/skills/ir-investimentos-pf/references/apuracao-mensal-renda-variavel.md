# Apuração mensal de renda variável: ações, FII, ETF, BDR, ouro e day trade

Referência de profundidade da skill `ir-investimentos-pf`. Números **verificados em 2026-12-27 — reverificar via `regras-financeiras-vigentes-br`** antes de usar. O que é regra de mercado ou de programa da Receita e não foi lido na base verificada está marcado **não verificado**. Prazos, códigos e pagamento do DARF estão em `darf-prazos-e-calendario.md`.

## Sumário
- Regras vigentes por ativo
- Método: apuração do mês
- Custo médio
- Compensação de prejuízo
- Isenção de R$ 20 mil: como ler
- Day trade
- Regras de decisão
- Erros comuns
- Correções às fontes

## Regras vigentes por ativo

| Ativo | Alíquota sobre o ganho | Isenção mensal | IRRF na operação | Norma | Status |
|---|---|---|---|---|---|
| Ações à vista (swing trade) | 15% | Vendas no mês até R$ 20.000 | 0,005% sobre o valor da venda ("dedo-duro") | Lei 11.033, arts. 2º e 3º, I | CONFIRMADO |
| Ouro ativo financeiro | 15% | Vendas no mês até R$ 20.000, limite contado **à parte** do das ações | 0,005% | Lei 11.033, art. 3º, I | CONFIRMADO |
| Day trade (qualquer ativo de bolsa) | 20% | Nenhuma | 1% sobre o resultado positivo, compensável no imposto do mês | Lei 11.033, art. 2º; Lei 9.959/2000, art. 8º | CONFIRMADO |
| Cotas de FII e Fiagro (venda) | 20% | Nenhuma | — | Lei 8.668/1993, art. 18 (redação da Lei 9.779) | CONFIRMADO |
| ETF de ações (renda variável) na B3 | 15% (20% em day trade) | **Nenhuma** | 0,005% | Lei 11.033, art. 2º; P&R IRPF 2026, pergunta 707 | CONFIRMADO |
| ETF de renda fixa | Retido na fonte pelo prazo médio da carteira (25/20/15%) | — | é a própria retenção | Lei 13.043, art. 2º | CONFIRMADO (detalhe em `renda-fixa-fundos-e-come-cotas.md`) |
| BDR | 15% sobre o ganho, sem a isenção de R$ 20 mil; proventos de BDR tributados como rendimento do exterior | — | — | regra de mercado | **não verificado** na base |
| Opções, termo, futuros | 15% (20% em day trade) | Nenhuma | — | Lei 11.033, art. 2º (renda variável em geral) | núcleo CONFIRMADO; regras de cada derivativo **não verificadas** |

Os vídeos e aulas resumem "renda variável = 15%" [C:Hangout 03]. Isso vale para ações; FII paga 20% e ETF não tem isenção.

## Método: apuração do mês

Fonte do método: [S:SbWukEU87QE], com a regra conferida na Lei 11.033.

1. **Separe as operações do mês por natureza**, cada uma com a sua apuração: (a) ações à vista comuns; (b) ouro ativo financeiro; (c) FII/Fiagro; (d) ETF de ações e demais renda variável comum sem isenção; (e) day trade. O programa de apuração (planilha, app da corretora ou serviço pago) precisa manter essas "caixas" separadas para o cálculo da isenção; na compensação de prejuízo, (a), (b) e (d) costumam formar uma só caixa de operações comuns (ver compensação).
2. **Some o valor das vendas** de ações à vista no mês (não o lucro). Faça o mesmo, à parte, com o ouro.
3. **Se as vendas de ações somarem até R$ 20.000**, o ganho de ações do mês é isento. Ele vai para a declaração anual como rendimento isento, não gera DARF. As outras caixas (FII, ETF, day trade) seguem tributadas mesmo assim.
4. **Calcule o resultado de cada venda**: valor líquido de venda (descontados corretagem, emolumentos e taxas) menos quantidade × custo médio.
5. **Some os resultados da caixa** e abata o prejuízo acumulado **da mesma natureza** (ver compensação).
6. **Aplique a alíquota** da caixa (15% ou 20%) sobre o saldo positivo.
7. **Desconte o IRRF** já retido no mês (0,005% das vendas comuns; 1% do day trade).
8. **Some as caixas** e gere o DARF (ver `darf-prazos-e-calendario.md`). Guarde notas de corretagem e memória de cálculo enquanto mantiver a posição e por mais 5 anos após a declaração da venda (prazo usual; **não verificado** na base).
9. **Atualize o controle**: novo custo médio de cada ativo e saldo de prejuízo por natureza. É esse controle que a declaração anual vai consumir.

**Critério de qualidade:** no fim do mês o controle responde, sem recalcular nada, (a) o custo médio atual de cada posição, (b) o prejuízo a compensar por natureza e (c) se houve DARF e de quanto.

## Custo médio

- O custo médio é ponderado: (quantidade anterior × custo médio anterior + quantidade comprada × preço + custos da compra) ÷ nova quantidade.
- **Vendas não mudam o custo médio**, só a quantidade.
- Corretagem e emolumentos da compra entram no custo; os da venda reduzem o valor de venda (prática usual; **não verificado** na base).
- Bonificação, desdobramento e grupamento mudam quantidade e custo unitário; bonificação costuma ter custo atribuído informado pela empresa (**não verificado** na base; confira o aviso da companhia e o P&R do ano).
- A declaração anual usa esse mesmo custo (quantidade × custo médio), nunca o valor de mercado [S:SbWukEU87QE].

## Compensação de prejuízo

- Prejuízo só compensa ganho **da mesma natureza** e não expira [S:hwQgDhq74kg][S:SbWukEU87QE]. Na prática da Receita (P&R do ano), operações comuns e day trade formam caixas separadas, e FII forma caixa própria (**não verificado** na base; confira o P&R). Ações à vista, ETF de renda variável e derivativos em operação comum costumam compensar entre si; separe-os só para calcular a isenção de R$ 20 mil (**não verificado**; confira no P&R do ano).
- Registre o prejuízo **no mês em que ocorre**, mesmo em mês isento ou sem DARF. Sem esse registro, a compensação fica sem lastro na declaração.
- Prejuízo apurado em mês de vendas até R$ 20 mil em ações: a prática usual permite carregá-lo (**não verificado** na base; confira o P&R).
- Manter uma posição perdedora "como lembrete" sem realizar desperdiça a compensação quando há ganhos a abater no mesmo ano; a decisão de vender, porém, é de carteira (`alocacao-de-carteira`), não só fiscal.

## Isenção de R$ 20 mil: como ler

- É limite de **volume vendido no mês**, não de lucro. Passou de R$ 20.000 em vendas, o ganho do mês inteiro é tributado, não só o excedente (leitura do texto "valor das alienações").
- Só ações à vista (e ouro, à parte). Não vale para FII, ETF, BDR, opções nem day trade.
- Vender em dois meses diferentes para caber no limite é planejamento lícito; usar o limite todo mês para "realizar ganho sem imposto" e recomprar também é, desde que as operações sejam reais.
- O autor usa vendas dentro da isenção como substituto de dividendo na fase de renda [S:BhTLyjGPgK0]; funciona para carteiras em que as vendas mensais cabem no limite.

## Day trade

- Compra e venda do mesmo ativo no mesmo dia, na mesma corretora (definição usual; **não verificado** na base).
- 20% sobre o ganho, sem isenção, com IRRF de 1% sobre o resultado positivo que se abate no DARF do mês.
- Prejuízo de day trade só compensa ganho de day trade (prática da Receita; confira o P&R).

## Regras de decisão

- **Se** vendeu ações por mais de R$ 20 mil no mês, **então** apure tudo e emita DARF, **porque** a isenção é de volume e cai inteira.
- **Se** vendeu cota de FII ou de ETF com lucro, **então** há DARF qualquer que seja o valor, **porque** essas classes não têm a isenção [S:CwlWitwDloQ][S:2j3QywsgrZU][S:NIeb4gzkfvM].
- **Se** teve prejuízo, **então** registre no mês, **porque** é ele que reduz o imposto futuro.
- **Se** está em acumulação, **então** evite girar a carteira, **porque** ganho não realizado não paga IR e cada venda antecipa imposto e custo [S:aja12kLTwiw]. Rebalanceie pelo aporte [C:9.6].
- **Se** a família não mantém controle de custo médio, **então** reconstrua pelas notas de corretagem ou pelo extrato da B3 antes da próxima venda, **porque** sem custo não há base de cálculo defensável.
- **Se** opera derivativos, aluguel de ações ou mercado a termo, **então** encaminhe a contador, **porque** cada um tem regra própria que esta base não verificou.

## Erros comuns

- Achar que a isenção de R$ 20 mil vale para FII ou ETF [S:CwlWitwDloQ][S:NIeb4gzkfvM][C:Hangout 03].
- Tratar o limite como lucro de R$ 20 mil.
- Declarar ações pelo valor de mercado em vez do custo [S:SbWukEU87QE].
- Não registrar prejuízo de mês isento e perder a compensação.
- Misturar day trade com operação comum na mesma apuração.
- Esquecer de abater o IRRF retido (0,005% e 1%) e pagar a mais.
- Confiar que "a corretora já faz": o informe da corretora mostra retenções e posições; a apuração é do investidor.

## Correções às fontes

| Afirmação | Fonte | Situação em 2026-12-27 |
|---|---|---|
| "Renda variável paga 15%" | [C:Hangout 03] | Vale para ações; FII paga 20%; ETF não tem isenção |
| 20% na venda de FII "só pela imprensa" | sínteses | Agora CONFIRMADO (Lei 8.668, art. 18) |
| ETF de ações sem isenção, 15% | [S:NIeb4gzkfvM][A:9ZBL46pilFo] | Agora CONFIRMADO (P&R 2026, pergunta 707) |
| IRRF de 1% no day trade "não confirmado" | sínteses | CONFIRMADO (Lei 9.959, art. 8º) |
| Código de DARF 6015 | [S:SbWukEU87QE] (vídeo de 2022) | Código citado; **não verificado** — confira no Sicalc |
