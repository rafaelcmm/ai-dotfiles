# Números de referência e correções às fontes

Os números que o diagnóstico usa, com fonte e status, e as afirmações das fontes que a
regra vigente corrige. Todo valor regulatório ou de mercado aqui foi verificado em
2026-12-27 e deve ser reverificado via `regras-financeiras-vigentes-br` antes de virar
conselho. Esta skill não é dona desses números: quando divergirem, vale a skill de regras.

## Conteúdo

- [Números de método (não regulatórios)](#números-de-método-não-regulatórios)
- [Números regulatórios e de mercado usados no diagnóstico](#números-regulatórios-e-de-mercado-usados-no-diagnóstico)
- [Correções às fontes](#correções-às-fontes)
- [Números das fontes que são amostra, não população](#números-das-fontes-que-são-amostra-não-população)
- [Valores nominais antigos](#valores-nominais-antigos)

## Números de método (não regulatórios)

| Número | Valor | Fonte | Status |
|---|---|---|---|
| Comprometimento máximo com prestações | 30% da renda média | [C:2.6] | regra do curso, coerente com prática de crédito |
| Aporte mínimo / alvo | 15% / 25% | [C:9.3][S:smjKVj1iucY] | método |
| Reserva | 6 meses (estável), 12 (variável), escala 3-12 | [S:bOEmfru9qTQ][C:9.1] | método |
| Registro para diagnóstico | 3 meses, refazer anual | [C:2.3] | método |
| Manutenção do controle | 10-20 min/semana | [C:2.3] | método |
| Meta de receita | 4 × custo mensal | [C:2.4] | método, conservador |
| Meta de patrimônio | custo anual ÷ 6% (base) ou ÷ 4% (conservador) | [C:2.4] | premissa real |
| Coerência do aporte | 20 anos a 6% real ≈ 450 × aporte mensal | cálculo próprio | aritmético |
| Custos fixos | ≤ 50% saudável, > 60% risco | [S:17M_jUr4PvM] | heurística |
| Mudança de bairro | todo custo sobe 30-40% | [S:XBd0rbIpST8] | base de alunos |
| Renda dobrou | gasto sobe no máximo ~20% | [S:W37BvoRWj-E] | heurística |
| Espera de compra | 72 h médias; 30 dias relevantes | [S:hORJvcWlJi8][C:3.2] | heurística |
| Aversão à perda | perda dói ~2,25× | [S:akBtohs1BoQ] | literatura citada |
| Day traders que perdem | ~97% | estudo FGV citado [S:akBtohs1BoQ] | estudo citado |
| Janelas de 5 anos com perda no Ibovespa | ~20% (1996-2018); 10 anos, nenhuma | [C:9.4] | histórico |
| Régua de retorno real da carteira | > 6% excelente; 3-6% satisfatório; < 3% ruim | [C:Hangout 03] | método |
| Cripto especulativa | ≤ ~1% do patrimônio (até 3% muito arrojado) | [C:Hangout 07] | opinião do curso |
| Fases de consumo | econômico até ~R$ 100-200 mil; normal até ~R$ 500 mil-1 mi | [S:a2u05SIas_4][S:RB3-FWDBfcI] | nominal, opinião |

## Números regulatórios e de mercado usados no diagnóstico

Todos verificados em 2026-12-27 — reverificar via regras-financeiras-vigentes-br.

| Item | Valor vigente | Uso no diagnóstico |
|---|---|---|
| Selic | 13,75% a.a. | régua de juros e de "promessa absurda" |
| CDI | 13,65% a.a. (23/12/2026) | rendimento da reserva; teto bruto de baixo risco ~1,1% a.m. |
| IPCA 12 meses | 4,82% | retorno real: pós-fixado ≈ 8,4% real bruto |
| Cheque especial | teto de 8% a.m. (Res. CMN 4.765); tarifa de 0,25% revogada | priorizar quitação |
| Rotativo do cartão | encargos limitados a 100% do valor original (Lei 14.690, art. 28); rotativo só até a fatura seguinte; portabilidade da fatura (art. 27) | priorizar quitação; `quitacao-dividas` |
| Mínimo existencial | R$ 600 (decreto vigente; exclusão do consignado declarada inconstitucional nas ADPFs) | superendividamento; `quitacao-dividas` |
| Desenrola 3.0 | MP 1.393/2026: dívida < R$ 10 mil, atraso de 720 a 1.645 dias, deságio ≥ 90%, até 30/06/2028; PLV remetido à sanção (prazo 11/01/2027) — status PARCIAL | `quitacao-dividas` |
| Prescrição de dívida | 5 anos; STJ veda cobrança judicial e extrajudicial da prescrita; negativação até 5 anos | `quitacao-dividas` |
| Arrependimento | 7 dias para compra fora do estabelecimento (CDC, art. 49) | hábitos de consumo |
| Salário mínimo | R$ 1.621 (2026); R$ 1.743 (2027) | renda baixa; impenhorabilidade |
| Poupança impenhorável | até 40 salários mínimos (R$ 64.840 em 2026; R$ 69.720 em 2027); STJ Tema 1.285 estende a conta-corrente, fundos e espécie com perfil de reserva | proteção da reserva |
| FGC | R$ 250 mil por CPF por instituição ou conglomerado; teto de R$ 1 milhão a cada 4 anos; LIG não coberta | `reserva-emergencia` |
| Tesouro Direto | sem mínimo de R$ 30 desde 18/11/2024; custódia do Tesouro Selic 0,20% a.a., isenta até R$ 10 mil | `renda-fixa-brasil` |
| Tesouro Reserva | lançado em 11/05/2026, 24x7, mínimo de R$ 1, limite de R$ 500 mil/mês; isenção de custódia NÃO CONFIRMADA | `reserva-emergencia` |
| IRPF | zerado até R$ 5 mil/mês (redutor), parcial até R$ 7.350 | renda líquida |
| MEI | teto de R$ 81 mil (2026), R$ 110 mil (2027), R$ 140 mil (2028), até 2 empregados (LC 238) | `aumento-de-renda` |
| PGBL | dedução até 12% da renda bruta tributável, só no modelo completo e contribuindo ao RGPS/RPPS | `independencia-financeira` |

## Correções às fontes

O que as fontes disseram e o que vale. Prevalece a regra vigente.

1. **"Depois de 180 dias o banco provisiona a dívida e para de cobrar juros"** [C:2.1] —
   **CORRIGIDO.** Pela Res. CMN 4.966/2021 (vigente desde 01/01/2025), o ativo vira
   problemático após 90 dias de atraso, e o banco deixa de reconhecer a receita no próprio
   resultado. Isso é contabilidade do banco: a dívida e os juros do contrato continuam
   exigíveis e a cobrança prossegue. Não use como argumento para suspender pagamentos.
2. **"Prisão por depositário infiel"** em dívida com bem em garantia — **CORRIGIDO.** A
   prisão civil do depositário infiel é ilícita (STF, Súmula Vinculante 25). O risco real
   é busca e apreensão do bem.
3. **Bem de família impenhorável** — **CONFIRMADO COM EXCEÇÕES.** Há exceções: dívida do
   financiamento do próprio imóvel, pensão alimentícia, IPTU e condomínio, hipoteca dada
   pela família, fiança locatícia (Tema 1127 do STF).
4. **Poupança impenhorável até 40 salários mínimos** — **CONFIRMADO E AMPLIADO** (STJ Tema
   1.285, que alcança outras aplicações com perfil de reserva).
5. **Teto de juros do cheque especial e do rotativo** — **CONFIRMADOS** como acima; a
   tarifa de 0,25% sobre limite do cheque especial foi revogada.
6. **"Não há regra sobre MEI e seguro-desemprego"** [C:curso] — **CORRIGIDO.** Há regra: o
   registro como MEI, por si só, não comprova renda que impeça o benefício, salvo a
   declaração anual (DASN-SIMEI) mostrar renda (Lei 7.998, art. 3º, §4º).
7. **Teto do MEI de R$ 81 mil "fixo"** — **ATUALIZADO** pela LC 238: R$ 81 mil em 2026,
   R$ 110 mil em 2027, R$ 140 mil em 2028.
8. **Custódia do Tesouro Selic de 0,3%** [C:curso] — **DESATUALIZADO.** É 0,20% a.a., com
   isenção até R$ 10 mil.
9. **"Mínimo de R$ 30 no Tesouro"** — **DESATUALIZADO** desde 18/11/2024.
10. **LCI e LCA isentas e com carência curta** — **ATUALIZADO.** Prazo mínimo: 6 meses em
    geral; LCI atualizada por índice de preços, 36 meses; LCA atualizada por índice de
    preços, 12 meses. Títulos emitidos **ou** integralizados a partir de 01/01/2027 pagam
    IRRF de 5% (Lei 15.588); só ficam isentos os emitidos **e** integralizados até
    31/12/2026 (verificado em 2026-12-27 — reverificar via regras-financeiras-vigentes-br).
    Detalhe em `renda-fixa-brasil`.
11. **Cripto: isenção de R$ 35 mil por mês** — **PARCIAL.** Vale só para operações no
    Brasil; ganhos no exterior pagam 15% na apuração anual, sem isenção. Detalhe em
    `ir-investimentos-pf`.
12. **FGC "garante tudo" ou "banco grande não quebra"** — **CORRIGIDO** pelo próprio autor
    depois do caso Master [S:2z302tTrq6k]; valem os limites por instituição e o teto
    global.
13. **"Estudo de Harvard das metas escritas"** — **INEXISTENTE**, como o próprio curso
    aponta; o estudo real citado é o de Gail Matthews [C:2.4].
14. **"R$ 1.000-1.500 por mês por 20 anos levam a R$ 500 mil-2 milhões"** [C:Hangout 08] —
    **SÓ A PONTA DE BAIXO FECHA** a 6% real (ver `modelos-de-calculo.md`).
15. **"Reserva de 6 meses com 30% de R$ 1.200 em 7-8 meses"** [C:Hangout 12] —
    **ARITMÉTICA NÃO FECHA**: cerca de 11-14 meses.

## Números das fontes que são amostra, não população

- "Quem investe no dia do salário aporta 30-35% mais" e "quem sobe o aporte com o aumento
  tem 1,4× o patrimônio em 3 anos" [S:iwPxSLJFB1Q]: base de clientes do autor, selecionada
  e mais educada financeiramente; correlação.
- "Quem investe sem reserva termina com 20-30% a menos" [S:iwPxSLJFB1Q]: idem.
- "Casados e pais acumulam mais" [S:5l-fD0Kq7FI]: dados internos, com recortes que o próprio
  canal admite divergirem.
- "~70% dos ganhadores de prêmio ficam sem nada" [A:BZWwtu8BU3I]: citado sem referência.
- "Gasta-se ~57% mais no cartão" [C:Hangout 01]: estudo citado sem referência.
- "Cotista perdeu 11% a.a. num fundo que rendeu 18,2%" [C:Bônus 9]: estudo citado, sem
  referência completa.
- "Casas de aposta retêm 15-25%" [S:ZzagCOFd0ls]: não verificado.

## Valores nominais antigos

- O curso é de 2017-2019 (Selic de 6,5% na época); os canais vão de Selic 2,75% a ~15%.
- Corte de renda do curso (15% < R$ 1-2 mil por mês) equivale a renda de R$ 6,7-13,3 mil em
  2018; não corrija por inflação sem avisar que é estimativa.
- Exemplos das duas metas, escada de renda (R$ 2 mil → R$ 100 mil) e fases de consumo são
  nominais da época em que foram ditos.
