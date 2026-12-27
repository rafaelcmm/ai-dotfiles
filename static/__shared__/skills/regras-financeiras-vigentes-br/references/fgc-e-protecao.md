# FGC e proteção do patrimônio da família

Verificação: **2026-12-27**. Como distribuir a reserva entre emissores fica em `reserva-emergencia`
e `renda-fixa-brasil`; triagem de oferta suspeita em `golpes-e-ofertas-suspeitas`.

## Sumário

1. [Limites do FGC](#1-limites-do-fgc)
2. [O que o FGC cobre e o que não cobre](#2-o-que-o-fgc-cobre-e-o-que-não-cobre)
3. [Caso Banco Master e Will Bank](#3-caso-banco-master-e-will-bank)
4. [Res. CMN 5.295/2026: reação regulatória](#4-res-cmn-52952026-reação-regulatória)
5. [Lições práticas](#5-lições-práticas)
6. [Impenhorabilidade: poupança e reserva até 40 salários mínimos](#6-impenhorabilidade-poupança-e-reserva-até-40-salários-mínimos)
7. [Bem de família](#7-bem-de-família)

## 1. Limites do FGC

- **R$ 250.000** por pessoa (CPF, ou CNPJ pela raiz) por instituição **ou conglomerado**, principal e
  rendimentos até a data da quebra.
- **Teto global de R$ 1.000.000** por credor contra o conjunto das instituições, **a cada período de 4
  anos consecutivos**.
- **Norma:** Regulamento do FGC (Anexo II da Res. CMN 4.222/2013), art. 2º, §§ 2º e 3º; texto
  consolidado com alterações da Res. CMN 5.184/2024 e 5.279, de 22/01/2026.
- O FGC não usa intermediários e não cobra taxa para pagar a garantia.
- **Status:** CONFIRMADO.
- **Fontes:** https://fgc.org.br/documents/d/asset-library-52554/regulamento-fgc (PDF);
  https://normativos.bcb.gov.br/Lists/Normativos/Attachments/48942/Res_4222_v19_L.pdf (p. 34)
- **Reverificar:** Regulamento, art. 2º, em fgc.org.br → Documentos, ou Res. 4.222 consolidada.
- **Conta ou aplicação conjunta: NÃO CONFIRMADO** (não lido em 2026-12-27). O Regulamento do FGC trata
  titularidade conjunta à parte; a regra que circula é que a garantia de R$ 250 mil é dividida entre os
  cotitulares, e não multiplicada por CPF. Reverificar no Regulamento (Anexo II da Res. 4.222
  consolidada) antes de orientar casal sobre limite.

## 2. O que o FGC cobre e o que não cobre

- **Cobertos** (art. 2º do Regulamento): depósitos à vista, de poupança e a prazo (CDB, RDB),
  contas-salário, LC, LH, LCI, LCA, LCD e compromissadas de empresa ligada.
- **CORRIGIDO (V19): LIG não é coberta.** Não consta da lista; os demais créditos ficam excluídos (§ 1º).
  Material que inclui LIG no FGC está errado.
- **Não cobertos:** instrumentos subordinados, captações no exterior, depósitos judiciais, CRI, CRA,
  debêntures, fundos, Tesouro (risco soberano, não FGC).
- **CORRIGIDO:** o limite não é "por título" nem "por instituição isolada" — é por **conglomerado**.

## 3. Caso Banco Master e Will Bank

- **Status:** PARCIAL.
- BCB decretou em **18/11/2025** a liquidação extrajudicial do Banco Master S/A, Banco Master de
  Investimento, Banco Letsbank e Master S/A Corretora (Agência Brasil/EBC).
- FGC iniciou pagamentos em **17/01/2026**; estimativa de cerca de **R$ 40,6 bilhões** para cerca de
  **800 mil** credores; limite de R$ 250 mil por CPF **por conglomerado**, pedido pelo app do FGC.
  - https://agenciabrasil.ebc.com.br/economia/noticia/2026-01/fgc-inicia-pagamento-de-clientes-do-banco-master-com-ate-r-250-mil
- **CONFIRMADO (V17)** na API Olinda do BCB: liquidação da Will Financeira S.A. CFI (Will Bank) em
  **21/01/2026** e do Banco Master Múltiplo S.A. em **17/03/2026**.
  - https://olinda.bcb.gov.br/olinda/servico/regimes_especiais/versao/v1/odata/Regimes?$format=json&$top=10000
    (filtrar "MASTER" e "WILL")
- **NÃO CONFIRMADO (V18):** total pago de cerca de R$ 54,8 bi até nov/2026, incluindo Will Bank e Pleno
  (fgc.org.br devolveu 403/404; só imprensa).

## 4. Res. CMN 5.295/2026: reação regulatória

- **CONFIRMADO (V16):** vigência 01/06/2026 (art. 3º); publicação 23/04/2026, DOU 27/04/2026.
  - Contribuição adicional ao FGC quando o Valor de Referência passa de 4 vezes o PLA e de 60% das
    Captações de Referência.
  - Alocação obrigatória em títulos públicos federais acima de 6 vezes o PLA e 80% das captações, de 10
    vezes o PLA ou do Ativo de Referência.
  - Escalonamento de 0,05 (01/07/2026) até 1 (01/07/2028).
- **CORRIGIDO (V15):** a Res. CMN 5.238/2025 foi **revogada integralmente pela 5.295 antes de entrar em
  vigor**; não citar como vigente.
- **Reverificar:** API BCB p2=5295 e p2=5238 (Revogado=True).
- **Leitura:** a regra encarece a captação de quem depende do FGC para vender CDB a taxa alta; o efeito
  esperado é menos oferta de "CDB 130% do CDI" de banco pequeno — não é proteção adicional ao investidor.

## 5. Lições práticas

1. Bancos do mesmo conglomerado **dividem** um único limite de R$ 250 mil (o Will Bank era do grupo
   Master). Conferir o conglomerado, não a marca.
2. O que passa do limite vira crédito na massa liquidanda, sem prazo para receber.
3. Taxa muito acima do mercado com o argumento "tem FGC" é sinal de risco: o FGC cobre valor, não prazo
   nem a rentabilidade futura contratada.
4. O teto de R$ 1 milhão em 4 anos limita quem pulveriza em vários bancos que quebram em sequência.
5. Golpes de "intermediação do FGC" acompanham liquidações — o FGC não cobra nem usa intermediário.
6. O dinheiro fica indisponível entre a liquidação e o pagamento (no caso Master, cerca de 2 meses):
   reserva de emergência não deve depender só de FGC de banco frágil.

## 6. Impenhorabilidade: poupança e reserva até 40 salários mínimos

- **CPC, art. 833, X:** impenhorável a quantia em caderneta de poupança até **40 salários mínimos**. O
  § 2º afasta a proteção dos incisos IV e X para dívida de alimentos e, quanto a salários, para o que
  exceder 50 SM mensais. Se o limite de 40 SM vale por conta ou pela soma das aplicações: NÃO
  CONFIRMADO; não oriente a pulverizar a reserva para multiplicar a proteção.
- **STJ, Tema repetitivo 1.285** (Corte Especial, notícia de 17/11/2026): a proteção de até 40 SM vale
  também para dinheiro em espécie, conta-corrente, fundo ou "outro investimento financeiro que possua
  características de reserva contínua e duradoura". Não vale para aplicação "especulativa e de alto
  risco" nem para sobras de meses anteriores em conta-corrente. Poupança usada como conta-corrente
  segue protegida.
- **Valor:** 40 SM = R$ 64.840 em 2026 e **R$ 69.720 a partir de 01/01/2027** (cálculo com o salário
  mínimo de `indicadores.md`).
- **NÃO CONFIRMADO:** número do REsp paradigma; Tema 1.235 (não reconhecível de ofício).
- **Status:** CONFIRMADO (V4).
- **Fontes:** https://www2.camara.leg.br/legin/fed/lei/2015/lei-13105-16-marco-2015-780273-normaatualizada-pl.html;
  https://www.stj.jus.br/sites/portalp/Paginas/Comunicacao/Noticias/2026/17112026-Poupanca-usada-como-conta-corrente-nao-afasta-impenhorabilidade--define-Corte-Especial-em-repetitivo.aspx
- **Reverificar:** STJ → Precedentes Qualificados → Tema 1285.

## 7. Bem de família

- **Regra:** imóvel residencial próprio da família é impenhorável (Lei 8.009/1990, art. 1º).
- **Exceções** (art. 3º): II financiamento da construção ou aquisição do próprio imóvel; III pensão
  alimentícia; IV impostos, taxas e contribuições do imóvel (IPTU, condomínio); V hipoteca dada pela
  família; VI imóvel comprado com produto de crime; VII fiança em locação. O inciso I (empregado
  doméstico) foi revogado pela LC 150/2015.
- Com vários imóveis residenciais, protege-se o de menor valor (art. 5º, parágrafo único).
- **STF, Tema 1127** (RE 1.307.334, 08/03/2022): é constitucional penhorar o bem de família do **fiador**
  de locação residencial ou comercial — ser fiador põe a casa em risco.
- **NÃO CONFIRMADO:** se o inciso VIII (MP 871/2019) sobreviveu à conversão; o Planalto o mostra, o texto
  atualizado da Câmara não.
- **Status:** CONFIRMADO (V3).
- **Fontes:** https://www.planalto.gov.br/ccivil_03/leis/l8009.htm;
  https://www2.camara.leg.br/legin/fed/lei/1990/lei-8009-29-marco-1990-366074-normaatualizada-pl.html;
  https://www.stf.jus.br/arquivo/informativo/documento/informativo1046.htm
- **Reverificar:** art. 3º da Lei 8.009 compilada; Informativo STF 1046.
- **Ressalva:** penhora, execução e fiança pedem advogado ou Defensoria Pública.
