# Tesouro Direto por objetivo

Legenda: **(v. 2026-12-27)** = número volátil, verificado em 2026-12-27; reverificar via
`regras-financeiras-vigentes-br`. Marcação a mercado em detalhe:
`marcacao-a-mercado.md` (aberta pelo índice do SKILL.md; aqui só a regra de uso).

## Sumário

1. Os títulos e o que cada um entrega
2. Método — qual título para qual objetivo
3. Método — escolha do vencimento e diferimento do IR
4. Método — Renda+ e Educa+ para metas de vida
5. Método — renda para quem vive do patrimônio (provisionamento e escada de cupons)
6. Operação: custódia, liquidez, horários, mínimos
7. Regras de decisão do Tesouro
8. Erros comuns
9. Ressalvas

## 1. Os títulos e o que cada um entrega

| Título | Indexador | Oscila? | Uso típico |
|---|---|---|---|
| Tesouro Selic (LFT) | Selic, com ágio/deságio travado na compra | Quase nada | Reserva, dinheiro sem data, munição de rebalanceamento |
| Tesouro Reserva (novo em 2026) | 100% da Selic; colocado e resgatado ao par | Sem marcação a mercado | Reserva de liquidez imediata |
| Prefixado (LTN) | Taxa nominal fixa; paga R$ 1.000 no vencimento | Sim | Valor nominal conhecido numa data |
| Prefixado com juros semestrais (NTN-F) | Taxa fixa + cupom semestral | Sim | Fluxo nominal (fase de renda) |
| IPCA+ (NTN-B Principal) | IPCA + juro real; valor nominal corrigido pelo IPCA desde a criação, por isso custa mais de R$ 1.000 | Sim, muito nos longos | Poder de compra no longo prazo |
| IPCA+ com juros semestrais (NTN-B) | IPCA + juro real + cupom | Sim | Renda real periódica |
| Renda+ | IPCA + juro real; converte em 240 parcelas mensais corrigidas | Sim (curva própria) | Aposentadoria complementar sem gestão |
| Educa+ | IPCA + juro real; 60 parcelas mensais a partir de 15 de janeiro do ano escolhido | Sim | Faculdade dos filhos |
| IGPM+ com juros semestrais | IGP-M + juro real | Sim | Só estoque/resgate; pouco relevante para PF nova |

Vencimentos com preço no dataset oficial em 23/12/2026 (não distingue o que está à venda;
v. 2026-12-27): Selic 2027, 2028, 2029, 2031; Prefixado 2027–2032; Prefixado com juros
2027–2037; IPCA+ 2029–2050; IPCA+ com juros 2030–2060; IGPM+ 2031; Educa+ 2030–2048; Renda+
2049–2084. A NTN-B 2026 já venceu (15/08/2026).

**Tesouro Reserva** — confirmado (Decreto 12.814/2026, art. 5º; v. 2026-12-27): lançado em
11/05/2026, opera 24x7, aplicação mínima R$ 1, limite de R$ 500 mil por mês, sem marcação a
mercado, inicialmente só pelo app do BB via Pix. **Não confirmado** em fonte primária: isenção
de custódia até R$ 10 mil, regras de IR/IOF e vencimento ("~10 anos" citado em vídeo
[S:FFKGBZc6G_A] não foi confirmado). Segundo o canal, ele tira utilidade do Tesouro Selic como
reserva, mas a regra de não ter 100% num lugar continua [S:FFKGBZc6G_A].

**Rol "Tesouro Selic único com prazo até 6 anos"** em 2026: não confirmado; o dataset mostra
quatro vencimentos de Selic com preço.

## 2. Método — qual título para qual objetivo

Consolida [S:FFKGBZc6G_A] [S:JsEbJreftV4] [S:iZQcONAnOts] [S:FCE2XAG06rU].

**Entrada:** objetivo com valor e data (ou "a qualquer momento").

1. **Liquidez a qualquer momento** (reserva, oportunidade, enquanto aprende): Tesouro Selic ou
   Tesouro Reserva; alternativa bancária: CDB de liquidez diária de bom emissor.
2. **Valor nominal conhecido numa data** (casamento, entrada, contrato): Prefixado com
   vencimento perto da data, levado até o fim. O curso aceita, no mesmo caso, CDBs de bancos
   médios com vencimento perto da data, dentro do FGC (ex.: R$ 40 mil para casamento em 1,5
   ano) [C:Hangout 04].
3. **Poder de compra no longo prazo** (casa, independência): IPCA+ **sem** juros semestrais,
   vencimento alinhado ao objetivo, horizonte de uma ou duas décadas.
4. **Renda periódica de quem já vive de renda:** IPCA+ com juros semestrais, o provisionamento
   (seção 5) ou a carteira rentista (`independencia-financeira`).
5. **Aposentadoria de quem não quer gerir carteira:** Renda+. **Faculdade:** Educa+ (seção 4).

**Saída:** família de título e vencimento. Se o dinheiro pode ser preciso antes do vencimento,
volte ao passo 1. Com três ou mais objetivos simultâneos, distribua primeiro por prazo
(`prazo-risco-e-funcao.md` (pelo índice do SKILL.md)) e use este método para escolher o papel de cada linha.

Para prazos abaixo de ~5 anos, o CDI com liquidez costuma ser melhor que o IPCA+ longo, que
pode estar negativo na marcação quando for preciso resgatar [A:IdTttKoVQj0].

## 3. Método — escolha do vencimento e diferimento do IR

Consolida [S:afL8cMpcI30] [S:NInSiDEi_Y4] [S:JsEbJreftV4] [S:FCE2XAG06rU] [C:9.2] [C:Bônus 9].

1. **Pós-fixado:** vencimento **igual ou posterior** ao horizonte real, para evitar vencimento
   intermediário, IR antecipado e reaplicação forçada. Entre dois Tesouros Selic, prefira o
   mais longo: o deságio contratado vale até o vencimento e o IR fica adiado [S:OtPhGWqS0t4]
   [S:umeZqmTh0c8].
2. **Prefixado e IPCA+:** vencimento que **não passe** da data do objetivo, para não precisar
   vender a mercado [C:9.2] [C:Bônus 9]. Conciliação: vencimento o mais perto possível da data,
   com pós-fixado cobrindo a folga.
3. Fique mais de 720 dias para pagar 15% em vez de até 22,5%; mais de 30 dias para zerar o IOF
   [C:Hangout 10].
4. **Na acumulação, descarte títulos com cupom semestral:** cada cupom paga IR, com alíquota
   alta nos primeiros, e corta os juros compostos. CRI e CRA isentos com cupom não têm esse
   custo fiscal, mas exigem reinvestir o cupom [S:hDxAmLFGIn8].

**Saída:** um título por objetivo, sem rolagem desnecessária. Ordem de grandeza: R$ 10 mil por 5
anos, curto + reaplicação × longo, dá R$ 16.911 × R$ 17.105 [S:NInSiDEi_Y4]. Princípio: o
imposto adiado rende para você [S:afL8cMpcI30] [S:NInSiDEi_Y4] [S:JsEbJreftV4].

## 4. Método — Renda+ e Educa+ para metas de vida

Consolida [S:5PBRui9AHR0] [S:2Px_ej8BRlI] [S:h5989CjSktw] [S:FCE2XAG06rU] [S:FFKGBZc6G_A]
[S:Wd8166gz4Bk].

**Entrada:** idade atual, idade-alvo e renda desejada **em reais de hoje**.

1. **Renda+:** escolha o ano de conversão pela aposentadoria. Paga 240 parcelas mensais
   corrigidas pelo IPCA. Não substitui o INSS.
2. **Educa+:** ano = atual + anos até a entrada na faculdade. Paga 60 parcelas mensais a partir
   de 15 de janeiro. Um plano por filho; considere entrada atrasada [S:h5989CjSktw].
3. **Simule** no simulador do Tesouro; se ele não der o aporte, use juros compostos com a taxa
   real ofertada [S:FCE2XAG06rU] ou o script de `independencia-financeira`.
4. **Aporte inicial menor que o total** quando o título é de um familiar: deixe uma parcela paga
   pela própria pessoa, para que entenda e participe [S:2Px_ej8BRlI].
5. **Planeje o depois** das 240 parcelas (longevidade) e não venda antes: há marcação a mercado
   e a curva difere da do IPCA+ comum.

**Custódia** (v. 2026-12-27): 0% se levado ao vencimento; no resgate antecipado ou na fase de
renda, 0% até 4 salários mínimos (Educa+) ou 6 (Renda+) e 0,10% sobre o excedente. Salário
mínimo R$ 1.621 em 2026 e R$ 1.743 a partir de 01/01/2027.

**Saída:** título, aporte mensal e plano pós-fluxo. **Critério de exclusão:** quem já monta
carteira diversificada pode obter mais em IPCA+ comum ou crédito privado [S:5PBRui9AHR0]
[S:h5989CjSktw]. O curso não trata esses títulos (são posteriores à gravação).

Ressalvas: Educa+ desalinha se a entrada atrasar, não cobre moradia em outra cidade, e família
sem sobra mensal não consegue usá-lo [S:h5989CjSktw]. Renda+ paga só 20 anos; quem vive mais
precisa de outra fonte [S:5PBRui9AHR0].

## 5. Método — renda para quem vive do patrimônio

**Provisionamento anual** [S:G4ddGHcKjFI]. **Entrada:** família que vive do patrimônio.

1. Custo real pelo extrato, por categoria, não de memória.
2. Margens: custo mensal + 10%, × 12, + outros 10% = orçamento anual.
3. Teste de sustentabilidade: o patrimônio, a juro real conservador, cobre o gasto com folga?
   Se não, corte gasto antes de seguir. O cálculo do patrimônio-meta fica em
   `independencia-financeira`.
4. Provisão: aplique o orçamento do ano em renda fixa curta (LCI/LCA, CDBs) em tranches com
   vencimentos escalonados; o consumo do mês fica no Tesouro Selic.
5. Todo dividendo, cupom e resgate completa primeiro a provisão; só o excedente é reinvestido.
6. Repita todo ano; o primeiro é o mais pesado.

**Variante escada de cupons:** IPCA+ com juros semestrais de datas diferentes para receber em
até seis meses do ano. Paga IR a cada cupom, e o próprio canal prefere a provisão
[S:FCE2XAG06rU] [S:G4ddGHcKjFI]. O curso usa a mesma escada dentro da carteira rentista [C:9.7].
Escada de vencimentos (gastar o rendimento, reaplicar o principal) é a versão AUVP
[A:k6TxWN4LuRc].

**Calendário de cupons** (desenho do título; v. 2026-12-27): as datas contam seis meses
retroativamente ao vencimento. NTN-B que vence em 15/05 paga em maio e novembro; em 15/08, em
fevereiro e agosto. NTN-F vence em 01/01 e paga em janeiro e julho. "Ano ímpar/par" é padrão
observado, não norma.

**Quando preferir:** provisionamento quando a renda depende quase toda de renda fixa ou a família
quer caixa previsível no ano (cupons pagam IR, dividendos não têm data). Carteira rentista
quando há patrimônio diversificado. Combinam: a carteira gera fluxo, a provisão amortece a
irregularidade. Se a família depende quase só de renda fixa, prefira títulos sem cupom e a
provisão, pelo custo fiscal dos cupons.

## 6. Operação: custódia, liquidez, horários, mínimos

- **Custódia B3:** 0,20% a.a. sobre o valor, pro rata diária desde D+1; cobrada na venda, no
  vencimento ou no cupom. Tesouro Selic isento até R$ 10 mil por CPF (cobra sobre o excedente).
  (v. 2026-12-27). O curso cita 0,3% [C:Hangout 07]: **desatualizado**.
- **Taxa do agente:** o regulamento permite taxa do agente de custódia, pactuada livremente e
  informada antes. Compare instituições; banco que cobra taxa extra encarece o título
  [C:Hangout 04].
- **Recompra:** o Tesouro garante recompra diária de todos os títulos. Resgate em D+0 para pedido
  antes das 13h em dia útil; depois, D+1 (v. 2026-12-27).
- **Janela:** das 9h30 de um dia às 5h do outro; pedidos entre 18h e 5h, ou em fim de semana e
  feriado, usam preço de abertura do dia útil seguinte. **24x7 confirmado só para o Tesouro
  Reserva.** Greves já pararam o sistema por 2 dias [S:AT1CSLrcL_I].
- **Mínimo:** desde 18/11/2024 não há valor mínimo (respeita-se o fator de divisibilidade);
  limite de R$ 2 milhões por mês (v. 2026-12-27). O "mínimo de R$ 30" e as "dezenas de reais"
  do curso [C:Hangout 12] estão **desatualizados**; o FAQ da B3 ainda mostra o mínimo antigo.
- **Aportes:** título negociado todo dia aceita novos aportes no mesmo papel, ao preço do dia;
  CDB não (cada aporte é um título novo) [C:Hangout 12].
- **Ágio e deságio no Tesouro Selic:** ágio = rende um pouco menos que a Selic; deságio = Selic
  mais um prêmio; travado até o vencimento [S:NInSiDEi_Y4] [S:afL8cMpcI30]. O "Selic + 0,01%"
  do curso é dado de 2019 [C:9.2].

## 7. Regras de decisão do Tesouro

- Se o dinheiro pode ser preciso a qualquer momento, então pós-fixado líquido (Selic, Reserva),
  porque prefixado e IPCA+ podem estar abaixo da curva no dia da necessidade [S:FFKGBZc6G_A]
  [S:iZQcONAnOts] [C:9.1].
- Se a reserva está no Tesouro Selic, então lembre que o resgate tradicional só ocorre em dia
  útil; mantenha parte em banco com agência e o mínimo em espécie [S:NInSiDEi_Y4]
  [S:tB5U_PCRCXk]. Desenho completo em `reserva-emergencia`.
- Se há dinheiro parado em casa, em conta corrente ou no caixa da corretora, então leve-o ao
  Tesouro Selic ou outro pós líquido enquanto a estratégia é definida [C:Hangout 10]
  [C:Hangout 04].
- Se o objetivo é de longo prazo e acumulação, então IPCA+ sem cupom; com cupom, só na fase de
  renda.
- Se a compra for por banco, então confira a taxa do agente antes [C:Hangout 04].

## 8. Erros comuns

- Comprar Tesouro Selic curto para dinheiro de anos e rolar CDBs curtos em sequência
  [S:afL8cMpcI30] [S:NInSiDEi_Y4].
- Usar IPCA+ ou Prefixado como reserva e vender no vermelho em pânico [S:AT1CSLrcL_I]
  [S:_PnvwMvYnNU] [C:9.2].
- Comprar títulos com cupom na acumulação.
- Achar que Renda+ e Educa+ são isentos de IR [S:h5989CjSktw].
- Pagar taxa extra de banco sem comparar [C:Hangout 04].

## 9. Ressalvas

- **Idoso ou horizonte curto:** IPCA+ longo e Renda+ com conversão distante podem não caber;
  pode-se tolerar consumir parte do rendimento nominal [S:TLmowvoBFvI]; perto de 70 anos a
  prioridade é renda fixa [S:kKGz83TpyE4]; a pessoa precisa entender o produto [S:2Px_ej8BRlI].
- **Risco soberano:** o calote nominal em reais é muito improvável, mas o risco soberano aparece
  como inflação, mudança de regra e tributação; o confisco da poupança é precedente citado
  [S:gb01p_axVSs]. Ver `divergencias-e-posicoes.md` (pelo índice do SKILL.md).
- **ETF de Tesouro Selic** é veículo alternativo com regra própria (IRRF 25/20/15 pelo prazo
  médio, taxa de administração, oscilação de bolsa); a defesa dele como "superior ao título
  direto" vem de canal com conflito de interesse declarado [S:FFKGBZc6G_A].
