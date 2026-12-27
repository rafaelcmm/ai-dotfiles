#!/usr/bin/env python3
"""CLI de decisões de moradia: cronograma SAC/PRICE, alugar vs. financiar e amortizar vs. investir.

Subcomandos:
    tabela     cronograma de um financiamento (resumo; --csv grava todas as parcelas)
    comparar   patrimônio de comprador e inquilino com o mesmo orçamento mensal
    amortizar  amortizar uma sobra no financiamento ou investi-la

Exemplos:
    python3 alugar_vs_financiar.py tabela --valor-financiado 400000 --juros-anual-pct 11 --meses 360 --sistema SAC
    python3 alugar_vs_financiar.py comparar --preco-imovel 500000 --entrada 100000 ... --json

Toda taxa de mercado é parâmetro obrigatório; nada é embutido como projeção.
Saída: código 0 em sucesso; 2 para entrada inválida (mensagem em stderr).
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import sys
from pathlib import Path

from analise_moradia import ParametrosComparacao, amortizar_vs_investir, comparar_aluguel_compra, sensibilidade
from financiamento import ErroEntrada, cronograma, taxa_mensal_equivalente, total_juros

# Tetos de sanidade das flags: valores em reais e prazo de até 50 anos.
VALOR_MAXIMO = 1e10
PRAZO_MAXIMO_MESES = 600


def _faixa(valor: float, nome: str, minimo: float, maximo: float, minimo_exclusivo: bool = False) -> float:
    """Exige ``valor`` finito em ``[minimo, maximo]`` (ou ``(minimo, maximo]``).

    Args:
        valor: Valor já convertido pelo argparse.
        nome: Flag exibida na mensagem de erro.
        minimo: Limite inferior.
        maximo: Limite superior inclusivo.
        minimo_exclusivo: Rejeita ``valor == minimo`` quando verdadeiro.

    Returns:
        O próprio valor.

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


def _decimal_br(valor: float) -> str:
    """Formata com duas casas e vírgula decimal, para CSV aberto em planilha pt-BR."""
    return f"{valor:.2f}".replace(".", ",")


def executar_tabela(args: argparse.Namespace) -> tuple[dict[str, object], str]:
    """Monta o resumo do cronograma e grava o CSV quando ``--csv`` é informado.

    Args:
        args: Flags do subcomando ``tabela``.

    Returns:
        Par (relatório para JSON, texto legível).

    Raises:
        ErroEntrada: Valores fora da faixa ou falha ao gravar o CSV.
    """
    principal = _faixa(args.valor_financiado, "--valor-financiado", 0, VALOR_MAXIMO, minimo_exclusivo=True)
    juros = _faixa(args.juros_anual_pct, "--juros-anual-pct", 0, 100)
    meses = int(_faixa(args.meses, "--meses", 1, PRAZO_MAXIMO_MESES))
    seguro = _faixa(args.seguro_taxas_mensal, "--seguro-taxas-mensal", 0, VALOR_MAXIMO)
    taxa = taxa_mensal_equivalente(juros)
    parcelas = cronograma(principal, taxa, meses, args.sistema, seguro)
    relatorio = {
        "sistema": args.sistema.upper(),
        "taxa_mensal_pct": round(taxa * 100, 6),
        "primeira_parcela": round(parcelas[0].total, 2),
        "ultima_parcela": round(parcelas[-1].total, 2),
        "total_juros": round(total_juros(parcelas), 2),
        "total_pago": round(sum(p.total for p in parcelas), 2),
    }
    if args.csv:
        try:
            with args.csv.open("x", encoding="utf-8", newline="") as arquivo:
                escritor = csv.writer(arquivo, delimiter=";")
                escritor.writerow(["mes", "prestacao", "juros", "amortizacao", "seguro_taxas", "total", "saldo"])
                for p in parcelas:
                    valores = (p.prestacao, p.juros, p.amortizacao, p.seguro_taxas, p.total, p.saldo)
                    escritor.writerow([p.mes, *(_decimal_br(v) for v in valores)])
        except OSError as erro:
            raise ErroEntrada(f"não foi possível gravar {args.csv}: {erro.strerror}") from erro
        relatorio["csv"] = str(args.csv)
    texto = "\n".join(
        [
            f"Sistema {relatorio['sistema']}, taxa mensal equivalente {relatorio['taxa_mensal_pct']:.4f}%".replace(".", ","),
            f"Primeira parcela: {_reais(relatorio['primeira_parcela'])}",
            f"Última parcela: {_reais(relatorio['ultima_parcela'])}",
            f"Total de juros: {_reais(relatorio['total_juros'])}",
            f"Total pago: {_reais(relatorio['total_pago'])}",
        ]
        + ([f"Cronograma gravado em {args.csv}"] if args.csv else [])
    )
    return relatorio, texto


def executar_comparar(args: argparse.Namespace) -> tuple[dict[str, object], str]:
    """Roda alugar vs. financiar e a sensibilidade ±2 p.p.

    Args:
        args: Flags do subcomando ``comparar``.

    Returns:
        Par (relatório para JSON, texto legível).

    Raises:
        ErroEntrada: Valores fora da faixa ou entrada maior que o preço.
    """
    params = ParametrosComparacao(
        preco_imovel=_faixa(args.preco_imovel, "--preco-imovel", 0, VALOR_MAXIMO, minimo_exclusivo=True),
        entrada=_faixa(args.entrada, "--entrada", 0, VALOR_MAXIMO),
        custos_compra_pct=_faixa(args.custos_compra_pct, "--custos-compra-pct", 0, 20),
        juros_anual_pct=_faixa(args.juros_anual_pct, "--juros-anual-pct", 0, 100),
        meses=int(_faixa(args.meses, "--meses", 1, PRAZO_MAXIMO_MESES)),
        sistema=args.sistema,
        aluguel_inicial=_faixa(args.aluguel_inicial, "--aluguel-inicial", 0, VALOR_MAXIMO, minimo_exclusivo=True),
        reajuste_aluguel_anual_pct=_faixa(args.reajuste_aluguel_anual_pct, "--reajuste-aluguel-anual-pct", -50, 50),
        valorizacao_imovel_anual_pct=_faixa(
            args.valorizacao_imovel_anual_pct, "--valorizacao-imovel-anual-pct", -50, 50
        ),
        rendimento_liquido_anual_pct=_faixa(
            args.rendimento_liquido_anual_pct, "--rendimento-liquido-anual-pct", -50, 100
        ),
        horizonte_anos=int(_faixa(args.horizonte_anos, "--horizonte-anos", 1, 50)),
    )
    resultado = comparar_aluguel_compra(params)
    resultado["sensibilidade"] = sensibilidade(params)
    virada = resultado["mes_virada"]
    linhas = [
        f"Valor financiado: {_reais(resultado['valor_financiado'])}; custos de compra: {_reais(resultado['custos_compra'])}",
        f"Primeira parcela: {_reais(resultado['primeira_parcela'])}",
        f"Patrimônio do comprador em {params.horizonte_anos} anos: {_reais(resultado['patrimonio_comprador'])}",
        f"Patrimônio do inquilino em {params.horizonte_anos} anos: {_reais(resultado['patrimonio_inquilino'])}",
        f"Diferença (comprador − inquilino): {_reais(resultado['diferenca'])}",
        f"Comprador passa a ganhar no mês {virada}" if virada else "Comprador não passa à frente no horizonte",
        "",
        "Sensibilidade (diferença comprador − inquilino):",
        "  valorização  rendimento  diferença",
    ]
    for item in resultado["sensibilidade"]:
        valorizacao = f"{item['valorizacao_pct']:.1f}".replace(".", ",")
        rendimento = f"{item['rendimento_pct']:.1f}".replace(".", ",")
        linhas.append(f"  {valorizacao:>10}%  {rendimento:>9}%  {_reais(item['diferenca'])}")
    return resultado, "\n".join(linhas)


def executar_amortizar(args: argparse.Namespace) -> tuple[dict[str, object], str]:
    """Roda amortizar vs. investir e explica a decisão pela regra do spread.

    Args:
        args: Flags do subcomando ``amortizar``.

    Returns:
        Par (relatório para JSON, texto legível).

    Raises:
        ErroEntrada: Valores fora da faixa ou extra maior que o saldo.
    """
    resultado = amortizar_vs_investir(
        saldo=_faixa(args.saldo_devedor, "--saldo-devedor", 0, VALOR_MAXIMO, minimo_exclusivo=True),
        juros_anual_pct=_faixa(args.juros_anual_pct, "--juros-anual-pct", 0, 100),
        meses=int(_faixa(args.meses_restantes, "--meses-restantes", 1, PRAZO_MAXIMO_MESES)),
        sistema=args.sistema,
        valor_extra=_faixa(args.valor_extra, "--valor-extra", 0, VALOR_MAXIMO, minimo_exclusivo=True),
        rendimento_anual_pct=_faixa(args.rendimento_liquido_anual_pct, "--rendimento-liquido-anual-pct", -50, 100),
        modo=args.modo,
    )
    explicacao = {
        "amortizar": "CET acima do rendimento líquido: amortizar rende mais que investir",
        "investir": "rendimento líquido acima do CET: investir rende mais que amortizar",
        "indiferente": "CET igual ao rendimento líquido: os caminhos se equivalem",
    }[resultado["decisao"]]
    texto = "\n".join(
        [
            f"Parcela atual: {_reais(resultado['parcela_atual'])}; nova: {_reais(resultado['nova_primeira_parcela'])}",
            f"Prazo: {resultado['prazo_atual_meses']} → {resultado['prazo_novo_meses']} meses",
            f"Juros economizados ao amortizar: {_reais(resultado['juros_economizados'])}",
            f"Rendimento líquido investindo no mesmo prazo: {_reais(resultado['rendimento_investimento'])}",
            f"Valor futuro amortizando (economias reinvestidas): {_reais(resultado['valor_futuro_amortizando'])}",
            f"Valor futuro investindo: {_reais(resultado['valor_futuro_investindo'])}",
            f"Spread (CET − rendimento): {resultado['spread_pp']:+.2f} p.p. → {resultado['decisao'].upper()}".replace(".", ",", 1),
            explicacao,
        ]
    )
    return resultado, texto


def construir_parser() -> argparse.ArgumentParser:
    """Monta o parser com os três subcomandos e ajuda em pt-BR."""
    parser = argparse.ArgumentParser(description="Calculadoras de moradia: financiamento, aluguel e amortização.")
    comum = argparse.ArgumentParser(add_help=False)
    comum.add_argument("--json", action="store_true", help="emite o resultado em JSON")
    sub = parser.add_subparsers(dest="comando", required=True, metavar="{tabela,comparar,amortizar}")
    sistema = {"type": str.upper, "choices": ("SAC", "PRICE"), "required": True, "help": "sistema de amortização"}

    tabela = sub.add_parser("tabela", parents=[comum], help="cronograma SAC ou PRICE")
    tabela.add_argument("--valor-financiado", type=float, required=True, help="valor financiado (R$)")
    tabela.add_argument("--juros-anual-pct", type=float, required=True, help="taxa efetiva anual (%%)")
    tabela.add_argument("--meses", type=int, required=True, help="prazo em meses")
    tabela.add_argument("--sistema", **sistema)
    tabela.add_argument("--seguro-taxas-mensal", type=float, default=0.0, help="seguros + taxas fixos por mês (R$)")
    tabela.add_argument("--csv", type=Path, help="grava o cronograma completo neste arquivo novo (; e vírgula decimal); falha se o arquivo já existir")
    tabela.set_defaults(executar=executar_tabela)

    comparar = sub.add_parser("comparar", parents=[comum], help="alugar e investir vs. financiar")
    for flag, ajuda in (
        ("--preco-imovel", "preço do imóvel (R$)"),
        ("--entrada", "entrada paga à vista (R$)"),
        ("--custos-compra-pct", "ITBI + cartório + registro (%% do preço)"),
        ("--juros-anual-pct", "taxa efetiva anual do financiamento (%%)"),
        ("--aluguel-inicial", "aluguel mensal no primeiro ano (R$)"),
        ("--reajuste-aluguel-anual-pct", "reajuste anual do aluguel (%%)"),
        ("--valorizacao-imovel-anual-pct", "valorização anual do imóvel (%%)"),
        ("--rendimento-liquido-anual-pct", "rendimento anual líquido do investimento alternativo (%%)"),
    ):
        comparar.add_argument(flag, type=float, required=True, help=ajuda)
    comparar.add_argument("--meses", type=int, required=True, help="prazo do financiamento em meses")
    comparar.add_argument("--sistema", **sistema)
    comparar.add_argument("--horizonte-anos", type=int, required=True, help="anos simulados")
    comparar.set_defaults(executar=executar_comparar)

    amortizar = sub.add_parser("amortizar", parents=[comum], help="amortizar vs. investir uma sobra")
    amortizar.add_argument("--saldo-devedor", type=float, required=True, help="saldo devedor atual (R$)")
    amortizar.add_argument("--juros-anual-pct", type=float, required=True, help="CET efetivo anual (%%)")
    amortizar.add_argument("--meses-restantes", type=int, required=True, help="parcelas restantes")
    amortizar.add_argument("--sistema", **sistema)
    amortizar.add_argument("--valor-extra", type=float, required=True, help="sobra disponível (R$)")
    amortizar.add_argument(
        "--rendimento-liquido-anual-pct", type=float, required=True, help="rendimento anual líquido (%%)"
    )
    amortizar.add_argument("--modo", choices=("prazo", "parcela"), required=True, help="reduzir prazo ou parcela")
    amortizar.set_defaults(executar=executar_amortizar)
    return parser


def main(argv: list[str] | None = None) -> int:
    """Executa o subcomando escolhido e imprime texto ou JSON.

    Args:
        argv: Argumentos sem o nome do programa; ``None`` usa ``sys.argv``.

    Returns:
        0 em sucesso; 2 para entrada inválida, com a mensagem em stderr.

    Raises:
        SystemExit: Código 2 quando o argparse rejeita flags ausentes ou malformadas.
    """
    args = construir_parser().parse_args(argv)
    try:
        relatorio, texto = args.executar(args)
    except ErroEntrada as erro:
        print(f"erro: {erro}", file=sys.stderr)
        return 2
    print(json.dumps(relatorio, ensure_ascii=False, indent=2) if args.json else texto)
    return 0


if __name__ == "__main__":
    sys.exit(main())
