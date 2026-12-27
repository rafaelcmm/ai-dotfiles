# Criptoativos: IR, declaração e reporte

Referência de profundidade da skill `ir-investimentos-pf`. Status **PARCIAL** na base verificada em 2026-12-27 — **reverificar via `regras-financeiras-vigentes-br`** antes de afirmar qualquer número. Se cripto entra na carteira, tamanho e custódia ficam em `investimento-exterior-etf`; promessas de retorno e pirâmides em `golpes-e-ofertas-suspeitas`.

## Sumário
- O que vale
- Método: apurar cripto no mês e no ano
- Regras de decisão
- Erros comuns e correções às fontes

## O que vale

| Situação | Regra | Norma | Status |
|---|---|---|---|
| Cripto custodiado ou negociado **no Brasil** (exchange brasileira) | Ganho isento quando o total de **vendas no mês** é de até R$ 35 mil; acima disso, ganho de capital pela tabela progressiva de ganho de capital (15% a 22,5%, citada pela imprensa) com DARF mensal | Lei 9.250, art. 22, II; IN SRF 84/2001 | Isenção CONFIRMADA para o Brasil; alíquotas **NÃO CONFIRMADAS** |
| Cripto em exchange **estrangeira** | Aplicação no exterior: 15% no ajuste anual, **sem isenção** | Lei 14.754, art. 3º, § 1º, I; P&R 2026, pergunta 653 | CONFIRMADO (corrige as sínteses, que estendiam a isenção) |
| Autocustódia (carteira própria) | Enquadramento não lido | — | **NÃO VERIFICADO** |
| ETF de cripto na B3 | Regra de ETF de renda variável: 15% no mês, sem isenção | Lei 11.033 | CONFIRMADO para ETF de renda variável |
| DeCripto (IN RFB 2.291/2025) | Obrigação de reporte (alinhada ao padrão da OCDE), desde 01/07/2026; não cria imposto | P&R 2026 | CONFIRMADO; revogação da IN 1.888 **NÃO CONFIRMADA** |
| MP 1.303 (17,5% e fim da isenção) | Caducou em 08/10/2025 | — | Não vigente |

## Método: apurar cripto no mês e no ano

1. **Separe por onde o ativo está**: exchange brasileira, exchange estrangeira, autocustódia, ETF na B3. Cada caixa tem regra própria.
2. **Brasil, todo mês**: some as vendas (inclusive troca de uma cripto por outra, que é alienação na prática da Receita — **não verificado**). Até R$ 35 mil, ganho isento; acima, ganho de capital com DARF. Confira alíquota e código no P&R e no Sicalc.
3. **Exterior, uma vez por ano**: some ganhos realizados no ano, abata perdas, 15% no ajuste (`exterior-lei-14754.md`).
4. **Declaração anual**: cripto em Bens e Direitos pelo **custo de aquisição**, com a quantidade e onde está custodiado.
5. **Reporte**: confira na IN 2.291 se a família tem obrigação própria de informar operações (quem usa exchange estrangeira ou opera entre pessoas costuma ter; o limite não foi lido nesta base).
6. **Herança**: registre onde estão as chaves e como os herdeiros acessariam; sem isso o bem declarado é irrecuperável.

## Regras de decisão

- **Se** a cripto está numa exchange estrangeira, **então** não use a isenção de R$ 35 mil, **porque** ela vale só para custódia ou negociação no Brasil.
- **Se** vende mais de R$ 35 mil no mês numa exchange brasileira, **então** o ganho do mês inteiro é tributável e há DARF.
- **Se** usa autocustódia, staking, DeFi ou recebe cripto como pagamento, **então** encaminhe a contador, **porque** o enquadramento não foi verificado e as operações não são triviais.
- **Se** a corretora oferece "isenção garantida", **então** desconfie e confira a regra pela localização do ativo.

## Erros comuns e correções às fontes

| Afirmação | Fonte | Situação em 2026-12-27 |
|---|---|---|
| Isenção de R$ 35 mil para toda cripto | sínteses e imprensa | **Corrigido**: só Brasil; exterior paga 15% anual sem isenção |
| DeCripto cria imposto | boato | Só reporte |
| "Cripto protege contra o Estado" | [S:l-nYjy8uc94] | Segue tributada e reportada; acrescenta risco de custódia |
| Cripto é investimento de carteira | — | O curso a trata como especulação fora da carteira [C:Hangout 04]; zero é posição defensável |
