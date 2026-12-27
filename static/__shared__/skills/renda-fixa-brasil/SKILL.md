---
name: renda-fixa-brasil
description: >-
  Renda fixa para pessoa física no Brasil: Tesouro Direto, CDB, LCI, LCA, CRI, CRA,
  debêntures, poupança e fundos DI. Use quando alguém diz "onde deixo esse dinheiro", "CDB
  ou Tesouro?", "CDB x LCI", "LCI 90% do CDI vale a pena?", "quanto rende líquido", "CDB a
  130% do CDI é seguro?", "meu Tesouro IPCA está negativo", "o FGC cobre?", ou cita
  gross-up, marcação a mercado, crédito privado. Não cobre tamanho da reserva
  (reserva-emergencia), alocação (alocacao-de-carteira), apuração de IR
  (ir-investimentos-pf) nem golpes (golpes-e-ofertas-suspeitas).
---

# Renda fixa no Brasil para a família

Renda fixa é empréstimo com regras definidas na contratação, não rendimento garantido: perde-se
dinheiro vendendo antes do vencimento (marcação a mercado) ou por calote do emissor. Esta skill
leva a família da pergunta "onde deixo esse dinheiro?" a uma escolha de título comparada na mesma
base líquida, com emissor e liquidez checados.

**REQUIRED BACKGROUND:** `regras-financeiras-vigentes-br` — toda alíquota, isenção, limite do FGC,
custódia e taxa de mercado desta skill foi verificada em 2026-12-27 e precisa ser reverificada lá
antes de ser dita ao usuário como vigente.

## Quando usar

- Escolher entre Tesouro, CDB, LCI/LCA, crédito privado, poupança ou fundo para um objetivo.
- Comparar ofertas pelo rendimento líquido; calcular a taxa equivalente de um isento.
- Decidir o que fazer com um título prefixado ou IPCA+ que está no vermelho ou muito no azul.
- Checar se um banco, uma taxa "fora da curva" ou uma oferta de plataforma é aceitável.
- Dimensionar aplicações bancárias dentro do FGC; reagir à liquidação de um banco.
- Diagnosticar custo de fundo DI, previdência como produto de renda fixa, Tesouro via banco, COE.

Se a situação geral da família (dívidas, reserva, objetivos) ainda não é conhecida nesta sessão,
comece por `financas-diagnostico-familiar`.

## Princípios centrais

1. **O risco é de quem emitiu, não de onde se comprou.** Corretora é custodiante; saldo parado e
   CDB do mesmo banco são o mesmo risco.
2. **Só existe comparação na mesma base líquida:** mesma taxa anual, prazo e indexador, depois de
   IR, isenção, custódia e taxas; real por divisão, não por subtração.
3. **O Tesouro equivalente é o piso.** Privado sem prêmio claro sobre ele, já líquido, não entra.
4. **A função e o prazo do dinheiro escolhem o título.** Liquidez → pós-fixado; valor nominal numa
   data → prefixado até o vencimento; poder de compra longo → IPCA+ sem cupom; renda → fluxo.
5. **O FGC cobre valor, não prazo nem rentabilidade.** Taxa muito acima dos pares apoiada em "tem
   FGC" é alerta.
6. **Oscilar não é perder:** prefixado e IPCA+ entregam a taxa contratada no vencimento; a perda
   só se realiza na venda.
7. **Imposto adiado rende para a família:** vencimento único e longo bate rolagem e cupons na
   acumulação.
8. **A meta é ganho real, não bater o CDI.**
9. **Quem distribui é remunerado:** pergunte sempre como o intermediário ganha.

## Procedimento canônico

1. **Pré-requisitos.** Há dívida que custa mais que o rendimento líquido da renda fixa (≈ CDI
   após IR — v. 2026-12-27)? Quitar vem antes, exceto a reserva mínima (`quitacao-dividas`). A reserva existe? Se não, o primeiro dinheiro vai para ela, em
   pós-fixado líquido (`reserva-emergencia`).
2. **Função e prazo de cada dinheiro.** Liste objetivos com valor e data. Até 12 meses: só
   pós-fixado com liquidez diária. De 1 a 5 anos: renda fixa com vencimento casado com a data,
   sem renda variável. Mais de 5 anos: decisão de alocação (`alocacao-de-carteira`).
3. **Família de título.** Pela função: Tesouro Selic/Reserva ou CDB de liquidez diária de bom
   emissor; Prefixado ou CDB que vença na data; IPCA+ sem cupom; Renda+ ou Educa+ para
   aposentadoria simples ou faculdade.
4. **Vencimento.** Pós-fixado: igual ou posterior ao horizonte. Prefixado e IPCA+: não depois da
   data do objetivo. Mais de 720 dias reduz o IR a 15%; menos de 30 dias paga IOF. Sem cupom na
   acumulação.
5. **Comparação líquida.** Rode o comparador (abaixo) com as ofertas reais e duas projeções de
   CDI/IPCA. Aplique a safra fiscal de LCI/LCA/CRI/CRA (isento só se emitido **e** integralizado
   até 31/12/2026; 5% depois — verificado em 2026-12-27, reverificar via
   regras-financeiras-vigentes-br).
6. **Emissor.** Banco: mapa CPF × conglomerado × valor no vencimento dentro de R$ 250 mil, teto
   global de R$ 1 milhão em 4 anos (verificado em 2026-12-27 — reverificar via
   regras-financeiras-vigentes-br); acima de ~110%–120% do CDI, triagem do banco. Sem FGC:
   triagem de crédito privado completa ou não entra.
7. **Custo e intermediário.** Taxa de fundo, taxa do agente do Tesouro, rebate, COE.
8. **Registrar a decisão** (título, motivo, data de revisão) em pasta privada da família, fora de
   repositório.

## Regras de decisão mais importantes

- Se o dinheiro pode ser preciso a qualquer momento, então pós-fixado líquido; nunca prefixado,
  IPCA+ ou título com carência.
- Se o CDB paga menos que o Tesouro Selic, então fique com o Tesouro.
- Se a LCI/LCA paga menos de 100% do CDI, então rode o comparador antes de descartar ou aceitar.
  Com CDI de 13,65% (v. 2026-12-27), LCI a 90% do CDI por ~3 anos equivale a ~103% de CDB se for
  estoque 2026 (isenta) e a ~99% se for safra 2027 (5%): a nova perde para um CDB de 100% do CDI.
- Se o valor no vencimento passa de R$ 250 mil no mesmo conglomerado, então divida entre grupos e
  CPFs; conta conjunta divide o limite.
- Se a taxa está muito acima dos pares, então descubra onde o banco aplica para pagá-la; conte com
  ~2 meses de dinheiro parado numa liquidação (caso Master: 18/11/2025 → 17/01/2026).
- Se o crédito privado paga o mesmo que LCI ou Tesouro, então não compensa; prêmio de 0,3 p.p. não
  paga o risco; emissor fechado ou desconhecido não entra.
- Se o título prefixado/IPCA+ está abaixo da curva e o dinheiro não é necessário, então carregue
  até o vencimento; se está bem acima e desequilibrou a carteira, venda só o excesso sobre o
  peso-alvo.
- Se a decisão depende de prever juros, eleição ou câmbio, então não a tome fora da estratégia
  escrita.
- Se a oferta promete taxa muito acima do mercado (P2P, "2% ao mês"), então nomeie a fonte do
  risco e confira o registro na CVM; sem resposta, não entra (`golpes-e-ofertas-suspeitas`).
- Se o fundo pós-fixado cobra mais de ~1% a.a., então compare com o Tesouro Selic direto.
- Se a renda anual passa de R$ 600 mil (verificado em 2026-12-27 — reverificar via
  regras-financeiras-vigentes-br), então refaça isento × tributado com contador por causa do
  imposto mínimo.

## Perguntas antes de aconselhar

Faça estas antes de sugerir qualquer título; a lista completa está em
[references/perguntas-de-diagnostico.md](references/perguntas-de-diagnostico.md).

1. Para que é o dinheiro, quando será usado, e o valor é nominal ou em poder de compra?
2. Há dívida cara em aberto? A reserva existe, quanto cobre e onde está?
3. A renda é estável ou variável?
4. Que títulos já existem: emissor, conglomerado, valor no vencimento, liquidez, carência, data de
   emissão e de integralização (LCI/LCA/CRI/CRA)?
5. Algum CPF passa do limite do FGC num grupo, ou do teto global? Já houve uso do FGC em 4 anos?
6. Há títulos no vermelho que talvez precisem ser vendidos antes do vencimento?
7. Há crédito privado, plataforma de alta taxa, COE ou fundo caro? Como o assessor é pago?
8. A renda anual passa do limite do imposto mínimo? Faz declaração completa?

## Comparador de ofertas

Rode quando houver duas ou mais ofertas a comparar, ou para responder "essa LCI vale um CDB de
quanto?":

```bash
python3 scripts/comparador_renda_fixa.py --cdi-anual-pct <CDI projetado> --ipca-anual-pct <IPCA> \
  --valor <R$> --oferta "nome;tipo;taxa;prazo_dias;tributacao" [--oferta ...] [--json]
```

- `tipo`: `cdi` (taxa em % do CDI, ex.: 110), `pre` (% a.a.), `ipca` (juro real % a.a.).
- `tributacao`: `regressiva`, `isento` (LCI/LCA/CRI/CRA safra 2026, debênture incentivada, LCD,
  poupança) ou `aliquota:5` (safra 2027).
- Tesouro em execução separada com `--custodia-anual-pct 0.2`, porque a custódia vale para todas
  as ofertas da execução.

**Peça ao usuário:** para cada oferta, emissor, indexador, taxa, vencimento ou data de uso,
liquidez, datas de emissão e integralização e valor; e qual projeção de CDI e IPCA aceita (rode
dois cenários). **Leia a saída:** ranking pela taxa líquida anual (não pelo valor final, salvo
prazos iguais); "equivale a X% do CDI bruto" é o CDB equivalente no mesmo prazo; ALERTA abaixo de
30 dias significa IOF não modelado; código 2 é entrada inválida. O script não modela marcação a
mercado, cupons, IOF, come-cotas, risco de crédito nem a isenção de custódia do Tesouro Selic, e
não deflaciona: aplique essas camadas depois do número. Detalhes e exemplos em
[references/comparacao-liquida-e-gross-up.md](references/comparacao-liquida-e-gross-up.md).

## Guardrails

- **Conteúdo educacional, não recomendação individual de investimento** nos termos da CVM. Diga
  isso uma vez, sem encher a resposta de avisos.
- **Nunca indique emissor, banco, fundo ou título específico como ordem de compra.** Nomes de
  produto entram só como exemplo ilustrativo de tipo; a decisão é do usuário.
- **Dados da família ficam fora de repositório.** Peça os dados em runtime; sugira guardar mapas
  de FGC, ofertas e decisões numa pasta privada (ex.: `~/financas/`), nunca em repositório, issue
  ou gist.
- **Números voláteis vêm de `regras-financeiras-vigentes-br`,** com a data de verificação; se a
  data estiver vencida, reverifique antes de repetir.
- **Encaminhe a profissional** quando houver: planejamento tributário de alta renda ou imposto
  mínimo, sucessão, herança ou patrimônio grande (contador e advogado); crédito em massa
  liquidanda ou disputa judicial com emissor (advogado); plano completo de vida com vários
  objetivos e previdência (planejador CFP habilitado, preferindo remuneração por fee).
- Fontes descrevem métodos segundo cada fonte (canais Sardinha e AUVP, curso de 2018–2019); não
  fale em nome de pessoas e trate números do curso como de época.

## Índice das references

- [references/comparacao-liquida-e-gross-up.md](references/comparacao-liquida-e-gross-up.md) —
  abra ao comparar ofertas, calcular taxa equivalente, aplicar IR/IOF/isenção/safra 2027, ou
  rodar e interpretar o comparador.
- [references/tesouro-direto-por-objetivo.md](references/tesouro-direto-por-objetivo.md) — abra
  ao escolher título e vencimento do Tesouro, Renda+ e Educa+, renda para quem vive do
  patrimônio, ou dúvidas de custódia, horário, liquidez e mínimo.
- [references/marcacao-a-mercado.md](references/marcacao-a-mercado.md) — abra quando um título
  está no vermelho ou no azul, ao discutir ciclo de juros ou especulação com título público.
- [references/fgc-e-renda-fixa-bancaria.md](references/fgc-e-renda-fixa-bancaria.md) — abra para
  CDB, LCI, LCA, LCD, poupança, limites e lições do FGC, triagem de banco e taxa "fora da curva".
- [references/credito-privado-e-plataformas.md](references/credito-privado-e-plataformas.md) —
  abra para CRI, CRA, debêntures, CCB, fundos de crédito, P2P, COE e plataformas de alta taxa.
- [references/fundos-custos-e-intermediarios.md](references/fundos-custos-e-intermediarios.md) —
  abra para taxa de fundo, come-cotas, ETF de renda fixa, previdência como custo, corretora,
  assessor e aportes com mínimo.
- [references/prazo-risco-e-funcao.md](references/prazo-risco-e-funcao.md) — abra para distribuir
  vários objetivos por prazo, os quatro riscos, quanto de renda fixa ter, juro real e
  contraindicações (renda instável, sobra pequena, dívida).
- [references/divergencias-e-posicoes.md](references/divergencias-e-posicoes.md) — abra quando o
  usuário cita uma fonte, quando as fontes discordam, ou para contrapor uma opinião forte.
- [references/numeros-de-referencia.md](references/numeros-de-referencia.md) — abra para conferir
  um número com fonte e status (confere, corrigido, desatualizado, não confirmado).
- [references/glossario.md](references/glossario.md) — abra para explicar um termo.
- [references/perguntas-de-diagnostico.md](references/perguntas-de-diagnostico.md) — abra no
  início de um diagnóstico completo de renda fixa.
- [references/fontes-e-leituras.md](references/fontes-e-leituras.md) — abra para identificar uma
  citação [S:]/[A:]/[C:], leituras do curso e onde estão os modelos de cálculo.

## Related

Related: `financas-diagnostico-familiar`, `reserva-emergencia`, `quitacao-dividas`,
`alocacao-de-carteira`, `independencia-financeira`, `ir-investimentos-pf`,
`golpes-e-ofertas-suspeitas`, `fiis-fundos-imobiliarios`, `investimento-exterior-etf`,
`moradia-e-financiamento`, `aumento-de-renda`, `regras-financeiras-vigentes-br`.
