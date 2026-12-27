#!/usr/bin/env python3
"""Calcula o patrimônio-alvo de independência financeira e o tempo para atingi-lo.

Patrimônio-alvo = (gasto × (1 + margem) − renda passiva) × 12 ÷ taxa de
retirada. O tempo vem de uma simulação mensal com aportes no fim de cada mês
e retorno real composto (taxa mensal equivalente ao retorno anual).

Todos os valores são em moeda de hoje: o retorno informado deve ser real
(acima da inflação), por isso gasto e aporte não são reajustados.

Uso:
    python3 independencia_financeira.py --gasto-mensal 8000 --patrimonio-atual 150000 \\
        --aporte-mensal 3000 --retorno-real-anual-pct 4 --json

Saída: código 0 em sucesso; 2 para entrada inválida (mensagem em stderr).
"""

from __future__ import annotations

import argparse
import json
import math
import sys

# Horizonte máximo da simulação; além disso o plano é tratado como inatingível.
LIMITE_MESES = 100 * 12
# Linhas da grade de sensibilidade: taxas de retirada anual em %.
TAXAS_RETIRADA_SENSIBILIDADE = (3.0, 3.5, 4.0, 5.0, 6.0)
# Colunas da grade: retorno real central ± este passo, em pontos percentuais.
PASSO_RETORNO_PP = 2.0
# Teto de sanidade, em reais, para gasto, patrimônio, aporte e renda passiva.
VALOR_MAXIMO = 1e12


class ErroEntrada(ValueError):
    """Entrada inválida; a CLI a converte em mensagem em stderr e código de saída 2."""


def patrimonio_alvo(gasto_mensal: float, margem_pct: float, taxa_retirada_pct: float, renda_passiva: float = 0.0) -> float:
    """Calcula o patrimônio que sustenta o gasto pela taxa de retirada anual.

    Args:
        gasto_mensal: Gasto mensal atual, maior que zero.
        margem_pct: Folga sobre o gasto, em %.
        taxa_retirada_pct: Retirada anual segura em %, maior que zero.
        renda_passiva: Renda mensal que já cobre parte do gasto (aluguel, INSS).

    Returns:
        Patrimônio-alvo; zero quando a renda passiva já cobre o gasto com margem.
    """
    necessidade_mensal = max(gasto_mensal * (1 + margem_pct / 100) - renda_passiva, 0.0)
    return necessidade_mensal * 12 / (taxa_retirada_pct / 100)


def meses_ate_alvo(alvo: float, patrimonio: float, aporte: float, retorno_real_anual_pct: float) -> int | None:
    """Conta os meses até o patrimônio alcançar o alvo, com rendimento antes do aporte.

    Equivale a resolver ``P·(1+r)^n + A·((1+r)^n − 1)/r ≥ alvo``; a simulação
    cobre também retorno zero ou negativo, onde a forma fechada degenera.

    Args:
        alvo: Patrimônio-alvo.
        patrimonio: Patrimônio atual investido.
        aporte: Aporte mensal no fim de cada mês.
        retorno_real_anual_pct: Retorno real anual efetivo em %.

    Returns:
        Meses (0 se o alvo já foi atingido) ou ``None`` se não atingir em 100 anos.
    """
    if patrimonio >= alvo:
        return 0
    taxa = (1 + retorno_real_anual_pct / 100) ** (1 / 12) - 1
    for mes in range(1, LIMITE_MESES + 1):
        patrimonio = patrimonio * (1 + taxa) + aporte
        if patrimonio >= alvo:
            return mes
    return None


def tabela_sensibilidade(
    gasto_mensal: float, margem_pct: float, renda_passiva: float, patrimonio: float, aporte: float, retorno_pct: float
) -> list[dict[str, object]]:
    """Monta a grade taxa de retirada × retorno real (±2 p.p.) com alvo e meses.

    Args:
        gasto_mensal: Gasto mensal atual.
        margem_pct: Folga sobre o gasto, em %.
        renda_passiva: Renda mensal que abate o gasto.
        patrimonio: Patrimônio atual.
        aporte: Aporte mensal.
        retorno_pct: Retorno real anual central, em %.

    Returns:
        Uma linha por taxa de ``TAXAS_RETIRADA_SENSIBILIDADE``, com
        ``taxa_retirada_pct``, ``alvo`` e ``meses_por_retorno`` (chave = retorno
        em % como texto, de ``-2 p.p.`` a ``+2 p.p.``); um prazo nulo significa
        que o alvo não é atingido em 100 anos.
    """
    retornos = (retorno_pct - PASSO_RETORNO_PP, retorno_pct, retorno_pct + PASSO_RETORNO_PP)
    linhas = []
    for taxa in TAXAS_RETIRADA_SENSIBILIDADE:
        alvo = patrimonio_alvo(gasto_mensal, margem_pct, taxa, renda_passiva)
        linhas.append(
            {
                "taxa_retirada_pct": taxa,
                "alvo": round(alvo, 2),
                "meses_por_retorno": {f"{r:g}": meses_ate_alvo(alvo, patrimonio, aporte, r) for r in retornos},
            }
        )
    return linhas


def _faixa(valor: float, nome: str, minimo: float, maximo: float, minimo_exclusivo: bool = False) -> float:
    """Exige ``valor`` finito em ``[minimo, maximo]`` (ou ``(minimo, maximo]``).

    Raises:
        ErroEntrada: Valor não finito ou fora da faixa.
    """
    abaixo = valor <= minimo if minimo_exclusivo else valor < minimo
    if not math.isfinite(valor) or abaixo or valor > maximo:
        simbolo = "maior que" if minimo_exclusivo else "no mínimo"
        raise ErroEntrada(f"{nome} deve ser {simbolo} {minimo:g} e no máximo {maximo:g} (recebido: {valor:g})")
    return valor


def _reais(valor: float) -> str:
    """Formata um valor em reais no padrão brasileiro (``R$ 1.234,56``; negativo ``-R$ 1,00``)."""
    texto = f"{abs(valor):,.2f}".replace(",", "_").replace(".", ",").replace("_", ".")
    sinal = "-" if round(valor, 2) < 0 else ""
    return f"{sinal}R$ {texto}"


def _prazo(meses: int | None) -> str:
    """Descreve meses como "X anos e Y meses"; "nunca (> 100 anos)" para ``None``."""
    if meses is None:
        return "nunca (> 100 anos)"
    anos, resto = divmod(meses, 12)
    return f"{anos} {'ano' if anos == 1 else 'anos'} e {resto} {'mês' if resto == 1 else 'meses'}"


def construir_parser() -> argparse.ArgumentParser:
    """Monta o parser da CLI com flags e ajuda em pt-BR."""
    parser = argparse.ArgumentParser(description="Patrimônio-alvo de independência financeira e tempo até atingi-lo.")
    parser.add_argument("--gasto-mensal", type=float, required=True, help="gasto mensal atual (R$)")
    parser.add_argument("--margem-pct", type=float, default=20.0, help="folga sobre o gasto (%%; padrão: 20)")
    parser.add_argument("--taxa-retirada-pct", type=float, default=4.0, help="retirada anual (%%; padrão: 4)")
    parser.add_argument("--patrimonio-atual", type=float, required=True, help="patrimônio investido hoje (R$)")
    parser.add_argument("--aporte-mensal", type=float, required=True, help="aporte mensal (R$)")
    parser.add_argument("--retorno-real-anual-pct", type=float, required=True, help="retorno real anual esperado (%%)")
    parser.add_argument("--renda-passiva-mensal", type=float, default=0.0, help="aluguel, INSS etc. a abater (R$)")
    parser.add_argument("--json", action="store_true", help="emite o resultado em JSON")
    return parser


def main(argv: list[str] | None = None) -> int:
    """Calcula alvo, prazo e sensibilidade e imprime em texto ou JSON.

    Args:
        argv: Argumentos sem o nome do programa; ``None`` usa ``sys.argv``.

    Returns:
        0 em sucesso; 2 para entrada inválida, com a mensagem em stderr.

    Raises:
        SystemExit: Código 2 quando o argparse rejeita flags ausentes ou malformadas.
    """
    args = construir_parser().parse_args(argv)
    try:
        gasto = _faixa(args.gasto_mensal, "--gasto-mensal", 0, VALOR_MAXIMO, minimo_exclusivo=True)
        margem = _faixa(args.margem_pct, "--margem-pct", 0, 200)
        # Retiradas acima de 20% a.a. esgotam qualquer carteira realista; quase
        # sempre indicam o valor mensal digitado no campo anual.
        retirada = _faixa(args.taxa_retirada_pct, "--taxa-retirada-pct", 0, 20, minimo_exclusivo=True)
        patrimonio = _faixa(args.patrimonio_atual, "--patrimonio-atual", 0, VALOR_MAXIMO)
        aporte = _faixa(args.aporte_mensal, "--aporte-mensal", 0, VALOR_MAXIMO)
        retorno = _faixa(args.retorno_real_anual_pct, "--retorno-real-anual-pct", -20, 30)
        renda = _faixa(args.renda_passiva_mensal, "--renda-passiva-mensal", 0, VALOR_MAXIMO)
    except ErroEntrada as erro:
        print(f"erro: {erro}", file=sys.stderr)
        return 2
    alvo = patrimonio_alvo(gasto, margem, retirada, renda)
    meses = meses_ate_alvo(alvo, patrimonio, aporte, retorno)
    alertas = []
    if meses is None:
        alertas.append("com este aporte e retorno o patrimônio-alvo não é atingido em 100 anos")
    relatorio = {
        "patrimonio_alvo": round(alvo, 2),
        "meses": meses,
        "anos": None if meses is None else round(meses / 12, 2),
        "sensibilidade": tabela_sensibilidade(gasto, margem, renda, patrimonio, aporte, retorno),
        "alertas": alertas,
    }
    if args.json:
        print(json.dumps(relatorio, ensure_ascii=False, indent=2))
        return 0
    for alerta in alertas:
        print(f"ALERTA: {alerta}")
    print(f"Patrimônio-alvo: {_reais(alvo)}")
    print(f"Tempo até o alvo: {_prazo(meses)}")
    print("")
    retornos = list(relatorio["sensibilidade"][0]["meses_por_retorno"])
    print("Sensibilidade (retirada × retorno real a.a.):")
    print("  retirada  alvo                " + "".join(f"{r.replace('.', ',') + '%':>22}" for r in retornos))
    for linha in relatorio["sensibilidade"]:
        prazos = "".join(f"{_prazo(m):>22}" for m in linha["meses_por_retorno"].values())
        taxa = f"{linha['taxa_retirada_pct']:.1f}".replace(".", ",")
        print(f"  {taxa:>7}%  {_reais(linha['alvo']):<20}{prazos}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
