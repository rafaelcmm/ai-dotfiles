"""Testes de independencia_financeira: alvo por fórmula, prazo contra forma fechada, bordas e erros."""

from __future__ import annotations

import contextlib
import io
import json
import math
import unittest

import independencia_financeira as fi


def _rodar(argv: list[str]) -> tuple[int, str, str]:
    """Executa a CLI capturando stdout e stderr; devolve (código, saída, erro)."""
    saida, erro = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(saida), contextlib.redirect_stderr(erro):
        codigo = fi.main(argv)
    return codigo, saida.getvalue(), erro.getvalue()


def _meses_forma_fechada(alvo: float, p: float, a: float, anual_pct: float) -> int:
    """n = ceil(ln((alvo·r + A)/(P·r + A)) / ln(1+r)), para r > 0."""
    r = (1 + anual_pct / 100) ** (1 / 12) - 1
    return math.ceil(math.log((alvo * r + a) / (p * r + a)) / math.log(1 + r))


class TestAlvo(unittest.TestCase):
    """Patrimônio-alvo pela fórmula do enunciado."""

    def test_regra_dos_4_por_cento_com_margem(self) -> None:
        """Gasto 5000, margem 20%, 4%: 6000·12/0,04 = 1 800 000."""
        self.assertAlmostEqual(fi.patrimonio_alvo(5000, 20, 4), 1_800_000)

    def test_renda_passiva_abate(self) -> None:
        """Renda passiva 2000 reduz a necessidade para 4000/mês: 1 200 000."""
        self.assertAlmostEqual(fi.patrimonio_alvo(5000, 20, 4, 2000), 1_200_000)

    def test_renda_passiva_maior_que_gasto(self) -> None:
        """Renda passiva acima do gasto com margem zera o alvo."""
        self.assertEqual(fi.patrimonio_alvo(5000, 20, 4, 7000), 0.0)


class TestPrazo(unittest.TestCase):
    """Meses até o alvo contra forma fechada e casos de borda."""

    def test_bate_forma_fechada(self) -> None:
        """Simulação coincide com a solução fechada em vários cenários."""
        for alvo, p, a, r in ((1_800_000, 100_000, 3000, 4), (1_000_000, 0, 2000, 6), (500_000, 200_000, 500, 2)):
            with self.subTest(alvo=alvo, p=p, a=a, r=r):
                self.assertEqual(fi.meses_ate_alvo(alvo, p, a, r), _meses_forma_fechada(alvo, p, a, r))

    def test_retorno_zero_e_linear(self) -> None:
        """Retorno 0%: (alvo − P)/A meses exatos."""
        self.assertEqual(fi.meses_ate_alvo(120_000, 0, 1000, 0), 120)

    def test_ja_atingido(self) -> None:
        """Patrimônio acima do alvo devolve zero meses."""
        self.assertEqual(fi.meses_ate_alvo(1000, 5000, 0, 4), 0)

    def test_nunca_atinge(self) -> None:
        """Sem aporte e com retorno negativo, nunca atinge em 100 anos."""
        self.assertIsNone(fi.meses_ate_alvo(1_000_000, 100_000, 0, -1))

    def test_sensibilidade_estrutura(self) -> None:
        """5 taxas de retirada × 3 retornos; retirada maior exige menos tempo."""
        linhas = fi.tabela_sensibilidade(5000, 20, 0, 100_000, 3000, 4)
        self.assertEqual([l["taxa_retirada_pct"] for l in linhas], [3.0, 3.5, 4.0, 5.0, 6.0])
        self.assertEqual(list(linhas[0]["meses_por_retorno"]), ["2", "4", "6"])
        self.assertGreater(linhas[0]["meses_por_retorno"]["4"], linhas[-1]["meses_por_retorno"]["4"])
        self.assertAlmostEqual(linhas[2]["alvo"], 1_800_000)


class TestCli(unittest.TestCase):
    """Contrato da CLI: JSON, texto, alerta de inatingível e código 2."""

    BASE = ["--gasto-mensal", "5000", "--patrimonio-atual", "100000", "--aporte-mensal", "3000", "--retorno-real-anual-pct", "4"]

    def test_json(self) -> None:
        """--json traz alvo, meses e sensibilidade."""
        codigo, saida, _ = _rodar([*self.BASE, "--json"])
        self.assertEqual(codigo, 0)
        dados = json.loads(saida)
        self.assertAlmostEqual(dados["patrimonio_alvo"], 1_800_000)
        self.assertEqual(dados["meses"], _meses_forma_fechada(1_800_000, 100_000, 3000, 4))
        self.assertEqual(len(dados["sensibilidade"]), 5)

    def test_texto(self) -> None:
        """Saída texto mostra alvo em reais e prazo em anos."""
        codigo, saida, _ = _rodar(self.BASE)
        self.assertEqual(codigo, 0)
        self.assertIn("R$ 1.800.000,00", saida)
        self.assertIn("anos e", saida)

    def test_alerta_inatingivel(self) -> None:
        """Aporte zero e retorno negativo geram alerta de 100 anos."""
        argv = ["--gasto-mensal", "5000", "--patrimonio-atual", "1000", "--aporte-mensal", "0", "--retorno-real-anual-pct", "-2"]
        codigo, saida, _ = _rodar(argv)
        self.assertEqual(codigo, 0)
        self.assertIn("ALERTA", saida)

    def test_entradas_invalidas_saem_com_2(self) -> None:
        """Gasto negativo, retirada zero, retorno absurdo e aporte negativo encerram com código 2."""
        trocas = (
            ("--gasto-mensal", "-1"),
            ("--retorno-real-anual-pct", "80"),
            ("--aporte-mensal", "-5"),
            ("--patrimonio-atual", "inf"),
        )
        for flag, valor in trocas:
            argv = list(self.BASE)
            argv[argv.index(flag) + 1] = valor
            with self.subTest(flag=flag):
                codigo, _, erro = _rodar(argv)
                self.assertEqual(codigo, 2)
                self.assertIn("erro:", erro)
        for extra in (["--taxa-retirada-pct", "0"], ["--margem-pct", "-10"]):
            with self.subTest(extra=extra):
                self.assertEqual(_rodar([*self.BASE, *extra])[0], 2)


if __name__ == "__main__":
    unittest.main()
