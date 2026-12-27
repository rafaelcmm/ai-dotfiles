"""Modelo e validação da entrada de quitacao_dividas: o arquivo JSON de dívidas.

Isola a leitura do arquivo e as regras de faixa da simulação, para que a
simulação receba apenas dívidas já validadas.
"""

from __future__ import annotations

import json
import math
from dataclasses import dataclass
from pathlib import Path

# Acima de 50% a.m. a entrada quase sempre é uma taxa anual digitada no campo
# mensal; o limite também impede overflow em simulações de 1200 meses.
JUROS_MENSAL_MAXIMO_PCT = 50.0
# Teto de sanidade, em reais, para saldo, mínimo, teto de encargos e orçamento.
SALDO_MAXIMO = 1e12


class ErroEntrada(ValueError):
    """Entrada inválida; a CLI a converte em mensagem em stderr e código de saída 2."""


@dataclass(frozen=True, slots=True)
class Divida:
    """Dívida validada, como lida do arquivo de entrada.

    Attributes:
        nome: Identificador único e não vazio, usado na saída.
        saldo: Saldo devedor atual em reais, maior que zero.
        juros_mensal_pct: Juros efetivos ao mês em %, entre 0 e 50.
        parcela_minima: Pagamento mínimo mensal em reais, maior ou igual a zero.
        teto_encargos: Juros que ainda podem ser cobrados, em reais, a partir do
            saldo atual; ``None`` quando a dívida não tem teto. Para cartão
            (rotativo e parcelamento de fatura), o teto legal é o valor original
            da dívida menos os encargos já cobrados; a regra e a fonte estão em
            ``regras-financeiras-vigentes-br/references/credito-e-dividas.md``.
    """

    nome: str
    saldo: float
    juros_mensal_pct: float
    parcela_minima: float
    teto_encargos: float | None = None


def ler_numero(valor: object, campo: str, minimo: float, maximo: float) -> float:
    """Converte ``valor`` em float finito dentro de ``[minimo, maximo]``.

    Args:
        valor: Valor bruto vindo do JSON ou da linha de comando.
        campo: Nome exibido na mensagem de erro.
        minimo: Limite inferior inclusivo.
        maximo: Limite superior inclusivo.

    Returns:
        O valor como float.

    Raises:
        ErroEntrada: Se não for número (booleanos inclusos), não for finito ou
            estiver fora da faixa.
    """
    if isinstance(valor, bool) or not isinstance(valor, (int, float)):
        raise ErroEntrada(f"{campo} deve ser numérico (recebido: {valor!r})")
    try:
        numero = float(valor)
    except OverflowError as erro:
        # JSON integers have no size limit; one too large for a float must surface as
        # an input error, not a traceback.
        raise ErroEntrada(f"{campo} deve estar entre {minimo:g} e {maximo:g} (recebido: número grande demais)") from erro
    if not math.isfinite(numero) or not minimo <= numero <= maximo:
        raise ErroEntrada(f"{campo} deve estar entre {minimo:g} e {maximo:g} (recebido: {valor!r})")
    return numero


def validar_dividas(dados: object) -> list[Divida]:
    """Valida a estrutura JSON já decodificada e devolve as dívidas na ordem do arquivo.

    O campo ``teto_encargos`` é opcional; ausente ou ``null`` significa sem teto.

    Args:
        dados: Valor decodificado do JSON; precisa ser uma lista não vazia de objetos.

    Returns:
        Dívidas validadas, preservando a ordem de entrada (critério de desempate).

    Raises:
        ErroEntrada: Lista vazia, campo ausente, nome repetido, saldo não positivo
            ou taxa/valor/teto fora da faixa aceita.
    """
    if not isinstance(dados, list) or not dados:
        raise ErroEntrada("o arquivo deve conter uma lista JSON não vazia de dívidas")
    dividas: list[Divida] = []
    nomes: set[str] = set()
    for posicao, item in enumerate(dados, start=1):
        if not isinstance(item, dict):
            raise ErroEntrada(f"dívida #{posicao} deve ser um objeto JSON")
        faltando = {"nome", "saldo", "juros_mensal_pct", "parcela_minima"} - item.keys()
        if faltando:
            raise ErroEntrada(f"dívida #{posicao} sem campo(s): {', '.join(sorted(faltando))}")
        nome = item["nome"]
        if not isinstance(nome, str) or not nome.strip():
            raise ErroEntrada(f"dívida #{posicao}: nome deve ser texto não vazio")
        if nome in nomes:
            raise ErroEntrada(f"nome de dívida repetido: {nome!r}")
        nomes.add(nome)
        saldo = ler_numero(item["saldo"], f"{nome}.saldo", 0.0, SALDO_MAXIMO)
        if saldo <= 0:
            raise ErroEntrada(f"{nome}.saldo deve ser maior que zero")
        teto_bruto = item.get("teto_encargos")
        teto = None if teto_bruto is None else ler_numero(teto_bruto, f"{nome}.teto_encargos", 0.0, SALDO_MAXIMO)
        dividas.append(
            Divida(
                nome=nome,
                saldo=saldo,
                juros_mensal_pct=ler_numero(
                    item["juros_mensal_pct"], f"{nome}.juros_mensal_pct", 0.0, JUROS_MENSAL_MAXIMO_PCT
                ),
                parcela_minima=ler_numero(item["parcela_minima"], f"{nome}.parcela_minima", 0.0, SALDO_MAXIMO),
                teto_encargos=teto,
            )
        )
    return dividas


def carregar_dividas(caminho: Path) -> list[Divida]:
    """Lê e valida o arquivo JSON de dívidas.

    Args:
        caminho: Arquivo UTF-8 com a lista de dívidas.

    Returns:
        Dívidas validadas na ordem do arquivo.

    Raises:
        ErroEntrada: Arquivo inexistente, JSON malformado ou conteúdo inválido.
    """
    try:
        texto = caminho.read_text(encoding="utf-8")
    except OSError as erro:
        raise ErroEntrada(f"não foi possível ler {caminho}: {erro.strerror}") from erro
    try:
        dados = json.loads(texto)
    except json.JSONDecodeError as erro:
        raise ErroEntrada(f"JSON inválido em {caminho}: {erro.msg} (linha {erro.lineno})") from erro
    except RecursionError as erro:
        # Pathologically nested arrays exhaust the decoder's recursion; report as bad input.
        raise ErroEntrada(f"JSON inválido em {caminho}: aninhamento profundo demais") from erro
    except ValueError as erro:
        # Python caps int parsing at 4300 digits and raises a plain ValueError, which is
        # not a JSONDecodeError; it is still malformed input, not a crash.
        raise ErroEntrada(f"JSON inválido em {caminho}: {erro}") from erro
    return validar_dividas(dados)
