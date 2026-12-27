# Crédito e dívidas: normas vigentes

Verificação: **2026-12-27**. Status: CONFIRMADO, PARCIAL, NÃO CONFIRMADO, CORRIGIDO (ver
`protocolo-de-reverificacao.md`). Estratégia de quitação, triagem e negociação ficam em
`quitacao-dividas`; aqui só a regra e a fonte.

## Sumário

1. [Cartão: teto do rotativo e portabilidade da fatura](#1-cartão-teto-do-rotativo-e-portabilidade-da-fatura)
2. [Cheque especial: teto de 8% ao mês](#2-cheque-especial-teto-de-8-ao-mês)
3. [Portabilidade de crédito](#3-portabilidade-de-crédito)
4. [Consignado CLT (Crédito do Trabalhador)](#4-consignado-clt-crédito-do-trabalhador)
5. [Superendividamento: mínimo existencial e repactuação](#5-superendividamento-mínimo-existencial-e-repactuação)
6. [Desenrola Brasil 3.0](#6-desenrola-brasil-30)
7. [Prescrição e cadastros negativos](#7-prescrição-e-cadastros-negativos)
8. [Atraso, "perda" contábil e cobrança](#8-atraso-perda-contábil-e-cobrança)
9. [Prisão civil e direito de arrependimento](#9-prisão-civil-e-direito-de-arrependimento)
10. [Números do material antigo que não valem mais](#10-números-do-material-antigo-que-não-valem-mais)

Impenhorabilidade (bem de família, poupança até 40 salários mínimos) está em `fgc-e-protecao.md`.

## 1. Cartão: teto do rotativo e portabilidade da fatura

- **Regra:** juros e encargos totais do rotativo e do parcelamento de fatura **não podem exceder o valor
  original da dívida** (teto de 100%). O teto está na **lei**; a resolução o operacionaliza.
- **Norma:** Lei 14.690/2023, art. 28, §§ 1º e 2º. A Res. CMN 5.112/2023 incluiu os arts. 2º-A a 2º-D na
  Res. 4.549/2017 (define juros, encargos e valor original; vale para rotativo e parcelado, operações
  feitas depois dos 90 dias do art. 28, § 1º).
- **Rotativo** só pode ser usado "até o vencimento da fatura subsequente" (Res. 4.549, art. 1º, desde
  03/04/2017) — depois disso a dívida tem de virar parcelamento.
- **Vigência:** lei desde 03/10/2023; teto desde cerca de jan/2024 (contagem dos 90 dias; a data exata
  de 03/01/2024 não aparece literal).
- **Portabilidade gratuita** do saldo da fatura (rotativo e parcelado): Lei 14.690, art. 27.
- **Status:** CONFIRMADO (V7).
- **Fontes:** https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2023/lei/l14690.htm; API BCB p2=5112 e p2=4549
- **Reverificar:** art. 2º-D da Res. 4.549 consolidada em normativos.bcb.gov.br.

## 2. Cheque especial: teto de 8% ao mês

- **Regra:** juros "limitados a, no máximo, 8% ao mês" (Res. CMN 4.765/2019, art. 3º), vigente desde
  06/01/2020.
- A tarifa de 0,25% sobre limite acima de R$ 500 (art. 2º) foi julgada inconstitucional (ADI 6.407) e
  revogada pela Res. CMN 4.962/2021 desde 01/11/2021. Hoje não existe.
- **Status:** CONFIRMADO (V6).
- **Fonte:** https://www.bcb.gov.br/api/conteudo/app/normativos/exibenormativo?p1=Resolução&p2=4765
- **Reverificar:** mesma API, campo "Atualizacoes".

## 3. Portabilidade de crédito

- **Norma vigente:** Res. CMN 5.057/2022, que revogou a Res. 4.292/2013 (art. 20), vigência 01/03/2023
  (art. 21).
- Custos da operação "não podem ser repassados ao devedor" (art. 15) — portabilidade é gratuita.
- Res. 5.112/2023 incluiu cheque especial e saldo de fatura de cartão, desde 01/07/2024.
- Res. 5.265/2025 (DOU 01/12/2025) admitiu a infraestrutura do Open Finance (arts. 5º e 17-B); ver também
  Res. Conjunta 15/2025.
- Primário específico: cartão (Lei 14.690, art. 27) e consignado CLT (Lei 15.179, art. 2º-F).
- **Status:** CONFIRMADO (V8).
- **Reverificar:** API BCB p2=5057, campo "Atualizacoes".

## 4. Consignado CLT (Crédito do Trabalhador)

- **Norma:** Lei 15.179/2025 (conversão da MP 1.292/2025), que alterou a Lei 10.820/2003.
  - Operação em plataformas digitais públicas; eSocial e CNIS são condição para averbar.
  - Biometria e assinatura eletrônica qualificada ou avançada.
  - **Portabilidade** só para juros menores (art. 2º-F).
  - Motoristas e entregadores de aplicativo: desconto de até 30% dos repasses.
- **Margem:** 35% da remuneração disponível para empréstimos (Portaria MTE 435/2025, compilada em
  26/06/2026, arts. 2º, VII, e 7º). A lei dá 40% para a soma dos descontos (Lei 10.820, art. 2º, § 2º, I).
- **FGTS em garantia:** até 10% do saldo e até 100% da multa rescisória (Lei 10.820, art. 1º, § 5º),
  acionável só em dispensa sem justa causa, culpa recíproca ou força maior (§ 6º).
- **Desistência:** até 7 dias do recebimento do crédito, devolvendo o valor (Portaria 435, art. 16).
- **NÃO CONFIRMADO:** Res. CGCONSIG/MTE 3/2026 e Portaria MTE 1.115/2026 (não lidas).
- **Status:** CONFIRMADO (V14).
- **Fontes:** https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2025/lei/L15179.htm;
  https://www2.camara.leg.br/legin/fed/lei/2003/lei-10820-17-dezembro-2003-497441-normaatualizada-pl.html;
  https://www.gov.br/trabalho-e-emprego/pt-br/assuntos/legislacao/portarias-1/portarias-vigentes-3/word-portaria-mte-no-435-de-20-de-marco-de-2025-compilada-em-26-06-2026.pdf
- **Reverificar:** Lei 10.820 compilada; Portaria MTE 435 compilada, arts. 7º e 16.

## 5. Superendividamento: mínimo existencial e repactuação

- **Mínimo existencial:** **R$ 600,00/mês** (Decreto 11.150/2022, art. 3º, redação do Decreto
  11.567/2023); o CMN pode atualizar (§ 3º). Nenhum decreto de 2025 ou 2026 mudou o valor.
- **STF, ADPFs 1005, 1006 e 1097** (julgamento finalizado em 23/04/2026, rel. André Mendonça;
  Informativo 1214):
  - fixar o valor por decreto é constitucional, desde que haja reavaliação periódica baseada em estudo
    técnico; R$ 600 mantido, com AIR/ARR anual do CMN e decisão motivada;
  - por maioria, é **inconstitucional excluir o consignado** do cálculo (art. 4º, parágrafo único, I,
    "h", do Decreto 11.150).
  - O Planalto só mostra anotações "Vide ADPF" nesses dispositivos.
- **Repactuação** (CDC, arts. 104-A a 104-C, Lei 14.181/2021):
  - o consumidor pede ao juiz; audiência conciliatória com todos os credores; plano de até **5 anos**
    que preserve o mínimo existencial;
  - credor que falta sem justificativa: dívida suspensa, mora para, entra no plano e recebe por último;
  - sem acordo, **plano judicial compulsório**: no mínimo o principal corrigido, até 5 anos, 1ª parcela
    em até 180 dias da homologação;
  - Procons e órgãos do SNDC podem conduzir fase conciliatória administrativa.
- **Status:** CONFIRMADO (V10).
- **Fontes:** https://www.planalto.gov.br/ccivil_03/_ato2019-2022/2022/decreto/d11150.htm;
  https://www.planalto.gov.br/ccivil_03/leis/l8078compilado.htm;
  https://www.stf.jus.br/arquivo/informativo/documento/informativo1214.htm
- **Reverificar:** Decreto 11.150 compilado; portal.stf.jus.br → ADPF 1005 → acórdão; atos do CMN sobre
  revisão do valor.

## 6. Desenrola Brasil 3.0

- **Status:** PARCIAL. **Prazo crítico: sanção ou veto até 11/01/2027.**
- **Edição vigente:** MP 1.393, de 25/09/2026, em vigor por ser MP.
  - A União compra carteiras com **deságio mínimo de 90%** e repassa o desconto ao devedor, à vista ou
    parcelado; juros e prazos do parcelamento ficam com o CMN.
  - Elegível: dívida de PF com valor original **abaixo de R$ 10 mil**, em atraso há **mais de 720 e
    menos de 1.645 dias** em 25/09/2026. O Ministério da Fazenda pode ampliar os limites.
  - Programa até **30/06/2028**; BB e Caixa podem ser agentes.
- **Tramitação:** Câmara aprovou em 15/12/2026 incluindo MEIs; Senado aprovou o PLV 17/2026 com emenda em
  16/12/2026; Câmara apreciou a emenda e remeteu à sanção em 18/12/2026 (Mensagem 72/2026). Em 27/12:
  "remetida à sanção"; a lei de conversão ainda não existe. CONFIRMADO (V11).
- **Edições anteriores, encerradas** (V12): MP 1.355, de 04/05/2026 ("Novo Desenrola"), sem eficácia pelo
  Ato Declaratório 89, de 04/09/2026; MP 1.373, de 29/06/2026 ("Desenrola Adimplentes"), sem eficácia pelo
  Ato 113, de 10/11/2026.
- **NÃO CONFIRMADO** (V13): "adesão até 31/08/2026" do Novo Desenrola — o texto original dá 90 dias da
  publicação, prorrogáveis por ato do Ministro da Fazenda.
- **Fontes:** https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2026/mpv/mpv1393.htm;
  https://www.congressonacional.leg.br/materias/medidas-provisorias/-/mpv/175870;
  https://www.camara.leg.br/noticias/1330061-camara-aprova-mp-do-desenrola-brasil-3-0-com-inclusao-de-meis-em-renegociacao-de-dividas
- **Reverificar:** página da MPV 1393 no Congresso; depois de 11/01/2027, a lei de conversão no Planalto
  (vetos, regras para MEI, limites ampliados).

## 7. Prescrição e cadastros negativos

- **Cadastros negativos** (CDC, art. 43): informação negativa por no máximo **5 anos** (§ 1º); com a
  cobrança prescrita, birôs não podem fornecer informação que dificulte novo crédito (§ 5º).
- **Prescrição:** 5 anos para dívida líquida em instrumento público ou particular (Código Civil,
  art. 206, § 5º, I).
- **STJ, REsp 2.088.100-SP** (3ª Turma, 17/10/2023): reconhecida a prescrição, vedadas a cobrança
  judicial **e a extrajudicial**. Decisão de 2024 (notícia de 30/08/2024): a prescrição **não** obriga a
  tirar o devedor do "Serasa Limpa Nome" (plataforma de negociação).
- **Status:** CONFIRMADO (V9).
- **Fontes:** https://www.planalto.gov.br/ccivil_03/leis/l8078compilado.htm;
  https://www.planalto.gov.br/ccivil_03/leis/2002/l10406compilada.htm;
  https://www.stj.jus.br/sites/portalp/Paginas/Comunicacao/Noticias/2023/22112023-Reconhecimento-da-prescricao-impede-cobranca-judicial-e-extrajudicial-da-divida.aspx;
  https://www.stj.jus.br/sites/portalp/Paginas/Comunicacao/Noticias/2024/30082024-Prescricao-da-divida-impede-cobranca--mas-nao-inclusao-do-devedor-em-plataforma-de-negociacao-de-debito.aspx
- **Reverificar:** CDC, art. 43; CC, art. 206; Informativo STJ 792.
- **Ressalva:** contagem do prazo, interrupção e tipo de título mudam o caso concreto — advogado ou
  Defensoria.

## 8. Atraso, "perda" contábil e cobrança

- **CORRIGIDO (V1):** a afirmação "após 180 dias o banco lança como perda e para de cobrar juros"
  [C:2.1] não vale.
- **Regra atual:** Res. CMN 4.966/2021 (vigência 01/01/2025, art. 81, II):
  - ativo com problema de recuperação quando há "atraso superior a 90 dias" (art. 3º, I);
  - fica vedado reconhecer **no resultado** a receita ainda não recebida (art. 17);
  - baixa quando "não seja provável" recuperar o valor, sem prazo fixo; o controle dos baixados segue
    enquanto houver procedimento de cobrança, com mínimo de 5 anos (art. 49, § 1º).
- **Leitura correta:** a regra é contábil. O banco para de lançar juros como receita; a dívida e os juros
  do contrato continuam exigíveis e a cobrança prossegue. O que muda a negociação é o apetite do credor
  por desconto em dívida antiga, não um "perdão" automático.
- **Fonte:** API BCB p2=4966 (buscar "Art. 17" e "Art. 49").

## 9. Prisão civil e direito de arrependimento

- **Depositário infiel:** prisão civil é ilícita (Súmula Vinculante 25, aprovada em 16/12/2009, DJe 238
  de 22/12/2009). O material que cita essa prisão [C:2.1] está desatualizado. Única prisão civil por
  dívida vigente é a de pensão alimentícia. CONFIRMADO (V2).
  - https://portal.stf.jus.br/jurisprudencia/sumariosumulas.asp?base=26&sumula=1268
- **Arrependimento de 7 dias** (CDC, art. 49): contratação fora do estabelecimento (internet, telefone,
  domicílio) pode ser desfeita em 7 dias da assinatura ou do recebimento, com devolução imediata e
  atualizada. Vigente desde 1991. CONFIRMADO (V5).
- Consignado CLT tem prazo próprio de desistência (seção 4).

## 10. Números do material antigo que não valem mais

| Afirmação antiga | Situação em 2026-12-27 |
|---|---|
| Rotativo de 14% a 20% ao mês, sem limite | Teto de 100% do valor original; rotativo só até a fatura seguinte |
| Tarifa de cheque especial sobre limite | Revogada desde 01/11/2021 |
| Banco "para os juros" após 180 dias [C:2.1] | Regra contábil de 90 dias; dívida segue exigível |
| Prisão do depositário infiel [C:2.1] | Vedada pela SV 25 |
| Portabilidade pela Res. 4.292 | Revogada; vale a Res. 5.057 |
| Custo total de consórcio ~20% e contemplação na metade [C:Hangout 01] | Heurística de mercado, não norma; não verificável aqui |
