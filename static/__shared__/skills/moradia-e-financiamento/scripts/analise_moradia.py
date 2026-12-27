"""Cenários de decisão de moradia: alugar vs. financiar e amortizar vs. investir.

Funções puras sobre ``financiamento.py``. Todas as taxas de mercado
(juros, rendimento, valorização, reajuste) chegam como parâmetro; nenhuma
projeção é embutida aqui.
"""

from __future__ import annotations

from dataclasses import dataclass, replace

from financiamento import (
    EPSILON,
    ErroEntrada,
    cronograma,
    cronograma_prazo_reduzido,
    taxa_mensal_equivalente,
    total_juros,
)

# Modos de amortização extra aceitos por ``amortizar_vs_investir``.
MODOS_AMORTIZACAO = ("prazo", "parcela")
# Variação em pontos percentuais usada na tabela de sensibilidade.
PASSO_SENSIBILIDADE_PP = 2.0


@dataclass(frozen=True, slots=True)
class ParametrosComparacao:
    """Entradas do cenário alugar vs. financiar; taxas em % ao ano.

    Attributes:
        preco_imovel: Preço de compra, maior que zero.
        entrada: Valor pago à vista, entre zero e o preço.
        custos_compra_pct: ITBI + cartório + registro em % do preço, pagos à vista.
        juros_anual_pct: Taxa efetiva anual do financiamento.
        meses: Prazo do financiamento.
        sistema: ``"SAC"`` ou ``"PRICE"``.
        aluguel_inicial: Aluguel do primeiro ano.
        reajuste_aluguel_anual_pct: Reajuste aplicado a cada 12 meses.
        valorizacao_imovel_anual_pct: Valorização anual do imóvel.
        rendimento_liquido_anual_pct: Rendimento já líquido de IR do investimento alternativo.
        horizonte_anos: Anos simulados.
    """

    preco_imovel: float
    entrada: float
    custos_compra_pct: float
    juros_anual_pct: float
    meses: int
    sistema: str
    aluguel_inicial: float
    reajuste_aluguel_anual_pct: float
    valorizacao_imovel_anual_pct: float
    rendimento_liquido_anual_pct: float
    horizonte_anos: int


def comparar_aluguel_compra(p: ParametrosComparacao) -> dict[str, object]:
    """Compara o patrimônio de comprador e inquilino com o mesmo orçamento mensal.

    Regra de orçamento igual: o inquilino investe entrada + custos no mês 0 e,
    a cada mês, a diferença (parcela − aluguel) quando positiva; o comprador
    investe (aluguel − parcela) quando positiva. Após o fim do financiamento a
    parcela é zero, então o comprador investe o aluguel que deixou de pagar.

    Args:
        p: Parâmetros do cenário; ver ``ParametrosComparacao``.

    Returns:
        Dict com ``patrimonio_comprador``, ``patrimonio_inquilino``,
        ``diferenca`` (comprador − inquilino), ``mes_virada`` e dados do
        financiamento. ``mes_virada`` é o primeiro mês a partir do qual o
        comprador fica à frente até o fim do horizonte; ``None`` se terminar atrás.

    Raises:
        ErroEntrada: Entrada maior que o preço ou sistema desconhecido.
    """
    if p.entrada > p.preco_imovel:
        raise ErroEntrada("entrada não pode ser maior que o preço do imóvel")
    financiado = p.preco_imovel - p.entrada
    custos = p.preco_imovel * p.custos_compra_pct / 100
    parcelas = cronograma(financiado, taxa_mensal_equivalente(p.juros_anual_pct), p.meses, p.sistema)
    rendimento = taxa_mensal_equivalente(p.rendimento_liquido_anual_pct)
    investido_inquilino = p.entrada + custos
    investido_comprador = 0.0
    comprador = inquilino = 0.0
    mes_virada: int | None = None
    for mes in range(1, p.horizonte_anos * 12 + 1):
        investido_inquilino *= 1 + rendimento
        investido_comprador *= 1 + rendimento
        # Reajuste anual em degrau: o aluguel muda nos meses 13, 25, 37...
        aluguel = p.aluguel_inicial * (1 + p.reajuste_aluguel_anual_pct / 100) ** ((mes - 1) // 12)
        parcela = parcelas[mes - 1] if mes <= p.meses else None
        prestacao = parcela.prestacao if parcela else 0.0
        saldo = parcela.saldo if parcela else 0.0
        diferenca = prestacao - aluguel
        if diferenca > 0:
            investido_inquilino += diferenca
        else:
            investido_comprador -= diferenca
        imovel = p.preco_imovel * (1 + p.valorizacao_imovel_anual_pct / 100) ** (mes / 12)
        comprador = imovel - saldo + investido_comprador
        inquilino = investido_inquilino
        # Guarda o início da sequência final de vantagem: uma vantagem que se
        # perde depois não é "virada", então qualquer recuo zera o marcador.
        if comprador >= inquilino:
            mes_virada = mes_virada or mes
        else:
            mes_virada = None
    return {
        "valor_financiado": round(financiado, 2),
        "custos_compra": round(custos, 2),
        "primeira_parcela": round(parcelas[0].prestacao, 2),
        "patrimonio_comprador": round(comprador, 2),
        "patrimonio_inquilino": round(inquilino, 2),
        "diferenca": round(comprador - inquilino, 2),
        "mes_virada": mes_virada,
    }


def sensibilidade(p: ParametrosComparacao) -> list[dict[str, float]]:
    """Recalcula a diferença comprador − inquilino variando valorização e rendimento em ±2 p.p.

    Args:
        p: Cenário base.

    Returns:
        Nove linhas ``{valorizacao_pct, rendimento_pct, diferenca}``, varrendo
        valorização (externa) e rendimento (interna) em ordem crescente.

    Raises:
        ErroEntrada: Propagado de ``comparar_aluguel_compra``.
    """
    linhas: list[dict[str, float]] = []
    passos = (-PASSO_SENSIBILIDADE_PP, 0.0, PASSO_SENSIBILIDADE_PP)
    for dv in passos:
        for dr in passos:
            cenario = replace(
                p,
                valorizacao_imovel_anual_pct=p.valorizacao_imovel_anual_pct + dv,
                rendimento_liquido_anual_pct=p.rendimento_liquido_anual_pct + dr,
            )
            linhas.append(
                {
                    "valorizacao_pct": cenario.valorizacao_imovel_anual_pct,
                    "rendimento_pct": cenario.rendimento_liquido_anual_pct,
                    "diferenca": comparar_aluguel_compra(cenario)["diferenca"],
                }
            )
    return linhas


def amortizar_vs_investir(
    saldo: float,
    juros_anual_pct: float,
    meses: int,
    sistema: str,
    valor_extra: float,
    rendimento_anual_pct: float,
    modo: str,
) -> dict[str, object]:
    """Compara amortizar uma sobra no financiamento com investi-la pelo prazo restante.

    Os dois lados são levados ao mesmo horizonte (``meses``): investir vale
    ``extra·(1+r)^n``; amortizar vale as parcelas economizadas, cada uma
    reinvestida a ``r`` até o fim. Como as parcelas economizadas têm valor
    presente igual ao extra quando descontadas pelo CET, amortizar vence
    exatamente quando o CET supera o rendimento líquido — a regra do spread.

    Args:
        saldo: Saldo devedor atual, maior que zero.
        juros_anual_pct: CET efetivo anual do financiamento, em %.
        meses: Parcelas restantes.
        sistema: ``"SAC"`` ou ``"PRICE"``.
        valor_extra: Sobra disponível, entre zero (exclusivo) e o saldo.
        rendimento_anual_pct: Rendimento líquido anual do investimento, em %.
        modo: ``"prazo"`` mantém a parcela (PRICE) ou a amortização (SAC) e
            encurta o prazo; ``"parcela"`` mantém o prazo e reduz a parcela.

    Returns:
        Dict com parcela atual e nova, prazo novo, ``juros_economizados``,
        ``rendimento_investimento``, valores futuros dos dois caminhos,
        ``spread_pp`` e ``decisao`` (``amortizar``, ``investir`` ou ``indiferente``).

    Raises:
        ErroEntrada: Modo desconhecido, extra fora de ``(0, saldo]`` ou sistema inválido.
    """
    if modo not in MODOS_AMORTIZACAO:
        raise ErroEntrada(f"modo deve ser prazo ou parcela (recebido: {modo!r})")
    if not 0 < valor_extra <= saldo + EPSILON:
        raise ErroEntrada("valor extra deve ser maior que zero e no máximo o saldo devedor")
    taxa = taxa_mensal_equivalente(juros_anual_pct)
    rendimento = taxa_mensal_equivalente(rendimento_anual_pct)
    atual = cronograma(saldo, taxa, meses, sistema)
    restante = saldo - valor_extra
    if restante <= EPSILON:
        novo = []
    elif modo == "parcela":
        novo = cronograma(restante, taxa, meses, sistema)
    else:
        referencia = atual[0].prestacao if sistema.upper() == "PRICE" else atual[0].amortizacao
        novo = cronograma_prazo_reduzido(restante, taxa, sistema, referencia)
    futuro_amortizando = 0.0
    for indice, parcela in enumerate(atual):
        economia = parcela.prestacao - (novo[indice].prestacao if indice < len(novo) else 0.0)
        futuro_amortizando += economia * (1 + rendimento) ** (meses - indice - 1)
    futuro_investindo = valor_extra * (1 + rendimento) ** meses
    spread = juros_anual_pct - rendimento_anual_pct
    decisao = "indiferente" if abs(spread) < 1e-9 else ("amortizar" if spread > 0 else "investir")
    return {
        "parcela_atual": round(atual[0].prestacao, 2),
        "nova_primeira_parcela": round(novo[0].prestacao, 2) if novo else 0.0,
        "prazo_atual_meses": meses,
        "prazo_novo_meses": len(novo),
        "juros_economizados": round(total_juros(atual) - total_juros(novo), 2),
        "rendimento_investimento": round(futuro_investindo - valor_extra, 2),
        "valor_futuro_amortizando": round(futuro_amortizando, 2),
        "valor_futuro_investindo": round(futuro_investindo, 2),
        "spread_pp": round(spread, 4),
        "decisao": decisao,
    }
