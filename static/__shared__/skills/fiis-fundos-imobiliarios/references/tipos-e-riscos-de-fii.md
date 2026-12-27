# Tipos de FII e mapa de riscos

Referência de profundidade da skill `fiis-fundos-imobiliarios`. Fontes: [S:id] Investidor Sardinha, [A:id] AUVP, [C:aula] curso Mestres do Capitalismo (aulas de 2018–2019). Números voláteis: verificado em 2026-12-27 — reverificar via `regras-financeiras-vigentes-br`. Conteúdo educacional; os tickers das fontes não aparecem aqui como indicação.

## Sumário
- [O que é um FII](#o-que-é-um-fii)
- [Tipos de fundo](#tipos-de-fundo)
- [Segmentos de tijolo](#segmentos-de-tijolo)
- [Mapa de riscos](#mapa-de-riscos)
- [O que a diversificação resolve e o que não resolve](#o-que-a-diversificação-resolve-e-o-que-não-resolve)
- [FII x REIT](#fii-x-reit)
- [Glossário](#glossário)

## O que é um FII

- Condomínio fechado, com CNPJ próprio, que capta dinheiro para comprar, desenvolver ou administrar imóveis ou títulos imobiliários. Na prática funciona como uma "empresa dona de imóveis" com tratamento fiscal de fundo [S:IpgxIu-neuI] [S:zTg5DfSlTf8].
- O curso o descreve como algo parecido com uma ação cujo lastro são imóveis: cota de valor baixo, negociada em bolsa, e o cotista não lida com inquilino [C:9.2] [C:Hangout 13].
- Obrigação de distribuir 95% do lucro semestral: regra conhecida de mercado citada em [S:zTg5DfSlTf8] [S:5hb2q3vb2Bk], **não verificada** na base regulatória de 2026-12-27. Use como descrição do funcionamento, não como fato normativo.
- Consequência prática da distribuição quase integral: o fundo retém pouco caixa para modernizar os imóveis. Parte do rendimento recebido compensa um desgaste real do patrimônio (ver `renda-passiva-e-capital-alvo.md`).
- FII não tem cobertura do FGC. O FGC cobre depósitos e algumas letras bancárias, não cotas de fundos [C:9.2].

## Tipos de fundo

| Tipo | O que o fundo tem | Risco dominante | Para quem |
|---|---|---|---|
| **Tijolo** | imóveis físicos alugados | imobiliário: vacância, inquilino, localização, revisional | ponto de partida do iniciante [S:IpgxIu-neuI] |
| **Papel** | CRIs e outros títulos de dívida imobiliária, indexados a CDI ou IPCA | crédito: o devedor paga ou não; a garantia (alienação fiduciária de imóvel, cessão de recebíveis, fundo de reserva) só protege se for executável e suficiente frente à dívida | só quem sabe analisar crédito [S:IpgxIu-neuI] [S:ZVJdrLZadS4] |
| **Híbrido** | mistura de imóveis e títulos | os dois, na proporção da carteira | analisar cada parte pelo seu risco |
| **Desenvolvimento** | imóveis em construção ou incorporação | execução da obra, venda ou locação futura; renda irregular | fatia pequena, para quem lê o projeto |
| **FOF (fundo de fundos)** | cotas de outros FIIs | taxa em duas camadas; risco dos fundos investidos | conferir a soma das taxas e a carteira; evitar FOF que compra FOF [S:CwlWitwDloQ] [S:6J8bHlauoSw] [S:5hb2q3vb2Bk] |

Regra rápida de classificação: se o fundo tem zero imóveis, é papel ou FOF [S:IpgxIu-neuI].

**Tijolo e papel são riscos diferentes com o mesmo invólucro.** Comparar o rendimento dos dois como se fossem equivalentes é a origem de muitas perdas [S:IpgxIu-neuI] [S:CwlWitwDloQ] [S:9HJOc-3bA-U]. Antes de comprar papel, responda: "quem me deve, com qual garantia, e o que acontece se não pagar?". Sem resposta, fique no tijolo [S:IpgxIu-neuI] [S:bHh-t34vJGQ].

**Papel e juros.** Fundos de papel indexados a CDI têm a renda cortada quando os juros caem. Quem planeja aposentadoria com o yield de papel de um ciclo de Selic alta superestima a renda futura [S:bHh-t34vJGQ] [S:9HJOc-3bA-U].

**Papel e a Lei 15.588/2026.** A partir de 01/01/2027, o que o fundo recebe de LCI, CRI, LCA, CRA e LIG emitidos ou integralizados desde essa data sofre IRRF definitivo de 5% dentro do fundo; a distribuição ao cotista PF continua isenta (verificado em 2026-12-27 — reverificar via `regras-financeiras-vigentes-br`). Projeções de yield de papel baseadas no histórico superestimam a renda futura. Detalhes em `tributacao-de-fii.md`.

## Segmentos de tijolo

- Mais estáveis, segundo o canal: logística (galpões), shoppings e lajes corporativas [S:IpgxIu-neuI].
- Evitados pelo canal para iniciante: hospital, residencial ("living"), cemitério [S:IpgxIu-neuI].
- O curso, ao contrário, lista hospitais e universidades entre os segmentos que diversificam a classe, junto com lajes, galpões, shoppings e agências [C:9.4] [C:Hangout 13].
- Leitura de especialista: o ponto comum é não concentrar. Segmentos de contrato atípico e inquilino único (hospital, universidade) só valem como fatia pequena e depois de ler o contrato. Para quem não lê contrato, prevalece a cautela do canal.
- Shoppings pararam de distribuir em 2020: o segmento mais "estável" também falha em crise sistêmica [S:9HJOc-3bA-U].
- Compare rendimentos só entre pares do mesmo segmento. Hotel contra hospital, ou papel contra tijolo, é comparação sem sentido [S:CwlWitwDloQ].

## Mapa de riscos

| Risco | Como aparece | Como medir ou mitigar | Fontes |
|---|---|---|---|
| **Vacância física** | área vaga | taxa atual; acima de 5% pede investigação | [S:IpgxIu-neuI] |
| **Vacância financeira** | receita potencial perdida (inclui carência e desconto) | relatório gerencial; pode divergir da física | [S:ZVJdrLZadS4] |
| **Revisional** | o inquilino pede na Justiça a redução do aluguel | fatos relevantes; derruba o rendimento sem mudar a vacância | [C:9.7] |
| **Mono-inquilino / mono-ativo** | um único evento zera a renda; realugar demora | eliminatório, ou no máximo posição pequena; inquilino já frágil = fora | [S:IpgxIu-neuI] [S:EX2Bjz0ihQ8] |
| **Concentração regional** | vacância e inadimplência costumam ser regionais | dispersão geográfica dos imóveis | [C:Hangout 13] |
| **Alavancagem** | dívida do fundo, inclusive com imóvel em garantia | descartar fundos com 15% ou mais | [S:IpgxIu-neuI] |
| **Crédito (papel)** | calote ou renegociação de CRI | devedores, garantias, pulverização, gestor | [S:IpgxIu-neuI] |
| **Juros / mercado** | Selic sobe e a cota cai, porque a renda fixa compete | aceitar a oscilação; horizonte de 5 anos ou mais | [S:bHh-t34vJGQ] [S:t3M9BNK_t1M] [C:9.4] |
| **Inflação** | aluguel reajustado por índice protege "mais ou menos" | não tratar FII como hedge perfeito | [C:9.4] |
| **Liquidez** | fundo pouco negociado só vende com desconto, sobretudo em crise | filtro de liquidez diária; posição pequena frente ao volume | [C:9.4] |
| **Devolução de capital** | DY alto vindo de amortização, venda de ativo ou encerramento | não tratar como renda | [S:t3M9BNK_t1M] |
| **Perda da isenção** | fundo abaixo do mínimo de cotistas, ou cotista acima dos limites | ver condições em `tributacao-de-fii.md` | base 1.5 |
| **Taxas** | administração acima de 2% a.a.; performance sem retorno que a pague; cascata em FOF | ler regulamento e lâmina | [S:CwlWitwDloQ] [C:Hangout 13] |
| **Mudança regulatória** | IRRF de 5% sobre CRI/LCI novos dentro do fundo | revisar projeções de papel a partir de 2027 | Lei 15.588 |

**Alavancagem: use a posição recente.** Um vídeo antigo do canal dizia que FII não pode dar imóvel em garantia [S:2j3QywsgrZU]; o recente descarta fundos com 15% ou mais de alavancagem [S:IpgxIu-neuI]. FIIs se endividam na prática, e a dívida tem de ser medida.

**"A renda não cai quando a cota cai"** [S:59ZPGMxO-vE] é falso em crises de vacância ou de crédito (shoppings em 2020, defaults de CRI), quando cota e renda caem juntas.

**O imóvel não descola do patrimônio como uma empresa.** Por isso o P/VP de FII tem teto prático perto de 1 e ágio alto quase nunca se justifica. P/VP muito baixo também não basta: pode ser vacância crônica ou risco que o mercado já precifica [S:ZVJdrLZadS4] [S:CwlWitwDloQ] [S:4acYUukebPQ].

## O que a diversificação resolve e o que não resolve

- Elimina o risco **não sistemático**: um fundo, um inquilino, uma região [C:9.4] [C:Hangout 13].
- Não elimina o **sistemático**: juros, crise geral, recessão. Esse fica qualquer que seja o número de fundos [C:9.4].
- Um único imóvel grande alugado (galpão, salão de eventos, chácara) é a forma mais concentrada de renda imobiliária [C:Hangout 06].
- Documentário recomendado pelo curso para fixar o risco de emissor único: "Os Mais Espertos da Sala" (Enron) [C:9.4]. O raciocínio é o mesmo do FII mono-inquilino.

## FII x REIT

O REIT é o equivalente americano; a decisão de dolarizar pertence a `investimento-exterior-etf`. Para comparar com FII:
- REIT pode se alavancar dando os imóveis em garantia; não é ativo ultraconservador [S:2j3QywsgrZU].
- A maioria paga por trimestre e exige remessa; o fluxo não casa com despesas mensais [S:2j3QywsgrZU].
- A AUVP põe REITs amplos no núcleo de ETFs [A:vcjJMyDfri4]. Para o conservador, prevalece a advertência do canal: um ETF amplo dilui o risco de cada REIT, não o de juros nem o da alavancagem do setor.

## Glossário

- **DY (dividend yield):** rendimentos de 12 meses ÷ cotação. Use sempre o médio de 12 meses, nunca o do mês [S:4acYUukebPQ].
- **DY sustentável:** rendimento que se repete no histórico sem consumir patrimônio [S:t3M9BNK_t1M].
- **P/VP:** cotação ÷ valor patrimonial por cota.
- **Vacância física x financeira:** área vaga x receita potencial perdida [S:ZVJdrLZadS4].
- **Revisional:** ação do inquilino para reduzir o aluguel [C:9.7].
- **Mono-inquilino / mono-ativo:** fundo com um só locatário ou um só imóvel.
- **CRI:** Certificado de Recebíveis Imobiliários, título de dívida lastreado em créditos imobiliários; principal ativo do FII de papel.
- **FOF:** fundo que compra cotas de outros FIIs.
- **IFIX:** índice de fundos imobiliários da B3; o curso o usa como substituto da classe no backtest [C:9.6].
- **Efeito bola de neve:** ponto em que os rendimentos do mês compram uma cota nova sem aporte [S:bHh-t34vJGQ].
- **Risco sistemático x não sistemático:** o que atinge a classe inteira x o que atinge um ativo [C:9.4].
- **Os quatro riscos do curso:** mercado, inflação, crédito e liquidez. FIIs de tijolo têm sobretudo risco de mercado e, nos pouco negociados, de liquidez; FIIs de papel somam o risco de crédito dos CRIs [C:9.4].
- **Indivisibilidade e risco de localização:** imóvel único não se aluga nem se vende em pedaços, e pode perder valor com a vizinhança [S:h6Hy6-6If_c] [S:A_r1f5YV3Ik].
- **Carnê-leão:** recolhimento mensal do IR sobre aluguel recebido de pessoa física (ver `imovel-fisico-vs-fii.md`).
