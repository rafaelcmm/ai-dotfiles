# Tributação de FII para pessoa física: o que vale e o que as fontes erram

Referência de profundidade da skill `fiis-fundos-imobiliarios`. Todos os números abaixo foram **verificados em 2026-12-27 — reverificar via `regras-financeiras-vigentes-br`** antes de usar. Apuração mensal, DARF, compensação de prejuízo e preenchimento da declaração pertencem a `ir-investimentos-pf`. Caso com planejamento tributário, cotista relevante ou herança: encaminhar a contador ou advogado tributarista.

## Sumário
- [Regras vigentes](#regras-vigentes)
- [Regras práticas](#regras-práticas)
- [O que as fontes dizem e está errado ou desatualizado](#o-que-as-fontes-dizem-e-está-errado-ou-desatualizado)
- [Mudança de 2027 para FIIs de papel](#mudança-de-2027-para-fiis-de-papel)
- [Alta renda: FII x dividendos](#alta-renda-fii-x-dividendos)
- [Como reverificar](#como-reverificar)

## Regras vigentes

| Regra | Norma | Status (2026-12-27) |
|---|---|---|
| Rendimentos distribuídos por FII isentos para PF, desde que: cotas negociadas só em bolsa ou balcão organizado; fundo com **no mínimo 100 cotistas**; cotista com **menos de 10%** das cotas ou rendimentos; grupo de PFs ligadas com **menos de 30%**; perdido o mínimo de cotistas, o fundo tem 30 dias para recompor | Lei 11.033, art. 3º, III, §§ 1º a 4º (redações das Leis 14.130/2021 e 14.754/2023) | CONFIRMADO |
| Ganho na venda (ou resgate) de cotas: **20%** | Lei 8.668/1993, art. 18 (redação da Lei 9.779/1999); a Lei 14.754 não alcança o FII | CONFIRMADO |
| Isenção de R$ 20 mil/mês em vendas vale só para ações à vista e ouro, **não para FII** | Lei 11.033, art. 3º, I | CONFIRMADO |
| IRRF definitivo de 5% sobre o que **o fundo** recebe de LCI, CRI, LCA, CRA e LIG emitidos ou integralizados a partir de 01/01/2027; a isenção da distribuição ao cotista não foi alterada | Lei 15.588/2026, art. 36, parágrafo único; vigência art. 40, IV | CONFIRMADO |
| FII e Fiagro com cotas em bolsa e 100 ou mais cotistas ficam fora da base do imposto mínimo (renda total acima de R$ 600 mil/ano) | Lei 15.270/2025 (Lei 9.250, art. 16-A) | CONFIRMADO |
| FII não tem cobertura do FGC | Regulamento do FGC, art. 2º | CONFIRMADO (lista de produtos cobertos não inclui cotas de fundo) |
| Obrigação do fundo de distribuir 95% do lucro semestral | regra de mercado citada pelas fontes | NÃO VERIFICADO na base |

## Regras práticas

- **Se** vendeu cota de FII com lucro, **então** apure e pague DARF qualquer que seja o valor vendido no mês, **porque** a isenção de R$ 20 mil não se aplica a FII [S:CwlWitwDloQ] [S:2j3QywsgrZU]. A mecânica do DARF e da compensação está em `ir-investimentos-pf`.
- **Se** gira muito a carteira, **então** reduza o giro, **porque** cada venda com lucro é tributada [S:2j3QywsgrZU].
- **Se** rebalanceia vendendo FIIs, **então** prefira balancear pelos aportes, **porque** a venda gera imposto e custo, e o aporte não [C:9.6] [C:Hangout 12].
- **Se** você, sozinho ou com pessoas ligadas, detém fatia relevante de um FII, **então** confira os limites de 10% e 30%, **porque** acima deles a isenção dos rendimentos se perde.
- **Se** o fundo tem poucos cotistas, **então** pese o risco de cair abaixo de 100 e perder a isenção.
- **Declare** cotas (bens e direitos) e rendimentos isentos todo ano; achar que o isento não precisa ser declarado é erro comum [S:CwlWitwDloQ].
- **Prazo da declaração:** não é "até o fim de abril" como diz [C:Hangout 03]. Em 2026, a entrega foi de 23/03 a 29/05/2026 (IN RFB 2.312/2026); o prazo de 2027 ainda não estava publicado em 2026-12-27. Confira a IN anual.

## O que as fontes dizem e está errado ou desatualizado

| Afirmação da fonte | Fonte | Correção |
|---|---|---|
| "Mínimo de 50 cotistas" para a isenção | [S:IpgxIu-neuI] | Desatualizado: são **100** cotistas (Lei 14.754/2023) |
| "500 cotistas (antes 50)" | [S:uwgeDGi-ris] | Não confere: são **100**; a MP 1.303/2025, que propunha mudanças, caducou |
| 15% sobre lucro de renda variável em operações comuns, aplicado a FII | [C:Hangout 03] | 15% vale para ações; para cotas de FII são **20%** |
| "20% na venda de FII" como dado de imprensa | sínteses anteriores | Agora CONFIRMADO na Lei 8.668, art. 18 |
| "Vender até R$ 20 mil/mês de FII é isento" | erro comum apontado por [S:CwlWitwDloQ] | Falso: a isenção é só de ações à vista e ouro |
| FII "não pode dar imóvel em garantia" | [S:2j3QywsgrZU] (vídeo antigo) | Na prática FIIs se alavancam; medir a dívida [S:IpgxIu-neuI] |
| "MP propondo 5% sobre isentos e ETFs" | [A:9ZBL46pilFo] | MP 1.303 caducou (out/2025); a Lei 15.588 trouxe 5% sobre LCI/CRI etc. novos a partir de 2027 |
| Tabela do carnê-leão com isenção até R$ 1.903,98 | [S:h6Hy6-6If_c] | Desatualizada: ver tabela de 2026 em `imovel-fisico-vs-fii.md` |
| Dividendos de ações isentos | [C:9.7] e vídeo que chamava de "proposta" [S:y4Bn5ifv7jQ] | Hoje é lei: IRRF de 10% acima de R$ 50 mil/mês por fonte (Lei 15.270) |
| Carteira de fundo pode ficar oculta "por até 3 meses" | [C:Hangout 13] | Divulgação mensal em até 10 dias úteis; omissão de 30 dias (renda fixa curto prazo, referenciada, simples) ou 90 dias, prorrogável até 180 com aprovação da CVM (Res. CVM 175, Anexo I) |

## Mudança de 2027 para FIIs de papel

- O que muda: rendimentos que o FII recebe de LCI, CRI, LCA, CRA e LIG **emitidos ou integralizados** a partir de 01/01/2027 sofrem IRRF de 5% "de forma definitiva" dentro do fundo.
- Um título emitido em 2026 mas integralizado em 2027 cai na regra nova, porque a exceção exige as duas condições.
- Títulos emitidos **e** integralizados até 31/12/2026 mantêm a regra anterior.
- O cotista PF continua recebendo a distribuição isenta, mas o rendimento do fundo cai à medida que a carteira de CRIs é renovada.
- Consequência: projeções de yield de FII de papel baseadas no histórico superestimam a renda futura. Revise as premissas e prefira a taxa conservadora de `renda-passiva-e-capital-alvo.md`.
- A posição mais restritiva do canal sobre papel ("renda fixa perigosa disfarçada") [S:IpgxIu-neuI] ganha reforço com essa regra.

## Alta renda: FII x dividendos

- Dividendos de ações: IRRF de 10% sobre o total quando a mesma PJ paga mais de R$ 50 mil no mês à mesma PF; exceção para lucros até 2025 aprovados até 31/12/2025 e pagos nos termos originais.
- Imposto mínimo (IRPFM) para renda total acima de R$ 600 mil/ano, alíquota crescente até 10% a partir de R$ 1,2 milhão, apurado na declaração de 2027 sobre 2026. Dividendos entram na base; FII com cotas em bolsa e 100+ cotistas, não.
- Leitura: para famílias de alta renda, o FII ganhou vantagem relativa sobre ações pagadoras na carteira de renda. Para as demais, nada muda. Simule em `ir-investimentos-pf` antes de trocar ativos por motivo fiscal.

## Como reverificar

- Isenção de FII: Lei 11.033, art. 3º, III e §§ 1º a 4º, compilada no Planalto.
- Ganho na venda: Lei 8.668/1993, art. 18, no Planalto.
- Mudança de 2027: Lei 15.588/2026, arts. 36, 38 e 40, no Planalto.
- Alta renda: Lei 9.250, arts. 6º-A, 16-A e 16-B, compilada; "Perguntas e Respostas IRPF" da Receita do ano.
- Tabela mensal: gov.br/receitafederal → Meu Imposto de Renda → Tabelas.
- O protocolo e a data de cada item ficam em `regras-financeiras-vigentes-br`; se a data de verificação lá for posterior a 2026-12-27, ela prevalece sobre esta tabela.
