# Comparação líquida, gross-up e tributação da renda fixa

Legenda: **(v. 2026-12-27)** = número volátil, verificado em 2026-12-27; reverificar via
`regras-financeiras-vigentes-br` antes de usar. Apuração mensal, DARF e declaração ficam em
`ir-investimentos-pf`; aqui só entra o imposto na medida em que muda a escolha do título.

## Sumário

1. Regra de ouro: mesma base líquida
2. Método — taxa líquida e taxa equivalente
3. Tributação que entra na conta
4. Tabelas de equivalência isento × tributado
5. Rodar o comparador (`scripts/comparador_renda_fixa.py`)
6. Ler a saída do comparador
7. O que o comparador não faz
8. Regras de decisão de comparação
9. Erros comuns de comparação

## 1. Regra de ouro: mesma base líquida

Só existe comparação quando todos os títulos foram levados à **taxa anual líquida**, no
**mesmo prazo** (tolerância de ±1 ano) e no **mesmo indexador**: pré com pré, IPCA+ com IPCA+,
CDI com CDI. Na conta entram IR, isenção e custódia [S:xjTvtxQAmiM] [S:1iRqQ8uSEJk]
[S:Axbt7uK6LGM]. O curso leva a régua até o fim: retorno líquido de IR, de **todas** as taxas e
da inflação, calculado por **divisão**, não por subtração [C:Hangout 03] [C:Hangout 07].

O Tesouro equivalente é o piso: se o privado não paga prêmio claro sobre ele já líquido, fique
com o Tesouro [S:1iRqQ8uSEJk] [S:iZQcONAnOts]. O AUVP estende o piso ao portfólio inteiro:
ação ou FII precisa prometer mais que o IPCA+ soberano para merecer espaço [A:EnRfg7tKHLQ].

## 2. Método — taxa líquida e taxa equivalente

Consolida [S:xjTvtxQAmiM] [S:1iRqQ8uSEJk] [S:3Z9m_b5NJUs] [S:gb01p_axVSs] [S:TLmowvoBFvI]
[S:Axbt7uK6LGM] [C:Hangout 07] [C:Hangout 10].

**Entrada:** duas ou mais ofertas de prazo parecido.

1. **Leve o indexador a taxa anual.**
   - % do CDI: o percentual incide sobre o CDI **diário**, não sobre o anual (110% de 10% a.a.
     dá ≈ 11,05% a.a.). O script faz isso certo; conta de cabeça "110% × 10%" erra para baixo.
   - CDI ≈ Selic − 0,10 p.p. (relação de mercado estável aproximada). Selic 13,75% e CDI
     13,65% a.a. (v. 2026-12-27).
   - IPCA+ ≈ (1 + IPCA projetado) × (1 + juro real) − 1. Use a projeção do Focus, não só o
     IPCA passado [S:Axbt7uK6LGM] [A:s1e_oknEsP0].
2. **Desconte o IR do prazo, só sobre o rendimento** (tabela regressiva, seção 3). Exemplo do
   curso: R$ 1.000 que viram R$ 1.100 em prazo curto pagam 22,5% sobre R$ 100; líquido
   R$ 1.077,50 [C:Hangout 10].
3. **Isentos e alíquota reduzida:** aplique a regra de safra (seção 3). O curso trata LCI/LCA
   como isentas sem ressalva; valia na gravação, hoje vale só para o estoque de 2026
   [C:Hangout 03].
4. **No Tesouro, subtraia a custódia B3** (0,20% a.a.; Tesouro Selic isento até R$ 10 mil —
   v. 2026-12-27) [S:gb01p_axVSs]. Se o agente de custódia cobrar taxa própria, subtraia
   também (o regulamento permite taxa pactuada livremente e informada antes; não há valor
   oficial; o "~0,5% a.a." do curso é número de época [C:Hangout 04]).
5. **Fundos:** a rentabilidade divulgada já vem líquida da taxa de administração. Não desconte
   de novo; compare o fundo DI com o Tesouro Selic direto [C:Hangout 13].
6. **Taxa equivalente (gross-up):** taxa do isento ÷ (1 − alíquota do tributado). É
   aproximação que superestima o equivalente em prazos longos e com juro alto; em prazos longos,
   compare valor final líquido em reais (o script faz).
7. **Converta para real por divisão:** (1 + líquida) ÷ (1 + inflação) − 1. Subtrair superestima
   o ganho com taxas altas [C:Hangout 07] [C:9.6]. Ilustração (v. 2026-12-27): CDI 13,65% com
   IR 15% → 11,60% líquido; com IPCA 4,82% → ≈ 6,45% real a.a.; com IR 22,5% → ≈ 5,5% real.
8. **Ajuste por risco e liquidez:** emissor pior paga mais; título sem liquidez paga mais;
   prazo mais longo sem prêmio sobre o curto não compensa [S:Axbt7uK6LGM] [S:iZQcONAnOts]. CDBs
   de prazos diferentes (125% do CDI em 5 anos × 120% em 3 anos) se decidem por risco e
   liquidez, não só pelo número [C:Bônus 9].

**Saída:** ranking por taxa líquida anual (nominal e real), ajustada a risco e liquidez.

## 3. Tributação que entra na conta

| Item | Regra | Status |
|---|---|---|
| Tabela regressiva (CDB, RDB, LC, Tesouro, debênture comum) | IRRF 22,5% até 180 dias; 20% de 181 a 360; 17,5% de 361 a 720; 15% acima de 720 — só sobre o rendimento, retido na fonte, sem DARF | Lei 11.033, art. 1º (v. 2026-12-27). O curso fala em 6/12/24 meses; a lei conta em **dias** |
| IOF regressivo | 1% ao dia sobre o resgate limitado ao rendimento, pela tabela: 96% no 1º dia, 3% no 29º, zero a partir do 30º | Decreto 6.306, art. 32 (v. 2026-12-27). Um vídeo cita 98% no 1º dia [S:FFKGBZc6G_A]: a tabela oficial diz 96% |
| LCI, LCA, CRI, CRA, LIG (e CDA, WA, CDCA, LH) emitidos **e** integralizados até 31/12/2026 | Isentos para PF, inclusive se revendidos no secundário | Lei 11.033, art. 3º; Lei 15.588/2026, art. 38 (v. 2026-12-27) |
| Os mesmos, emitidos **ou** integralizados a partir de 01/01/2027 | IRRF de **5%** sobre o rendimento | Lei 15.588/2026, art. 36 (v. 2026-12-27). Emitido em 2026 e integralizado em 2027 cai na regra nova |
| Debênture incentivada (infraestrutura, Lei 12.431) | Alíquota 0% para PF; benefício limitado a emissões até 31/12/2030 | (v. 2026-12-27). Lei 15.588 não a altera |
| LCD (Letra de Crédito do Desenvolvimento) | Alíquota 0% para PF residente; vencimento mínimo 12 meses | Lei 14.937/2024 (v. 2026-12-27) |
| Poupança | Isenta para PF | Lei 8.981, art. 68 (v. 2026-12-27) |
| Fundos abertos de renda fixa | Come-cotas em maio e novembro: 15% (longo prazo) ou 20% (curto prazo), complemento regressivo no resgate | Lei 14.754/2023 (v. 2026-12-27) |
| ETF de renda fixa | IRRF 25% (prazo médio da carteira até 180 dias), 20% (181 a 720), 15% (acima de 720) | Lei 13.043, art. 2º (v. 2026-12-27) |
| Imposto mínimo de alta renda (IRPFM) | Renda total acima de R$ 600 mil/ano; até 10% a partir de R$ 1,2 mi; LCI, LCA, LIG, LCD, CRI, CRA, poupança fora da base; IR retido em CDB/Tesouro abate | Lei 15.270/2025; 1ª apuração na declaração de 2027 (v. 2026-12-27) |

Contexto histórico útil para ler fontes antigas: a MP 1.303/2025 (5% em LCI/LCA desde 2026)
**caducou** em 08/10/2025; vídeos que falam em "5% a partir de 2026" [A:6JK77rbLwHc] são
anteriores à Lei 15.588. A regra vigente é a de 2027.

Efeito para FII e Fiagro: a partir de 2027 o **fundo** sofre IRRF definitivo de 5% sobre o que
recebe desses papéis novos; a distribuição ao cotista PF continua isenta nas condições da lei.
Detalhe em `fiis-fundos-imobiliarios`.

## 4. Tabelas de equivalência isento × tributado

Equivalência em % do CDI de CDB, calculada pelo comparador (CDI 13,65% a.a., v. 2026-12-27;
LCI/LCA a 90% do CDI) [S:gb01p_axVSs]:

| LCI/LCA a 90% do CDI | 180 d | 360 d | 720 d | 730 d | 1080 d |
|---|---|---|---|---|---|
| Estoque 2026 (isento) | 115,2% | 111,0% | 106,7% | 103,9% | 103,1% |
| Safra 2027 (5%) | 109,6% | 105,8% | 102,0% | 99,4% | 98,8% |

Leitura: com a regra de 2027, a LCI de 90% do CDI acima de 2 anos fica abaixo de um CDB de 100%
do CDI. O gross-up simples (taxa ÷ (1 − alíquota)) superestima o equivalente em 2 a 3 p.p. em
prazos acima de 2 anos; use-o só como ordem de grandeza e decida pelo script. O risco de emissor,
a liquidez e a carência também pesam. Em prazo curto a isenção pesa mais, porque o CDB paga 22,5%
[S:tKMe-Fa_fcg] [S:xkBj0dGy92E].

## 5. Rodar o comparador

Script: `python3 scripts/comparador_renda_fixa.py` (stdlib; testes:
`python3 -m unittest discover -s scripts -p 'test_*.py'` a partir da pasta da skill).

Formato de cada oferta: `--oferta "nome;tipo;taxa;prazo_dias;tributacao"`, repetível.

- `tipo`: `cdi` (taxa = % do CDI, ex.: 110), `pre` (taxa = % a.a.), `ipca` (taxa = juro real
  % a.a. sobre o IPCA). Vírgula ou ponto decimal.
- `prazo_dias`: dias **corridos** até o vencimento (ou até o resgate previsto).
- `tributacao`: `regressiva` (tabela da seção 3 pelo prazo), `isento`, ou `aliquota:<pct>`
  (ex.: `aliquota:5` para LCI/LCA/CRI/CRA de 2027 em diante).
- `--cdi-anual-pct`: projeção do CDI, obrigatória se houver oferta `cdi`; também habilita a
  coluna "equivale a X% do CDI bruto".
- `--ipca-anual-pct`: projeção do IPCA, obrigatória se houver oferta `ipca`.
- `--valor` (padrão 1000), `--custodia-anual-pct` (aplicada a **todas** as ofertas da
  execução), `--json`.

Exemplo (taxas ilustrativas, não ofertas reais):

```bash
python3 scripts/comparador_renda_fixa.py --cdi-anual-pct 13.65 --ipca-anual-pct 4.5 \
  --valor 10000 \
  --oferta "CDB banco medio;cdi;105;1080;regressiva" \
  --oferta "LCI nova 2027;cdi;90;1080;aliquota:5" \
  --oferta "Pre;pre;13.2;1080;regressiva" \
  --oferta "IPCA+;ipca;7;1080;regressiva"
```

Tesouro em execução separada, porque a custódia vale para todas as ofertas:

```bash
python3 scripts/comparador_renda_fixa.py --cdi-anual-pct 13.65 --custodia-anual-pct 0.2 \
  --oferta "Tesouro Selic;cdi;100;1080;regressiva"
```

Para o Tesouro Selic, `cdi;100` com o CDI é aproximação conservadora (o título rende Selic,
~0,10 p.p. acima do CDI, mais ágio/deságio). Para precisão, rode com `--cdi-anual-pct` igual à
Selic projetada. A isenção de custódia até R$ 10 mil do Tesouro Selic não é modelada: para
saldos menores, rode sem `--custodia-anual-pct`.

**Dados a pedir ao usuário:** para cada oferta, emissor, indexador, taxa, data de vencimento (ou
data provável de uso), liquidez/carência, data de emissão e de integralização (para saber se é
isenta ou 5%), valor; a projeção de CDI e IPCA que ele aceita (ofereça Focus, ou a taxa atual
como cenário "juros parados", e rode também um cenário alternativo).

## 6. Ler a saída do comparador

- **Ranking por taxa líquida anual**, não por valor final: prazos diferentes só se comparam
  anualizados. Valor final líquido só compara ofertas de **mesmo** prazo.
- `bruta` e `líquida`: taxas anuais efetivas, nominais. Para real, divida por (1 + IPCA)
  (seção 2, passo 7) — o script não deflaciona.
- **"equivale a X% do CDI bruto"**: quanto um título tributado pela tabela regressiva, no mesmo
  prazo, precisaria pagar em % do CDI para empatar com o líquido dessa oferta. É o número para
  responder "essa LCI vale um CDB de quanto?". Para ofertas `ipca` e `pre`, o equivalente
  depende das projeções informadas: mude a projeção e o ranking pode virar.
- **ALERTA de prazo < 30 dias**: o IOF regressivo não é modelado; o líquido real será menor.
- Código de saída 2 com mensagem em stderr: entrada inválida (ex.: "110" digitado como "1,10",
  projeção ausente). Corrija e rode de novo; não interprete saída parcial.

Depois do número, aplique o filtro qualitativo: emissor (FGC por conglomerado ou triagem de
crédito), liquidez, risco de mercado do pré e do IPCA+, e a função do dinheiro. Ganhar 0,3 p.p.
com risco ou iliquidez maior não paga o risco [S:9uuwH4YUEZg].

## 7. O que o comparador não faz

- Não modela marcação a mercado: assume carregar até o vencimento.
- Não modela cupons semestrais (IR a cada cupom e reinvestimento): títulos com juros
  semestrais ficam superestimados na acumulação.
- Não modela IOF, come-cotas de fundos, taxa de administração, nem a isenção de custódia do
  Tesouro Selic até R$ 10 mil.
- Não deflaciona nem ajusta por risco de crédito; não verifica FGC.
- Não sabe qual título é isento: a regra de safra (2026 × 2027) é escolha do usuário em
  `tributacao`.

## 8. Regras de decisão de comparação

- Se a LCI/LCA paga menos de 100% do CDI, então calcule o equivalente antes de descartar, porque
  a isenção pode vencer um CDB acima de 100% [S:xjTvtxQAmiM] [S:3Z9m_b5NJUs].
- Se a LCI/LCA/CRI/CRA for emitida **ou** integralizada a partir de 01/01/2027, então refaça a
  conta com 5%, porque a vantagem cai (tabela da seção 4).
- Se o CDB paga menos que o Tesouro Selic, então não invista: o banco só intermedia título
  público e fica com o spread [S:7OROKjIO4fY] [S:dlkqTvoUBLs]. Em banco grande o CDB pode
  render menos que a poupança [C:Hangout 02].
- Se o prefixado menos a inflação esperada dá juro real baixo, então prefira IPCA+
  [S:Axbt7uK6LGM] [S:iZQcONAnOts].
- Se um título mais longo paga o mesmo que um mais curto, então fique com o curto: falta prêmio
  de prazo [S:Axbt7uK6LGM].
- Se o crédito privado paga o mesmo que LCI ou Tesouro, então não compensa o risco
  [S:tKMe-Fa_fcg] [S:gb01p_axVSs].
- Se a renda anual total passa de R$ 600 mil (v. 2026-12-27), então refaça a comparação isento ×
  tributado com contador: o IR retido em CDB e Tesouro vira crédito contra o imposto mínimo, e
  "isento é sempre melhor" pode se inverter [S:pSIieqthQ2Q]. Encaminhe a `ir-investimentos-pf`.
- Se o casal investe a renda conjunta no CPF de um só, então isso tende a ser coerente com
  declaração conjunta; com declarações separadas, confirme com contador [C:Hangout 03]. O FGC é
  por CPF: concentrar num titular reduz a cobertura. Ressalva: a titularidade também tem efeito
  patrimonial e sucessório. Em separação de bens, ou em união estável sem contrato, o titular é o
  dono formal. Na morte do titular, CDB e Tesouro ficam bloqueados até o inventário ou o alvará
  judicial. Mantenha parte da reserva no CPF de cada cônjuge e encaminhe regime de bens e
  sucessão a advogado (`protecao-familiar-seguros`).
- Se há desconto relevante à vista (ex.: 5%), então resgatar para pagar à vista geralmente
  compensa, desde que o dinheiro não seja da reserva [C:Hangout 02].

## 9. Erros comuns de comparação

- Achar que o IR incide sobre o valor aplicado: incide só sobre o rendimento, já retido, sem
  DARF [S:7OROKjIO4fY] [S:xkBj0dGy92E] [C:Hangout 03].
- Escolher pela taxa bruta ou pelo maior % do CDI [S:2d8RUQPeDKg] [S:pVyWAtaWd88].
- Calcular retorno real subtraindo a inflação [C:Hangout 07].
- Medir sucesso pelo CDI e projetar com a taxa nominal de hoje [A:cHgp-HpuNg8] [S:TLmowvoBFvI].
  Se o CDI rende 10% e a inflação 12%, a família empobreceu.
- Descontar de novo a taxa de administração de rentabilidade de fundo que já é líquida
  [C:Hangout 13].
- Achar que Renda+ e Educa+ são isentos de IR: não são [S:h5989CjSktw].
- Tratar toda LCI/LCA como isenta depois de 2026.
