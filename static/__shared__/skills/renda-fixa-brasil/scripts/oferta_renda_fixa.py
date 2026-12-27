"""Formato de oferta de renda fixa e regra de IR: interpreta ``--oferta`` e resolve a alíquota.

Tabela regressiva padrão (Lei 11.033/2004, art. 1º) sobre o rendimento no
vencimento: 22,5% até 180 dias; 20% de 181 a 360; 17,5% de 361 a 720; 15%
acima de 720. Reverificar em regras-financeiras-vigentes-br antes de usar.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

# Indexadores aceitos no campo ``tipo`` de ``--oferta``.
TIPOS = ("cdi", "pre", "ipca")
# (prazo máximo em dias corridos, alíquota %); None fecha a tabela.
TABELA_REGRESSIVA: tuple[tuple[int | None, float], ...] = ((180, 22.5), (360, 20.0), (720, 17.5), (None, 15.0))
# Prazo máximo aceito, em dias corridos (100 anos).
PRAZO_MAXIMO_DIAS = 36_500
# Faixa de taxa aceita por tipo; fora dela a entrada é quase sempre um erro de
# unidade (ex.: 1,10 em vez de 110% do CDI).
FAIXA_TAXA = {"cdi": (0.0, 300.0), "pre": (0.0, 100.0), "ipca": (-10.0, 50.0)}


class ErroEntrada(ValueError):
    """Entrada inválida; a CLI a converte em mensagem em stderr e código de saída 2."""


@dataclass(frozen=True, slots=True)
class Oferta:
    """Oferta de renda fixa já validada.

    Attributes:
        nome: Rótulo livre exibido na saída.
        tipo: ``"cdi"``, ``"pre"`` ou ``"ipca"``.
        taxa: % do CDI, % a.a. prefixada ou spread % a.a. sobre IPCA, conforme o tipo.
        prazo_dias: Dias corridos até o vencimento.
        aliquota_ir_pct: Alíquota de IR sobre o rendimento no vencimento.
    """

    nome: str
    tipo: str
    taxa: float
    prazo_dias: int
    aliquota_ir_pct: float


def ler_numero(texto: str, campo: str, minimo: float, maximo: float) -> float:
    """Converte texto com ponto ou vírgula decimal em float finito dentro da faixa.

    Args:
        texto: Número como digitado; aceita ``12,5`` e ``12.5``.
        campo: Nome exibido na mensagem de erro.
        minimo: Limite inferior inclusivo.
        maximo: Limite superior inclusivo.

    Returns:
        O valor como float.

    Raises:
        ErroEntrada: Texto não numérico, não finito ou fora de ``[minimo, maximo]``.
    """
    try:
        valor = float(texto.strip().replace(",", "."))
    except ValueError as erro:
        raise ErroEntrada(f"{campo} não é numérico: {texto!r}") from erro
    if not math.isfinite(valor) or not minimo <= valor <= maximo:
        raise ErroEntrada(f"{campo} deve estar entre {minimo:g} e {maximo:g} (recebido: {texto.strip()})")
    return valor


def aliquota_regressiva_pct(prazo_dias: int) -> float:
    """Devolve a alíquota da tabela regressiva para o prazo em dias corridos.

    Args:
        prazo_dias: Dias corridos entre aplicação e resgate, maior que zero.

    Returns:
        Alíquota em %: 22,5, 20, 17,5 ou 15.
    """
    for limite, aliquota in TABELA_REGRESSIVA:
        if limite is None or prazo_dias <= limite:
            return aliquota
    raise AssertionError("TABELA_REGRESSIVA precisa terminar com limite None")


def parse_oferta(texto: str) -> Oferta:
    """Interpreta ``"nome;tipo;taxa;prazo_dias;tributacao"``.

    Args:
        texto: Valor de uma flag ``--oferta``; taxa aceita vírgula decimal.

    Returns:
        Oferta com a alíquota de IR já resolvida.

    Raises:
        ErroEntrada: Campos faltando, tipo ou tributação desconhecidos, taxa ou
            prazo fora da faixa.
    """
    partes = texto.split(";")
    if len(partes) != 5:
        raise ErroEntrada(f"oferta deve ter 5 campos 'nome;tipo;taxa;prazo_dias;tributacao': {texto!r}")
    nome, tipo, taxa_txt, prazo_txt, tributacao = (p.strip() for p in partes)
    if not nome:
        raise ErroEntrada(f"oferta sem nome: {texto!r}")
    tipo = tipo.lower()
    if tipo not in TIPOS:
        raise ErroEntrada(f"{nome}: tipo deve ser cdi, pre ou ipca (recebido: {tipo!r})")
    taxa = ler_numero(taxa_txt, f"{nome}: taxa", *FAIXA_TAXA[tipo])
    if tipo == "cdi" and taxa == 0:
        raise ErroEntrada(f"{nome}: % do CDI deve ser maior que zero")
    if not prazo_txt.isdigit():
        raise ErroEntrada(f"{nome}: prazo_dias deve ser inteiro positivo (recebido: {prazo_txt!r})")
    prazo = int(prazo_txt)
    if not 1 <= prazo <= PRAZO_MAXIMO_DIAS:
        raise ErroEntrada(f"{nome}: prazo_dias deve estar entre 1 e {PRAZO_MAXIMO_DIAS}")
    tributacao = tributacao.lower()
    if tributacao == "regressiva":
        aliquota = aliquota_regressiva_pct(prazo)
    elif tributacao == "isento":
        aliquota = 0.0
    elif tributacao.startswith("aliquota:"):
        aliquota = ler_numero(tributacao.removeprefix("aliquota:"), f"{nome}: alíquota", 0, 100)
    else:
        raise ErroEntrada(f"{nome}: tributação deve ser regressiva, isento ou aliquota:<pct>")
    return Oferta(nome, tipo, taxa, prazo, aliquota)
