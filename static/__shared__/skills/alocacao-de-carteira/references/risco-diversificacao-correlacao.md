# Risco, diversificação e correlação

O que é risco para uma família, por que diversificar funciona, e como auditar correlação
explícita e oculta. Números históricos não garantem o futuro.

## Sumário

- [Que risco importa](#que-risco-importa)
- [Os quatro riscos do curso](#os-quatro-riscos-do-curso)
- [Assimetria de perda](#assimetria-de-perda)
- [Por que diversificar funciona](#por-que-diversificar-funciona)
- [Auditoria de correlação, inclusive a oculta](#auditoria-de-correlacao-inclusive-a-oculta)
- [Risco × horizonte: dados históricos](#risco--horizonte-dados-historicos)
- [Ressalvas](#ressalvas)

## Que risco importa

- O risco que importa é **ficar sem dinheiro ou perder para a inflação**, não a oscilação. Curto prazo: RF é mais segura. Décadas: ações boas e diversificadas reduzem o risco de perder poder de compra (estudos com dezenas de países) [S:pVyWAtaWd88]. Risco também é não saber o que se comprou [S:ts4QXrnyp0Q].
- **Conservador ≠ seguro.** Tudo em RF de um país, um banco ou uma moeda cria riscos (limite do FGC, soberano, câmbio) que a etiqueta esconde [S:tkI2XrbWL8E] [S:pVyWAtaWd88]. Facilidade de uso (caixinha, saldo em conta) não é segurança. RF oscila: pré e IPCA+ marcados a mercado caem antes do vencimento; emissor privado pode dar calote [C:9.2] [C:9.4].
- **A carteira precisa sobreviver a qualquer cenário, não acertar o próximo** (All Weather): atravessar inflação, recessão e euforia, evitar risco de ruína e aceitar render menos que concentradas na euforia [A:wTLgvDi-ObA] [A:VLNfJTaQxgk] [A:emlfexgBMvQ]. Nem a média do Boletim Focus acerta com constância; apostar em eventos (eleição, reforma, câmbio) é a forma mais comum de perder [C:Hangout 05] [C:Hangout 04] [C:Hangout 12].
- **Liquidez antes de retorno.** Crises juntam perda de emprego e queda dos ativos; sem colchão, vende-se no fundo [S:ts4QXrnyp0Q] [S:Gtg1fjeVczY] [A:7Jrmzp0EgRw].
- **Risco de ruína:** perda que tira do jogo de forma irreversível (alavancagem, concentração extrema) [A:VLNfJTaQxgk] [A:2vN-kJuYDFw].

## Os quatro riscos do curso

[C:9.4]

| Risco | O que é | Como reduzir |
|---|---|---|
| Mercado | Queda de preço | Diversificar entre classes; horizonte compatível |
| Inflação | Perder poder de compra | Ativos reais, IPCA+, RV no longo prazo |
| Crédito | Calote do emissor | Título público elimina; FGC e vários emissores reduzem |
| Liquidez | Não conseguir vender quando precisa, ou só com desconto | Casar prazo; nada com carência para dinheiro que pode ser necessário antes [C:Hangout 10] |

Título público é o ativo de menor risco de crédito em reais, mas "nunca terá calote" é
afirmação forte [C:9.4] [C:Hangout 10]; risco soberano extremo é o que a diversificação
internacional dos canais cobre [S:tkI2XrbWL8E].

## Assimetria de perda

Alta necessária = 1 ÷ (1 − queda) − 1 [C:9.1] [C:Hangout 12].

| Queda | Alta para voltar |
|---|---|
| −10% | +11,1% |
| −20% | +25% |
| −50% | +100% |
| −90% | ×10 |

Por isso gere "olhando para baixo": primeiro proteger, depois multiplicar; promessa de
enriquecimento rápido é alerta [C:9.1]. Mesma lógica do risco de ruína da AUVP.

## Por que diversificar funciona

- **Protege contra os próprios erros, e só com correlação baixa.** Número de ativos não mede diversificação: dez ações de bancos, seguradoras e elétricas são uma posição só [S:51LGO_sCly8] [S:eFKFvw2Tqc4].
- **Gráfico atribuído a Dalio** ("santo graal"): com 10-15 fontes descorrelacionadas, a chance de perder num ano cai de ~38% (ρ = 0,6) para ~11% (ρ = 0) [S:wPq7lsr95EM] [S:ThEUp083SzY].
- **Volatilidade da mistura < média ponderada.** Ibovespa ~29% a.a.; 50% Ibovespa + 50% S&P 500 em reais ~19%, contra ~24% esperado pela média (1996-2017) [C:9.4].
- **Risco não sistemático × sistemático.** O de empresa ou setor cai com diversificação dentro da classe; o sistemático (2008) só se reduz combinando classes [C:9.4]. Estudo atribuído a Greenblatt: risco não sistemático −46% com 2 ações, −72% com 4, −81% com 8, −93% com 16, −96% com 32 [C:9.4]; ordem de grandeza de Fisher e Lorie (20-30 ações eliminam quase todo o diversificável) [S:51LGO_sCly8].
- **Duas dimensões:** entre classes e dentro de cada classe; fazer só uma é erro [C:Webinário] [C:9.4].
- **KISS em vez de Markowitz.** Correlações mudam com a janela (1, 5, 10 anos); a carteira "ótima" pelo passado não se sustenta. Preferir alocação simples, ≥ 3 classes, fixa e seguida [C:9.4] [C:9.3]. Contraponto: a teoria continua útil como intuição, e o backtest do curso é aplicação simplificada dela.
- Buffett citado fora de contexto: ele próprio mantém carteira diversificada; para grandes investidores, "concentrado" é 50-100 empresas [C:9.4] [S:ZkXD6oVjRK4] [S:88QEmi6tEgI].

## Auditoria de correlação, inclusive a oculta

[S:ThEUp083SzY] [S:eFKFvw2Tqc4] [S:wPq7lsr95EM] [S:51LGO_sCly8] [S:4jwggQa8Zl0] [S:KXYyVnaBaT0] [C:9.4] [C:Hangout 05]

1. **Olhe a carteira inteira.** Tudo verde ou vermelho no mesmo dia = correlação excessiva.
2. **Laços ocultos:** controladora e controlada (banco e sua seguradora; elétrica sócia de transmissora); FII cujo inquilino ou administradora já está na carteira; ETF e as ações dentro dele (dupla exposição) [S:GSkkaOEeZ3g]; emprego no mesmo setor dos ativos [S:W8plUats8Y0]; bancos do mesmo conglomerado dividindo um limite do FGC.
3. **Setor, país e moeda.** Muitas ações BR são uma cesta só; compare com a moeda em que a família gasta (centro de custo) [A:wTLgvDi-ObA]. Limite prático por setor: 25-30%, contando empresas dependentes entre si como o mesmo risco [S:oaQelRdTnXs].
4. **Corrija:** corte duplicações, use ETF do setor em vez de todos os bancos, acrescente classes pouco correlacionadas (dólar, RF, ouro, exterior).
5. **Limite da ferramenta:** em crises de liquidez quase tudo cai junto [S:eFKFvw2Tqc4] [S:wPq7lsr95EM]; o pós-fixado praticamente não cai de preço (o Tesouro Selic pode ter oscilação pequena por deságio).
6. **Não otimize pela correlação passada.** Objetivo: classes com correlação neutra ou negativa no conjunto. Escala do curso: negativa −1 a −0,3; neutra −0,3 a +0,3; positiva +0,3 a +1 [C:9.4].

## Risco × horizonte: dados históricos

| Dado | Fonte |
|---|---|
| Ibovespa 1996-2018: ~20% das janelas de 5 anos com perda, nenhuma de 10; maior queda 51,6% (2008); num hangout, "quase 60%" — use o maior para testar tolerância | [C:9.4] [C:Hangout 10] |
| Ibovespa: ~60% dos meses positivos; pior mês −39%, melhor +24% | [C:9.4] |
| S&P 500 negativo em 26% das janelas de 1 ano, 5% das de 10, nenhuma das de 20 (EUA; não transpor ao Ibovespa) | [S:pVyWAtaWd88] |
| Chance de resultado real negativo nos EUA: 39,3% em 1 mês → 0,1% em 20 anos | [S:cPps32s3Q9E] |
| Risco de esgotar sacando 4%: 100% caixa 38,9%; 60/40 16,9%; 100% ações (1/3 doméstico, 2/3 global) 7% (39 países, 1890-2023) | [S:pVyWAtaWd88] |
| Nikkei ~29 anos abaixo do pico de 1989; Japão levou mais de 20 para recuperar | [S:taOatDjO5Nk] [S:2hg1wcQ23dE] [A:emlfexgBMvQ] |
| Ações americanas 6,6% a.a. real desde 1802 (Siegel; viés de sobrevivência) | [S:rJ1Njsa2GrA] [S:h3KqvzbSKNo] |
| No Brasil, CDI 16,5% × Ibovespa 14,0% a.a. em 1995-2020 | [S:8nVguFCnPNg] [S:YJPOVoUuzWA] |
| Real desvalorizou ~32,5% num ano citado; Brasil é ~1-2% do mercado mundial | [S:51LGO_sCly8] [S:tkI2XrbWL8E] |

## Ressalvas

- Os estudos de "100% ações é mais seguro" valem para décadas, ações **globais** diversificadas e disciplina perfeita; não para ações escolhidas ao acaso nem para quem pode precisar vender na crise [S:pVyWAtaWd88] [S:Gtg1fjeVczY]. Tensão antiga × recente do autor: o argumento recente é de horizonte e diversificação global; o antigo, de comportamento e liquidez. Combine: ações globais no longo prazo, com reserva e RF para os prazos curtos.
- Gráfico de índice de 200 anos tem viés de sobrevivência e ignora o fator humano [S:Gtg1fjeVczY] [S:E6-ts41Kh0A].
- Prêmio de risco não é garantia; o argumento "nada supera ações no longo prazo" vale para economias com juro real normal [S:KOph_ddbnhg] [S:ZStvq45hgjY].
- 22 anos de um único país (dados do curso) não são garantia.
