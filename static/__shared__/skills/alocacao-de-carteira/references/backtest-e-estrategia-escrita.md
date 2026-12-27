# Backtest e estratégia escrita

Como testar uma alocação contra o passado para medir risco, e como registrar a política de
investimentos da família. Modelos de cálculo do curso descritos em palavras, para refazer em
qualquer planilha ou script; nenhum arquivo do curso entra aqui.

## Sumário

- [Para que serve o backtest](#para-que-serve-o-backtest)
- [Planilha de backtest: entradas e fórmulas](#planilha-de-backtest-entradas-e-formulas)
- [Como ler o resultado](#como-ler-o-resultado)
- [Limitações e cuidados](#limitacoes-e-cuidados)
- [Documento "Minha estratégia de investimentos"](#documento-minha-estrategia-de-investimentos)
- [Planilha de alocação de curto e médio prazo](#planilha-de-alocacao-de-curto-e-medio-prazo)
- [Onde guardar os dados da família](#onde-guardar-os-dados-da-familia)

## Para que serve o backtest

Simular como uma composição teria se comportado no passado, usando índices como proxy de cada
família, para **medir risco** (maior queda, volatilidade, comportamento nas crises) — **não para
prever retorno** [C:9.6] [C:Hangout 03]. Tratar o backtest como previsão, ou descartá-lo por
completo, são os dois erros [C:9.6] [C:Ramiro Responde 40].

## Planilha de backtest: entradas e fórmulas

[C:9.6] [C:Ramiro Responde 40]

**Entradas:** pesos de até duas carteiras simuladas (soma = 100%) em 15 linhas — prefixado até
1 ano e acima de 1 ano, inflação até 5 anos e acima de 5 anos, Tesouro Selic, 100% do CDI,
S&P 500 em reais, Ibovespa, índice próprio do curso, IFIX e cinco "outros ativos" livres. Série
de retornos mensais dos índices (no curso, 01/2006 a 2018). Para testar um CDB de 115% do CDI,
criar um "outro ativo" com a coluna do CDI × 1,15.

**Proxies:** IMA-S (Tesouro Selic), IRF-M 1 e 1+ (pré até e acima de 1 ano), IMA-B 5 e 5+
(IPCA+ até e acima de 5 anos), Ibovespa, S&P 500 em reais, IFIX.

**Fórmulas em palavras:**
- retorno do mês da carteira = Σ (peso × retorno do índice no mês). Pesos fixos ⇒ a simulação rebalanceia todo mês;
- retorno total = Π (1 + retorno mensal) − 1;
- retorno composto anual = (1 + retorno total)^(12 ÷ nº de meses) − 1;
- risco = desvio-padrão dos retornos mensais × √12;
- Sharpe = (composto da carteira − composto do CDI) ÷ risco;
- stress test = retorno médio anual − 3 × risco;
- maior queda = mínimo de (valor ÷ máximo anterior − 1), numa série que começa em R$ 1.000;
- meses positivos = meses com retorno > 0 ÷ total;
- retorno real = (1 + composto) ÷ (1 + IPCA composto) − 1;
- retorno líquido de IR e inflação = (1 + retorno anual × 0,85) ÷ (1 + IPCA) − 1 (IR médio de 15%).

**Saídas:** tabela CDI × carteira 1 × carteira 2 com retorno, retorno real, risco, Sharpe, maior
queda, stress test, melhor e pior mês, meses positivos e retorno líquido real por ano. O
retorno líquido real alimenta a taxa do cálculo de independência (skill independencia-financeira).

## Como ler o resultado

1. **Risco primeiro:** maior queda (pico ao vale), volatilidade anual, pior mês, % de meses positivos, stress test [C:9.6].
2. **Depois retorno:** composto, real e líquido de IR e inflação; Sharpe contra o CDI; comparação com a outra carteira.
3. **Confronto com a tolerância:** aguentaria uma queda **pior** que a maior histórica? Custos e emoções tornam a vida real pior que a simulação. Se não, aumentar as famílias menos voláteis e testar de novo [C:9.6] [C:Hangout 03].
4. **Critério de aprovação:** a carteira cumpre o papel se a maior queda real ficar dentro da tolerância declarada (nota de 0 a 10 da ficha) [C:9.6].

Resultados ilustrativos do curso (amostra curta): 2006-2018, maior queda ~16% na carteira 100%
RV × ~5% na conservadora; volatilidade ~10% a.a. × CDI ~1-2%; retorno real líquido de ~6-6,5% a.a.
no exemplo [C:9.6] [C:9.7].

## Limitações e cuidados

- **Janela curta e de um país** (2006-2018, um ciclo brasileiro). Refazer com séries até a data presente.
- **Rebalanceia todo mês sem custo nem emoção**, o que melhora o resultado; descontar corretagem, taxas e IR e supor queda futura pior.
- **Proxy da casa:** uma das proxies de ações é o índice do próprio autor; preferir índices de mercado (Ibovespa) — conflito de interesse declarado.
- **IR de 15% é simplificação:** vale para RF acima de 720 dias e ganho em ações; com dividendos sujeitos a retenção acima de certos valores, LCI/LCA novas tributadas a partir de 2027 e ETF de ações sem isenção, a alíquota efetiva depende da carteira (verificado em 2026-12-27 — reverificar via regras-financeiras-vigentes-br).
- **Inconsistências encontradas na planilha do curso:** a fórmula do stress test na aba de diagnóstico multiplica em vez de subtrair (diferente da aba de dados); alguns intervalos da carteira 2 começam numa coluna diferente da esperada. Conferir as fórmulas antes de confiar nos números da carteira 2.
- **Não cobriu mercado lateral de décadas** (Japão) — um limite do teste do modelo arrojado.
- Leitura de especialista: o mérito é usar o passado para medir risco, que é a leitura correta de um backtest.

## Documento "Minha estratégia de investimentos"

[C:9.6] [C:9.5] [C:Webinário]

Uma ou duas páginas, datado e assinado, com:
1. alocação ideal em % por família;
2. como escolher os ativos de cada família e quanta liquidez quer (exemplos do modelo do curso, de época e **não recomendação**: RF toda dentro do FGC com vencimento até 5 anos; ações só por ETF; os FIIs mais líquidos em partes iguais; ETF de S&P 500 até patrimônio grande, depois remessa);
3. o que chamou atenção no backtest (retorno real, queda em 2008, queda esperada com custos, compatibilidade com a tolerância);
4. regra de rebalanceamento (exemplo do modelo: revisão trimestral e rebalanceamento se alguma família desviar 20% ou mais da meta);
5. as duas únicas razões para mudar a alocação (necessidade de curto prazo; queda real de tolerância perto da independência).

É a principal defesa contra os vieses, segundo o curso. Ressalva: a regra reduz a exposição,
não elimina — a decisão de segui-la na crise também sofre viés [C:9.5].

## Planilha de alocação de curto e médio prazo

[C:9.3]

- **Entradas:** até 16 linhas com objetivo, valor-alvo, prazo (curto ou médio), família de RF (pós, pré, inflação) e valor a investir hoje.
- **Fórmulas:** total = Σ valores a investir hoje; peso da linha = valor ÷ total; valor da família = Σ linhas da família; peso da família = valor da família ÷ total das três.
- **Saída:** composição em R$ e % (exemplo da aula: 50% pós, 12,5% pré, 37,5% inflação).
- **Limite:** valor-alvo e prazo são informativos; a planilha não verifica se o objetivo de até 1 ano foi posto em pós-fixado — a regra 1-5-5+ fica com quem usa.

Ficha complementar de reserva e objetivos [C:9.1]: reserva ideal = despesa média × grau de 3 a
12 (dono: reserva-emergencia); tabela de objetivos auditada contra a escada de porquês.

## Onde guardar os dados da família

Pesos, saldos e o documento de estratégia contêm dados financeiros da família: pedir em tempo
de execução e guardar fora de qualquer repositório público (ex.: `~/financas/`, privado,
fora do git). Nunca gravar esses dados dentro da skill.
