"""Motor da simulação mês a mês de quitação de dívidas (avalanche e bola de neve).

Recebe dívidas já validadas por ``dividas`` e não faz entrada nem saída; a CLI
e a renderização ficam em ``quitacao_dividas``.
"""

from __future__ import annotations

from dataclasses import dataclass, field

from dividas import Divida, ErroEntrada

# Resíduo de ponto flutuante abaixo deste valor conta como saldo zerado.
EPSILON = 1e-6
# Estratégias aceitas por ``simular``, na ordem em que a CLI as executa e imprime.
ESTRATEGIAS = ("avalanche", "bola-de-neve")


@dataclass(slots=True)
class _EstadoDivida:
    """Saldo corrente de uma dívida durante a simulação; mutável por design.

    ``teto_restante`` é ``None`` para dívida sem teto e, nas demais, os juros
    que ainda podem ser cobrados; chega a zero no mês registrado em ``mes_teto``.
    """

    nome: str
    saldo: float
    taxa: float
    minimo: float
    ordem_entrada: int
    teto_restante: float | None = None
    mes_quitacao: int | None = None
    mes_teto: int | None = None


@dataclass(slots=True)
class ResultadoEstrategia:
    """Resultado de uma simulação completa para uma estratégia.

    Attributes:
        estrategia: ``"avalanche"`` ou ``"bola-de-neve"``.
        quitou: Verdadeiro quando todas as dívidas zeraram dentro de ``max_meses``.
        meses: Meses até a última quitação; ``None`` quando ``quitou`` é falso.
        total_juros: Juros acumulados no período simulado, em reais, já limitados
            pelo ``teto_encargos`` de cada dívida.
        total_pago: Soma de todos os pagamentos feitos, em reais.
        quitacoes: Ordem de quitação, como dicts ``{"nome", "mes"}``.
        tetos_atingidos: Dívidas cujo teto de encargos se esgotou, como dicts
            ``{"nome", "mes"}``; a partir desse mês elas não rendem mais juros.
        saldo_restante: Saldo somado ao fim da simulação; zero quando quitou.
    """

    estrategia: str
    quitou: bool
    meses: int | None
    total_juros: float
    total_pago: float
    quitacoes: list[dict[str, object]] = field(default_factory=list)
    tetos_atingidos: list[dict[str, object]] = field(default_factory=list)
    saldo_restante: float = 0.0


def _ordenar(ativas: list[_EstadoDivida], estrategia: str) -> list[_EstadoDivida]:
    """Ordena dívidas ativas pela prioridade da estratégia; o primeiro item é o alvo."""
    if estrategia == "avalanche":
        return sorted(ativas, key=lambda e: (-e.taxa, e.saldo, e.ordem_entrada))
    # Bola de neve reordena pelo saldo corrente, então uma dívida que cresce por
    # amortização negativa pode perder prioridade ao longo da simulação.
    return sorted(ativas, key=lambda e: (e.saldo, -e.taxa, e.ordem_entrada))


def _cobrar_juros(estado: _EstadoDivida, mes: int) -> float:
    """Aplica os juros do mês ao saldo, respeitando o teto, e devolve o valor cobrado.

    Com teto, os juros do mês são o menor entre ``saldo × taxa`` e o teto que
    resta; quando o teto zera, ``mes_teto`` registra o mês. A avalanche continua
    ordenando pela taxa contratada mesmo depois do teto, porque o simulador
    reproduz a ordem que a família seguiria, não uma reotimização.
    """
    juros = estado.saldo * estado.taxa
    if estado.teto_restante is not None:
        juros = min(juros, estado.teto_restante)
        estado.teto_restante -= juros
        if estado.teto_restante <= EPSILON and estado.mes_teto is None:
            estado.teto_restante = 0.0
            estado.mes_teto = mes
    estado.saldo += juros
    return juros


def simular(dividas: list[Divida], orcamento: float, estrategia: str, max_meses: int) -> ResultadoEstrategia:
    """Simula a quitação mês a mês para uma estratégia.

    Ordem dentro de cada mês: juros sobre o saldo (limitados ao teto de
    encargos, quando houver), mínimos na ordem de prioridade e excedente para o
    alvo; o que sobrar de um alvo quitado passa ao seguinte. Juros são cobrados
    antes do pagamento, como numa parcela postecipada, então uma dívida única
    paga com a parcela Price quita exatamente no prazo Price.

    Args:
        dividas: Dívidas validadas; não são alteradas.
        orcamento: Valor mensal total para dívidas, maior que zero.
        estrategia: ``"avalanche"`` (maior juros primeiro) ou ``"bola-de-neve"``
            (menor saldo primeiro).
        max_meses: Limite de meses simulados.

    Returns:
        Resultado com ``quitou`` falso e ``meses`` nulo quando o limite é atingido.

    Raises:
        ErroEntrada: Estratégia desconhecida.
    """
    if estrategia not in ESTRATEGIAS:
        raise ErroEntrada(f"estratégia desconhecida: {estrategia!r}")
    estados = [
        _EstadoDivida(d.nome, d.saldo, d.juros_mensal_pct / 100, d.parcela_minima, i, d.teto_encargos)
        for i, d in enumerate(dividas)
    ]
    resultado = ResultadoEstrategia(estrategia=estrategia, quitou=False, meses=None, total_juros=0.0, total_pago=0.0)
    mes = 0
    while mes < max_meses and any(e.mes_quitacao is None for e in estados):
        mes += 1
        ativas = [e for e in estados if e.mes_quitacao is None]
        for estado in ativas:
            resultado.total_juros += _cobrar_juros(estado, mes)
            if estado.mes_teto == mes:
                resultado.tetos_atingidos.append({"nome": estado.nome, "mes": mes})
        ordem = _ordenar(ativas, estrategia)
        disponivel = orcamento
        # Mínimos primeiro: com orçamento curto, quem fica sem mínimo é a dívida
        # de menor prioridade, coerente com a estratégia escolhida.
        for estado in ordem:
            pagamento = min(estado.minimo, estado.saldo, disponivel)
            estado.saldo -= pagamento
            disponivel -= pagamento
        for estado in ordem:
            if disponivel <= EPSILON:
                break
            pagamento = min(estado.saldo, disponivel)
            estado.saldo -= pagamento
            disponivel -= pagamento
        resultado.total_pago += orcamento - disponivel
        for estado in ordem:
            if estado.saldo <= EPSILON:
                estado.saldo = 0.0
                estado.mes_quitacao = mes
                resultado.quitacoes.append({"nome": estado.nome, "mes": mes})
    resultado.quitou = all(e.mes_quitacao is not None for e in estados)
    resultado.meses = mes if resultado.quitou else None
    resultado.saldo_restante = sum(e.saldo for e in estados)
    return resultado


def comparar(avalanche: ResultadoEstrategia, bola: ResultadoEstrategia) -> dict[str, object]:
    """Resume a vantagem da avalanche sobre a bola de neve.

    Args:
        avalanche: Resultado da estratégia avalanche.
        bola: Resultado da estratégia bola de neve, com as mesmas entradas.

    Returns:
        ``juros_economizados_avalanche`` (positivo quando a avalanche paga menos
        juros) e ``meses_a_menos_avalanche`` (``None`` se alguma não quitou).
    """
    meses = None
    if avalanche.meses is not None and bola.meses is not None:
        meses = bola.meses - avalanche.meses
    return {
        "juros_economizados_avalanche": round(bola.total_juros - avalanche.total_juros, 2),
        "meses_a_menos_avalanche": meses,
    }
