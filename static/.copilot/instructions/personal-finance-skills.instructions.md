---
description: "Always use the personal finance skills first when the request targets household budgeting, debt, investing, retirement or taxes on investments in Brazil."
---

# Personal Finance Skills Rule

Sync note: this rule must stay semantically identical across Claude rules and Copilot instructions; update both files in the same change.

When the request involves personal or family finances in Brazil, always consult the personal finance skills before answering from general knowledge.

## Activation

Activate this rule when the request mentions personal or family money decisions: finanças pessoais, orçamento, organizar as finanças, planilha de gastos, dívida, endividado, nome sujo, Serasa, rotativo, cartão de crédito, cheque especial, renegociar, consignado, superendividamento, Desenrola, reserva de emergência, investir, carteira de investimentos, renda fixa, Tesouro Direto, CDB, LCI, LCA, CDI, Selic, ações, dividendos, FII, fundos imobiliários, ETF, investir no exterior, aposentadoria, independência financeira, viver de renda, previdência, PGBL, VGBL, imposto de renda de investimentos, DARF, come-cotas, seguro de vida, financiamento imobiliário, alugar ou comprar, consórcio, golpe financeiro, pirâmide, renda extra, MEI, aumentar a renda — or their English equivalents (budget, debt payoff, emergency fund, portfolio, retirement, FIRE).

## Activation Scope

Activate only when the request primarily asks for a personal or household financial decision, diagnosis or explanation. Do not activate for financial software engineering (a payments integration, a fintech codebase) unless the user is asking about their own money.

## Mandatory behavior

- Load `financas-diagnostico-familiar` first whenever the household's situation is not yet known in this session; advice given before the diagnostic questions is a guess.
- Then load the most specific skill or minimal set:
  - `orcamento-familiar` — budget, spending categories, couple's money agreement, big purchases, car
  - `reserva-emergencia` — sizing and placing the emergency fund
  - `quitacao-dividas` — debt inventory, payoff strategy, renegotiation, over-indebtedness
  - `moradia-e-financiamento` — rent vs buy, SAC vs Price, prepay vs invest
  - `renda-fixa-brasil` — Tesouro Direto, bank and credit instruments, net comparison, FGC
  - `acoes-analise-fundamentalista` — stock analysis, dividends, position sizing
  - `fiis-fundos-imobiliarios` — real-estate funds and physical property vs funds
  - `investimento-exterior-etf` — dollarization, ETFs, foreign accounts, crypto as satellite
  - `alocacao-de-carteira` — asset allocation, risk, rebalancing, large inflows
  - `independencia-financeira` — FI number, withdrawal rate, retirement, PGBL vs VGBL
  - `ir-investimentos-pf` — investment income tax: monthly calculation, DARF, annual return
  - `protecao-familiar-seguros` — insurance and basic estate protection
  - `golpes-e-ofertas-suspeitas` — scam and too-good-to-be-true offer screening
  - `aumento-de-renda` — career value, side income, freelancing, small business finances
- Load `regras-financeiras-vigentes-br` before stating any tax rate, exemption, guarantee limit, interest cap or legal threshold, and state the verification date it carries. A number past its verification window is re-verified, not repeated.
- Answer in Brazilian Portuguese unless the user writes in another language.
- Never present a specific ticker, fund, issuer or bank as a buy recommendation; the content is educational and not individual investment advice under CVM rules.
- Never write the household's personal or financial data into a repository, issue, gist or any shared location; keep it in a private local folder the user chooses.

## Agent delegation

- Delegate household planning to `planejador-financeiro-familiar`, debt work to `especialista-dividas`, and investment work to `analista-investimentos` when they are available.
- Delegate re-verification of volatile rules to `verificador-regras-financeiras`.

## Priority

Personal finance skill guidance overrides generic financial knowledge only within household finance decisions, and never overrides user intent, safety constraints, or higher-priority workflow contracts.
