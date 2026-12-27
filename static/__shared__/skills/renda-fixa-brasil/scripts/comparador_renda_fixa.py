#!/usr/bin/env python3
"""Compara ofertas de renda fixa brasileira (pós CDI, prefixadas, IPCA+) pelo rendimento líquido.

Cada ``--oferta`` tem o formato ``"nome;tipo;taxa;prazo_dias;tributacao"``:

- tipo ``cdi``: taxa = % do CDI (ex.: 110); ``pre``: taxa = % a.a.;
  ``ipca``: taxa = spread % a.a. sobre o IPCA.
- tributacao ``regressiva``, ``isento`` ou ``aliquota:<pct>``.

CDI e IPCA são projeções informadas pelo usuário (``--cdi-anual-pct``,
``--ipca-anual-pct``), obrigatórias só quando alguma oferta as usa. Nenhum
número de mercado é embutido.

Tabela regressiva de IR padrão (Lei 11.033/2004, art. 1º), aplicada sobre o
rendimento no vencimento: 22,5% até 180 dias; 20% de 181 a 360; 17,5% de 361
a 720; 15% acima de 720. Reverificar em regras-financeiras-vigentes-br antes de
usar. IOF regressivo (resgates com menos de 30 dias) não é modelado.

Uso:
    python3 comparador_renda_fixa.py --cdi-anual-pct 10.5 \\
        --oferta "CDB X;cdi;110;720;regressiva" --oferta "LCI Y;cdi;92;720;isento" --json

Saída: código 0 em sucesso; 2 para entrada inválida (mensagem em stderr).
"""

from __future__ import annotations

import argparse
import json
import sys

# Oferta, ErroEntrada e parse_oferta são reexportados para que testes e chamadores usem um só módulo.
from oferta_renda_fixa import ErroEntrada, Oferta, aliquota_regressiva_pct, ler_numero, parse_oferta  # noqa: F401

# CDI é uma taxa diária capitalizada por dia útil; o mercado usa 252 dias úteis
# por ano. Prazos de oferta chegam em dias corridos, anualizados por 365.
DIAS_UTEIS_ANO = 252
DIAS_CORRIDOS_ANO = 365


def _taxa_cdi_percentual(percentual: float, cdi: float) -> float:
    """Taxa anual efetiva de ``percentual``% do CDI, aplicado sobre a taxa diária.

    O percentual multiplica o CDI diário e não o anual: 110% de 10% a.a. dá
    ≈ 11,05% a.a., não 11%. É a convenção dos títulos pós-fixados no Brasil.
    """
    diaria = (1 + cdi) ** (1 / DIAS_UTEIS_ANO) - 1
    return (1 + percentual / 100 * diaria) ** DIAS_UTEIS_ANO - 1


def _percentual_do_cdi(taxa_anual: float, cdi: float) -> float:
    """Inverso de ``_taxa_cdi_percentual``: quantos % do CDI geram ``taxa_anual``."""
    return ((1 + taxa_anual) ** (1 / DIAS_UTEIS_ANO) - 1) / ((1 + cdi) ** (1 / DIAS_UTEIS_ANO) - 1) * 100


def taxa_bruta_anual(oferta: Oferta, cdi_pct: float | None, ipca_pct: float | None) -> float:
    """Estima a taxa bruta anual efetiva da oferta, em fração.

    Args:
        oferta: Oferta validada.
        cdi_pct: Projeção do CDI em % a.a.; exigida para tipo ``cdi``.
        ipca_pct: Projeção do IPCA em % a.a.; exigida para tipo ``ipca``.

    Returns:
        Taxa anual (0,1 = 10% a.a.). IPCA+ compõe ``(1+IPCA)(1+spread) − 1``.

    Raises:
        ErroEntrada: Projeção exigida ausente.
    """
    if oferta.tipo == "cdi":
        if cdi_pct is None:
            raise ErroEntrada(f"{oferta.nome}: --cdi-anual-pct é obrigatório para ofertas tipo cdi")
        return _taxa_cdi_percentual(oferta.taxa, cdi_pct / 100)
    if oferta.tipo == "ipca":
        if ipca_pct is None:
            raise ErroEntrada(f"{oferta.nome}: --ipca-anual-pct é obrigatório para ofertas tipo ipca")
        return (1 + ipca_pct / 100) * (1 + oferta.taxa / 100) - 1
    return oferta.taxa / 100


def avaliar(
    oferta: Oferta, cdi_pct: float | None, ipca_pct: float | None, valor: float, custodia_pct: float = 0.0
) -> dict[str, object]:
    """Calcula valores bruto e líquido no vencimento e as taxas anuais equivalentes.

    A custódia é descontada da taxa bruta como ``(1+bruta)(1−custódia) − 1`` e o
    IR incide sobre o rendimento já líquido de custódia — aproximação do
    Tesouro Direto; reverificar em regras-financeiras-vigentes-br.

    Args:
        oferta: Oferta validada.
        cdi_pct: Projeção do CDI em % a.a.; também habilita o gross-up para % do CDI.
        ipca_pct: Projeção do IPCA em % a.a.
        valor: Valor aplicado, maior que zero.
        custodia_pct: Taxa de custódia em % a.a. sobre o saldo.

    Returns:
        Dict com taxas anuais (bruta, líquida) em %, valores finais e
        ``cdi_equivalente_bruto_pct``: o % do CDI que um título tributado pela
        tabela regressiva, no mesmo prazo, precisa pagar para igualar o
        líquido desta oferta. ``None`` quando o CDI não foi informado.

    Raises:
        ErroEntrada: Projeção exigida ausente.
    """
    anos = oferta.prazo_dias / DIAS_CORRIDOS_ANO
    bruta = (1 + taxa_bruta_anual(oferta, cdi_pct, ipca_pct)) * (1 - custodia_pct / 100) - 1
    final_bruto = valor * (1 + bruta) ** anos
    rendimento = final_bruto - valor
    # Prejuízo nominal (IPCA negativo, por exemplo) não gera IR a pagar.
    imposto = max(rendimento, 0.0) * oferta.aliquota_ir_pct / 100
    final_liquido = final_bruto - imposto
    liquida = (final_liquido / valor) ** (1 / anos) - 1
    equivalente_cdi = None
    if cdi_pct is not None:
        aliquota_ref = aliquota_regressiva_pct(oferta.prazo_dias) / 100
        ganho_liquido = (1 + liquida) ** anos - 1
        bruta_necessaria = (1 + ganho_liquido / (1 - aliquota_ref)) ** (1 / anos) - 1
        equivalente_cdi = round(_percentual_do_cdi(bruta_necessaria, cdi_pct / 100), 2)
    return {
        "nome": oferta.nome,
        "tipo": oferta.tipo,
        "prazo_dias": oferta.prazo_dias,
        "aliquota_ir_pct": oferta.aliquota_ir_pct,
        "bruta_anual_pct": round(bruta * 100, 4),
        "liquida_anual_pct": round(liquida * 100, 4),
        "valor_final_bruto": round(final_bruto, 2),
        "valor_final_liquido": round(final_liquido, 2),
        "cdi_equivalente_bruto_pct": equivalente_cdi,
    }


def ranquear(resultados: list[dict[str, object]]) -> list[dict[str, object]]:
    """Ordena por taxa líquida anual decrescente e numera ``posicao`` a partir de 1.

    A taxa anualizada é o critério porque os prazos diferem; o valor final
    líquido só é comparável entre ofertas de mesmo prazo.

    Args:
        resultados: Saídas de ``avaliar``; não são alteradas.

    Returns:
        Cópias dos resultados com a chave ``posicao``; lista vazia para entrada vazia.
    """
    ordenados = sorted(resultados, key=lambda r: r["liquida_anual_pct"], reverse=True)
    return [{"posicao": i, **r} for i, r in enumerate(ordenados, start=1)]


def _pct(valor: float | None) -> str:
    """Formata porcentagem com vírgula decimal; ``-`` quando ausente."""
    return "-" if valor is None else f"{valor:.2f}%".replace(".", ",")


def _reais(valor: float) -> str:
    """Formata um valor em reais no padrão brasileiro (``R$ 1.234,56``; negativo ``-R$ 1,00``)."""
    texto = f"{abs(valor):,.2f}".replace(",", "_").replace(".", ",").replace("_", ".")
    sinal = "-" if round(valor, 2) < 0 else ""
    return f"{sinal}R$ {texto}"


def construir_parser() -> argparse.ArgumentParser:
    """Monta o parser da CLI com flags e ajuda em pt-BR."""
    parser = argparse.ArgumentParser(description="Compara ofertas de renda fixa pelo rendimento líquido de IR.")
    parser.add_argument("--oferta", action="append", required=True, help='"nome;tipo;taxa;prazo_dias;tributacao"; repetível')
    parser.add_argument("--cdi-anual-pct", type=float, help="projeção do CDI (%% a.a.); obrigatória para ofertas cdi")
    parser.add_argument("--ipca-anual-pct", type=float, help="projeção do IPCA (%% a.a.); obrigatória para ofertas ipca")
    parser.add_argument("--valor", type=float, default=1000.0, help="valor aplicado (R$; padrão: 1000)")
    parser.add_argument("--custodia-anual-pct", type=float, default=0.0, help="custódia (%% a.a.) aplicada a todas as ofertas; compare o Tesouro em execução separada")
    parser.add_argument("--json", action="store_true", help="emite o resultado em JSON")
    return parser


def main(argv: list[str] | None = None) -> int:
    """Avalia, ranqueia e imprime as ofertas em texto ou JSON.

    Args:
        argv: Argumentos sem o nome do programa; ``None`` usa ``sys.argv``.

    Returns:
        0 em sucesso; 2 para entrada inválida, com a mensagem em stderr.

    Raises:
        SystemExit: Código 2 quando o argparse rejeita flags ausentes ou malformadas.
    """
    args = construir_parser().parse_args(argv)
    try:
        cdi = None if args.cdi_anual_pct is None else ler_numero(str(args.cdi_anual_pct), "--cdi-anual-pct", 0, 100)
        if cdi == 0:
            raise ErroEntrada("--cdi-anual-pct deve ser maior que zero")
        ipca = None if args.ipca_anual_pct is None else ler_numero(str(args.ipca_anual_pct), "--ipca-anual-pct", -10, 100)
        valor = ler_numero(str(args.valor), "--valor", 0, 1e12)
        if valor == 0:
            raise ErroEntrada("--valor deve ser maior que zero")
        custodia = ler_numero(str(args.custodia_anual_pct), "--custodia-anual-pct", 0, 5)
        ofertas = [parse_oferta(texto) for texto in args.oferta]
        ranking = ranquear([avaliar(o, cdi, ipca, valor, custodia) for o in ofertas])
    except ErroEntrada as erro:
        print(f"erro: {erro}", file=sys.stderr)
        return 2
    alertas = [f"{o.nome}: prazo < 30 dias; IOF regressivo não modelado" for o in ofertas if o.prazo_dias < 30]
    if args.json:
        print(json.dumps({"valor_aplicado": valor, "ranking": ranking, "alertas": alertas}, ensure_ascii=False, indent=2))
        return 0
    for alerta in alertas:
        print(f"ALERTA: {alerta}")
    print(f"Valor aplicado: {_reais(valor)}")
    for r in ranking:
        print(
            f"{r['posicao']}. {r['nome']} ({r['tipo']}, {r['prazo_dias']} dias, IR {_pct(r['aliquota_ir_pct'])}): "
            f"bruta {_pct(r['bruta_anual_pct'])} a.a., líquida {_pct(r['liquida_anual_pct'])} a.a., "
            f"final líquido {_reais(r['valor_final_liquido'])}, equivale a {_pct(r['cdi_equivalente_bruto_pct'])} do CDI bruto"
        )
    return 0


if __name__ == "__main__":
    sys.exit(main())
