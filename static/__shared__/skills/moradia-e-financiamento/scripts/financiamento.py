"""Matemática de financiamento imobiliário: taxa equivalente e cronogramas SAC e PRICE.

Funções puras, sem I/O, usadas por ``alugar_vs_financiar.py`` e
``analise_moradia.py``. Convenção: parcelas postecipadas (juros do mês
cobrados sobre o saldo do início do mês, pagamento no fim).
"""

from __future__ import annotations

import math
from dataclasses import dataclass

# Sistemas de amortização aceitos, já normalizados em maiúsculas.
SISTEMAS = ("SAC", "PRICE")
# Saldo abaixo deste valor conta como quitado (resíduo de ponto flutuante).
EPSILON = 1e-7
# Trava contra laço infinito num cronograma de prazo livre; 600 meses é o maior
# prazo aceito pela CLI, então 10 000 só é atingido por entrada inconsistente.
MAX_PARCELAS = 10_000


class ErroEntrada(ValueError):
    """Entrada inválida; a CLI a converte em mensagem em stderr e código de saída 2."""


@dataclass(frozen=True, slots=True)
class Parcela:
    """Uma linha do cronograma de pagamento.

    Attributes:
        mes: Número da parcela, a partir de 1.
        prestacao: Juros + amortização do mês, sem seguros e taxas.
        juros: Juros cobrados sobre o saldo do início do mês.
        amortizacao: Parte da prestação que reduz o saldo.
        saldo: Saldo devedor após o pagamento; zero na última parcela.
        seguro_taxas: Valor fixo mensal de seguros (MIP, DFI) e taxa de administração.
    """

    mes: int
    prestacao: float
    juros: float
    amortizacao: float
    saldo: float
    seguro_taxas: float = 0.0

    @property
    def total(self) -> float:
        """Desembolso do mês: prestação mais seguros e taxas."""
        return self.prestacao + self.seguro_taxas


def taxa_mensal_equivalente(anual_pct: float) -> float:
    """Converte taxa efetiva anual em % para a taxa mensal equivalente em fração.

    Usa capitalização composta, ``(1 + a)^(1/12) − 1``: 12% a.a. viram
    0,9489% a.m., não 1%. Dividir por 12 superestimaria a taxa efetiva.

    Args:
        anual_pct: Taxa efetiva anual em %; precisa ser maior que −100.

    Returns:
        Taxa mensal como fração (0,01 = 1% a.m.).

    Raises:
        ErroEntrada: Se ``anual_pct`` for menor ou igual a −100.
    """
    if anual_pct <= -100:
        raise ErroEntrada("taxa anual deve ser maior que -100%")
    return (1 + anual_pct / 100) ** (1 / 12) - 1


def parcela_price(principal: float, taxa: float, meses: int) -> float:
    """Calcula a prestação constante da Tabela Price: ``P·i / (1 − (1+i)^−n)``.

    Args:
        principal: Valor financiado, maior ou igual a zero.
        taxa: Taxa mensal em fração; zero cai no caso ``P / n``.
        meses: Número de parcelas, maior que zero.

    Returns:
        Prestação mensal sem seguros.
    """
    if taxa == 0:
        return principal / meses
    return principal * taxa / (1 - (1 + taxa) ** -meses)


def _validar_sistema(sistema: str) -> str:
    """Normaliza o sistema para maiúsculas e rejeita valores fora de SAC/PRICE."""
    normalizado = sistema.upper()
    if normalizado not in SISTEMAS:
        raise ErroEntrada(f"sistema deve ser SAC ou PRICE (recebido: {sistema!r})")
    return normalizado


def cronograma(
    principal: float, taxa: float, meses: int, sistema: str, seguro_taxas: float = 0.0
) -> list[Parcela]:
    """Gera o cronograma completo de um financiamento SAC ou PRICE.

    SAC amortiza ``principal / meses`` todo mês (parcela decrescente); PRICE
    mantém a prestação constante. A última parcela absorve o resíduo de ponto
    flutuante, então o saldo final é exatamente zero.

    Args:
        principal: Valor financiado; zero gera parcelas zeradas.
        taxa: Taxa mensal em fração.
        meses: Prazo em meses, maior que zero.
        sistema: ``"SAC"`` ou ``"PRICE"``, sem diferenciar maiúsculas.
        seguro_taxas: Valor mensal fixo somado ao desembolso, sem afetar o saldo.

    Returns:
        Uma ``Parcela`` por mês, na ordem.

    Raises:
        ErroEntrada: Sistema desconhecido ou prazo não positivo.
    """
    sistema = _validar_sistema(sistema)
    if meses <= 0:
        raise ErroEntrada("prazo deve ter ao menos 1 mês")
    amortizacao_sac = principal / meses
    prestacao_price = parcela_price(principal, taxa, meses)
    saldo = principal
    parcelas: list[Parcela] = []
    for mes in range(1, meses + 1):
        juros = saldo * taxa
        amortizacao = amortizacao_sac if sistema == "SAC" else prestacao_price - juros
        if mes == meses:
            amortizacao = saldo
        saldo -= amortizacao
        parcelas.append(Parcela(mes, juros + amortizacao, juros, amortizacao, max(saldo, 0.0), seguro_taxas))
    return parcelas


def cronograma_prazo_reduzido(principal: float, taxa: float, sistema: str, referencia: float) -> list[Parcela]:
    """Gera o cronograma após amortização extra no modo "reduzir prazo".

    O banco mantém a grandeza de referência e encurta o prazo: no PRICE a
    prestação continua a mesma; no SAC, a amortização mensal. A última parcela
    é menor, cobrindo só o saldo restante.

    Args:
        principal: Saldo após a amortização extra; zero ou menos gera lista vazia.
        taxa: Taxa mensal em fração.
        sistema: ``"SAC"`` ou ``"PRICE"``.
        referencia: Prestação (PRICE) ou amortização mensal (SAC) a manter.

    Returns:
        Parcelas até a quitação.

    Raises:
        ErroEntrada: Sistema desconhecido, ou referência que não amortiza
            (prestação PRICE menor ou igual aos juros do mês).
    """
    sistema = _validar_sistema(sistema)
    saldo = principal
    parcelas: list[Parcela] = []
    while saldo > EPSILON:
        if len(parcelas) >= MAX_PARCELAS:
            raise ErroEntrada("cronograma não converge: a prestação não amortiza o saldo")
        juros = saldo * taxa
        amortizacao = referencia if sistema == "SAC" else referencia - juros
        if amortizacao <= 0:
            raise ErroEntrada("a prestação de referência não cobre os juros do mês")
        amortizacao = min(amortizacao, saldo)
        saldo -= amortizacao
        parcelas.append(Parcela(len(parcelas) + 1, juros + amortizacao, juros, amortizacao, max(saldo, 0.0)))
    return parcelas


def prazo_price_reduzido(principal: float, taxa: float, prestacao: float) -> int:
    """Número de parcelas PRICE para quitar ``principal`` com ``prestacao`` fixa.

    Forma fechada ``ceil(−ln(1 − P·i/PMT) / ln(1+i))``; serve de conferência
    para ``cronograma_prazo_reduzido`` nos testes.

    Args:
        principal: Saldo a quitar, maior que zero.
        taxa: Taxa mensal em fração.
        prestacao: Prestação fixa, maior que os juros do primeiro mês.

    Returns:
        Quantidade inteira de parcelas, arredondada para cima.

    Raises:
        ErroEntrada: Se a prestação não cobrir os juros do primeiro mês.
    """
    if taxa == 0:
        return math.ceil(principal / prestacao - EPSILON)
    razao = 1 - principal * taxa / prestacao
    if razao <= 0:
        raise ErroEntrada("a prestação não cobre os juros do mês")
    return math.ceil(-math.log(razao) / math.log(1 + taxa) - EPSILON)


def total_juros(parcelas: list[Parcela]) -> float:
    """Soma os juros de um cronograma; zero para lista vazia."""
    return sum(p.juros for p in parcelas)
