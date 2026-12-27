#!/usr/bin/env python3
"""Simula, mês a mês, a quitação de dívidas pelas estratégias avalanche e bola de neve.

Cada mês aplica os juros sobre o saldo, paga os mínimos e direciona todo o
excedente do orçamento para a dívida-alvo da estratégia. Como o orçamento é
fixo, a parcela de uma dívida quitada passa a compor o excedente dos meses
seguintes (efeito cascata) sem nenhuma regra extra.

Uso:
    python3 quitacao_dividas.py dividas.json --orcamento 2500 --estrategia ambas
    python3 quitacao_dividas.py dividas.json --orcamento 2500 --json

O arquivo de entrada é uma lista JSON de objetos
``{"nome", "saldo", "juros_mensal_pct", "parcela_minima"}``.

Saída: código 0 em sucesso; 2 para entrada inválida (mensagem em stderr).
"""

from __future__ import annotations

import argparse
import json
import sys
from dataclasses import dataclass, field
from pathlib import Path

# validar_dividas é reexportado para que testes e chamadores usem um só módulo.
from dividas import SALDO_MAXIMO, Divida, ErroEntrada, carregar_dividas, ler_numero, validar_dividas  # noqa: F401

# Resíduo de ponto flutuante abaixo deste valor conta como saldo zerado.
EPSILON = 1e-6
MAX_MESES_LIMITE = 1200
ESTRATEGIAS = ("avalanche", "bola-de-neve")


@dataclass(slots=True)
class _EstadoDivida:
    """Saldo corrente de uma dívida durante a simulação; mutável por design."""

    nome: str
    saldo: float
    taxa: float
    minimo: float
    ordem_entrada: int
    mes_quitacao: int | None = None


@dataclass(slots=True)
class ResultadoEstrategia:
    """Resultado de uma simulação completa para uma estratégia.

    Attributes:
        estrategia: ``"avalanche"`` ou ``"bola-de-neve"``.
        quitou: Verdadeiro quando todas as dívidas zeraram dentro de ``max_meses``.
        meses: Meses até a última quitação; ``None`` quando ``quitou`` é falso.
        total_juros: Juros acumulados no período simulado, em reais.
        total_pago: Soma de todos os pagamentos feitos, em reais.
        quitacoes: Ordem de quitação, como dicts ``{"nome", "mes"}``.
        saldo_restante: Saldo somado ao fim da simulação; zero quando quitou.
    """

    estrategia: str
    quitou: bool
    meses: int | None
    total_juros: float
    total_pago: float
    quitacoes: list[dict[str, object]] = field(default_factory=list)
    saldo_restante: float = 0.0


def alertas_iniciais(dividas: list[Divida], orcamento: float) -> list[str]:
    """Lista os problemas visíveis antes de simular: orçamento curto e amortização negativa.

    Args:
        dividas: Dívidas validadas, no estado inicial.
        orcamento: Valor mensal total destinado às dívidas.

    Returns:
        Mensagens em pt-BR; lista vazia quando não há alerta.
    """
    alertas: list[str] = []
    soma_minimos = sum(d.parcela_minima for d in dividas)
    if orcamento + EPSILON < soma_minimos:
        alertas.append(
            f"orçamento ({_reais(orcamento)}) menor que a soma dos mínimos ({_reais(soma_minimos)}): "
            "algum mínimo ficará sem pagamento e a dívida correspondente entra em atraso"
        )
    for divida in dividas:
        juros_mes = divida.saldo * divida.juros_mensal_pct / 100
        if divida.parcela_minima <= juros_mes:
            alertas.append(
                f"{divida.nome}: mínimo ({_reais(divida.parcela_minima)}) não cobre os juros do mês "
                f"({_reais(juros_mes)}); pagando só o mínimo o saldo não cai ou cresce"
            )
    return alertas


def _ordenar(ativas: list[_EstadoDivida], estrategia: str) -> list[_EstadoDivida]:
    """Ordena dívidas ativas pela prioridade da estratégia; o primeiro item é o alvo."""
    if estrategia == "avalanche":
        return sorted(ativas, key=lambda e: (-e.taxa, e.saldo, e.ordem_entrada))
    # Bola de neve reordena pelo saldo corrente, então uma dívida que cresce por
    # amortização negativa pode perder prioridade ao longo da simulação.
    return sorted(ativas, key=lambda e: (e.saldo, -e.taxa, e.ordem_entrada))


def simular(dividas: list[Divida], orcamento: float, estrategia: str, max_meses: int) -> ResultadoEstrategia:
    """Simula a quitação mês a mês para uma estratégia.

    Ordem dentro de cada mês: juros sobre o saldo, mínimos na ordem de prioridade
    e excedente para o alvo; o que sobrar de um alvo quitado passa ao seguinte.
    Juros são cobrados antes do pagamento, como numa parcela postecipada, então
    uma dívida única paga com a parcela Price quita exatamente no prazo Price.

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
        _EstadoDivida(d.nome, d.saldo, d.juros_mensal_pct / 100, d.parcela_minima, i)
        for i, d in enumerate(dividas)
    ]
    resultado = ResultadoEstrategia(estrategia=estrategia, quitou=False, meses=None, total_juros=0.0, total_pago=0.0)
    mes = 0
    while mes < max_meses and any(e.mes_quitacao is None for e in estados):
        mes += 1
        ativas = [e for e in estados if e.mes_quitacao is None]
        for estado in ativas:
            juros = estado.saldo * estado.taxa
            estado.saldo += juros
            resultado.total_juros += juros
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


def _reais(valor: float) -> str:
    """Formata um valor em reais no padrão brasileiro (``R$ 1.234,56``; negativo ``-R$ 1,00``)."""
    texto = f"{abs(valor):,.2f}".replace(",", "_").replace(".", ",").replace("_", ".")
    sinal = "-" if round(valor, 2) < 0 else ""
    return f"{sinal}R$ {texto}"


def _resultado_para_dict(resultado: ResultadoEstrategia, max_meses: int) -> dict[str, object]:
    """Serializa um resultado com valores arredondados a centavos e alerta de prazo."""
    alertas = []
    if not resultado.quitou:
        alertas.append(f"não quita dentro de {max_meses} meses")
    return {
        "estrategia": resultado.estrategia,
        "quitou": resultado.quitou,
        "meses": resultado.meses,
        "total_juros": round(resultado.total_juros, 2),
        "total_pago": round(resultado.total_pago, 2),
        "saldo_restante": round(resultado.saldo_restante, 2),
        "quitacoes": resultado.quitacoes,
        "alertas": alertas,
    }


def _texto(relatorio: dict[str, object]) -> str:
    """Renderiza o relatório como texto legível em pt-BR."""
    linhas: list[str] = []
    for alerta in relatorio["alertas"]:
        linhas.append(f"ALERTA: {alerta}")
    for item in relatorio["estrategias"]:
        linhas.append("")
        linhas.append(f"== Estratégia: {item['estrategia']} ==")
        if item["quitou"]:
            linhas.append(f"Meses até quitar: {item['meses']}")
        else:
            linhas.append(f"ALERTA: {item['alertas'][0]}; saldo restante {_reais(item['saldo_restante'])}")
        linhas.append(f"Total de juros pagos: {_reais(item['total_juros'])}")
        linhas.append(f"Total pago: {_reais(item['total_pago'])}")
        for posicao, quitacao in enumerate(item["quitacoes"], start=1):
            linhas.append(f"  {posicao}. {quitacao['nome']} quitada no mês {quitacao['mes']}")
    comparacao = relatorio.get("comparacao")
    if comparacao:
        linhas.append("")
        linhas.append("== Comparação ==")
        linhas.append(f"Juros economizados pela avalanche: {_reais(comparacao['juros_economizados_avalanche'])}")
        if comparacao["meses_a_menos_avalanche"] is not None:
            linhas.append(f"Meses a menos com a avalanche: {comparacao['meses_a_menos_avalanche']}")
    return "\n".join(linhas).lstrip("\n")


def construir_parser() -> argparse.ArgumentParser:
    """Monta o parser da CLI com flags e ajuda em pt-BR."""
    parser = argparse.ArgumentParser(
        description="Compara avalanche e bola de neve na quitação de dívidas, simulando mês a mês.",
    )
    parser.add_argument("arquivo", type=Path, help="JSON com lista de {nome, saldo, juros_mensal_pct, parcela_minima}")
    parser.add_argument("--orcamento", type=float, required=True, help="valor mensal total destinado às dívidas (R$)")
    parser.add_argument(
        "--estrategia", choices=(*ESTRATEGIAS, "ambas"), default="ambas", help="estratégia a simular (padrão: ambas)"
    )
    parser.add_argument("--max-meses", type=int, default=600, help="limite de meses simulados (padrão: 600)")
    parser.add_argument("--json", action="store_true", help="emite o relatório em JSON")
    return parser


def main(argv: list[str] | None = None) -> int:
    """Executa a CLI e imprime o relatório em texto ou JSON.

    Args:
        argv: Argumentos sem o nome do programa; ``None`` usa ``sys.argv``.

    Returns:
        0 em sucesso; 2 para entrada inválida, com a mensagem em stderr.

    Raises:
        SystemExit: Código 2 quando o argparse rejeita flags (ausentes ou malformadas).
    """
    args = construir_parser().parse_args(argv)
    try:
        orcamento = ler_numero(args.orcamento, "--orcamento", 0.0, SALDO_MAXIMO)
        if orcamento <= 0:
            raise ErroEntrada("--orcamento deve ser maior que zero")
        if not 1 <= args.max_meses <= MAX_MESES_LIMITE:
            raise ErroEntrada(f"--max-meses deve estar entre 1 e {MAX_MESES_LIMITE}")
        dividas = carregar_dividas(args.arquivo)
    except ErroEntrada as erro:
        print(f"erro: {erro}", file=sys.stderr)
        return 2
    estrategias = ESTRATEGIAS if args.estrategia == "ambas" else (args.estrategia,)
    resultados = {nome: simular(dividas, orcamento, nome, args.max_meses) for nome in estrategias}
    relatorio: dict[str, object] = {
        "alertas": alertas_iniciais(dividas, orcamento),
        "estrategias": [_resultado_para_dict(r, args.max_meses) for r in resultados.values()],
    }
    if len(resultados) == 2:
        relatorio["comparacao"] = comparar(resultados["avalanche"], resultados["bola-de-neve"])
    if args.json:
        print(json.dumps(relatorio, ensure_ascii=False, indent=2))
    else:
        print(_texto(relatorio))
    return 0


if __name__ == "__main__":
    sys.exit(main())
