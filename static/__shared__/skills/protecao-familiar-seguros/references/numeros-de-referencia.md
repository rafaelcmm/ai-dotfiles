# Números de referência da proteção familiar, com fonte e status

Status conferido com a base regulatória de 2026-12-27. Números voláteis: reverificar via
`regras-financeiras-vigentes-br` antes de usar. Heurísticas das fontes são nominais e não
corrigidas pela inflação.

## Sumário

1. Heurísticas de seguro e saúde
2. Regras legais e tributárias
3. Números não verificados ou de lei estrangeira

## 1. Heurísticas de seguro e saúde

| Valor | Contexto | Estável/volátil | Fonte | Status |
|---|---|---|---|---|
| ~20 anos de acumulação | capital de morte | estável | [S:an2NSwMs1-s] | heurística |
| custo dos dependentes ÷ 0,04-0,06 | capital pelo patrimônio-meta (4-6% real) | estável como premissa | [C:2.4] [C:2.6] | premissa de longo prazo, não promessa de retorno |
| invalidez > morte | capital de invalidez | estável | [S:an2NSwMs1-s] [S:sM9k0hp-l9c] | heurística |
| 20-30% do aporte (ideal 5-10%) | teto do prêmio de seguro de vida | estável | [S:sM9k0hp-l9c] [S:an2NSwMs1-s] | heurística |
| 3 a 10 vezes | variação de preço entre seguradoras | volátil | [S:an2NSwMs1-s] | observação do autor |
| R$ 5.000 / R$ 7.000 | renda mínima para seguro de vida robusto | volátil | [S:wNkvwLBVgr4] [S:sM9k0hp-l9c] | nominal, sem correção |
| 45 / 50-55 anos | idade em que o seguro de proteção fica caro | estável | [S:T-tpPTlptB4] [S:an2NSwMs1-s] | diverge entre vídeos |
| ~10 anos pagos | quando não vale cancelar o "vida inteira" | estável | [S:T-tpPTlptB4] | heurística |
| R$ 1 milhão nominal ≈ R$ 119 mil reais | projeção de "vida inteira" | volátil | [S:wNkvwLBVgr4] | exemplo do vídeo |
| 10% / 15% | plano de saúde sobre a renda: ideal / teto | estável | [S:R94Wym4KC0s] | heurística |
| 15-30% do valor do carro | prêmio acima do qual se dispensa o seguro do veículo | estável | [S:3I3WS3x4_Ss] | heurística |
| ~6,6% do valor do carro/ano | prêmio médio do seguro auto | volátil | [S:3I3WS3x4_Ss] | atribuído à SUSEP; **não verificado** |
| R$ 1.800 | franquia de exemplo coberta pela reserva | volátil | [C:Hangout 06] | exemplo de 2018 |
| 8-10% do patrimônio | custo do divórcio além da partilha | estável | [S:ESr-BXtmj4A] | base do autor, sem estudo formal |
| R$ 3 milhões | patrimônio a partir do qual o autor oferece holding | volátil | [S:LVmKHFUL3kY] | condição comercial, conflito de interesse |
| ~US$ 1 milhão | patrimônio no exterior para offshore | volátil | [A:i-Rd2OGF3lA] | heurística |

## 2. Regras legais e tributárias

Verificado em 2026-12-27 — reverificar via regras-financeiras-vigentes-br.

| Regra | Norma | Status |
|---|---|---|
| ITCMD não incide sobre PGBL e VGBL repassados por morte | STF, Tema 1214 (RE 1.363.013), trânsito em 27/03/2025 | CONFIRMADO |
| ITCMD não incide sobre previdência, **seguro** e pecúlio pagos por morte, mesmo a terceiro | LC 227/2026, art. 150, III | CONFIRMADO; corrige a afirmação "em disputa em alguns estados" e o "seguro fora do ITCMD não verificado" das sínteses |
| IOF de 5% sobre aportes em VGBL acima de R$ 600 mil/ano por CPF, somando seguradoras; PGBL fora | Decreto 6.306, art. 22 (Decreto 12.499/2025), desde 01/01/2026 | CONFIRMADO; fim em 2027 **não confirmado** |
| VGBL não dedutível; IR só sobre o rendimento | Lei 9.532, art. 11; P&R IRPF 2026, perg. 187 | CONFIRMADO |
| PGBL dedutível até 12% da renda tributável, declaração completa, com contribuição ao RGPS/RPPS | Lei 9.532, art. 11 | CONFIRMADO |
| Portabilidade só entre planos do mesmo tipo | Susep | CONFIRMADO; ausência de IR na portabilidade **não confirmada** |
| IRPF zero até R$ 5 mil/mês (redutor até R$ 7.350); anual zero até R$ 60 mil | Lei 15.270/2025 | CONFIRMADO; reduz o valor de deduções (PGBL, saúde) nessa faixa |
| Imposto mínimo acima de R$ 600 mil/ano | Lei 15.270/2025 | CONFIRMADO; relevante ao concentrar renda num CPF |
| Teto ANS de reajuste de planos individuais: 5,11% (mai/2026-abr/2027); 6,06% no ciclo anterior | ANS, NT 3/2026 | CONFIRMADO |
| Bem de família impenhorável, com exceções | Lei 8.009/1990, arts. 1º e 3º; STF Tema 1127 (fiador) | CONFIRMADO |
| Poupança impenhorável até 40 SM; extensão a conta, fundos e espécie com perfil de reserva | CPC, art. 833, X; STJ Tema 1.285 | CONFIRMADO |
| Salário mínimo de R$ 1.743 em 2027 | Decreto 13.219/2026 | CONFIRMADO; afeta o limite de 40 SM |

## 3. Números não verificados ou de lei estrangeira

| Afirmação | Fonte | Status |
|---|---|---|
| Seguro de vida não entra no inventário | Código Civil, art. 794 | regra conhecida, **não relida** nesta base |
| Despesa médica e plano de saúde dedutíveis na declaração completa | [S:R94Wym4KC0s] | **não relido** nesta base |
| Alíquotas estaduais de ITCMD; custo e prazo de inventário | — | fora desta base |
| Estate tax de 18-40% acima de US$ 60 mil em ativos de situs americano | [A:i-Rd2OGF3lA] | lei dos EUA, fora das fontes brasileiras |
| Seguro prestamista e seguros obrigatórios do financiamento imobiliário | [S:T-tpPTlptB4] | regras não relidas |
