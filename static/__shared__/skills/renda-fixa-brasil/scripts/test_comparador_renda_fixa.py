"""Testes do comparador de renda fixa: tabela regressiva, taxas fechadas, gross-up e erros."""

from __future__ import annotations

import contextlib
import io
import json
import unittest

import comparador_renda_fixa as rf


def _rodar(argv: list[str]) -> tuple[int, str, str]:
    """Executa a CLI capturando stdout e stderr; devolve (código, saída, erro)."""
    saida, erro = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(saida), contextlib.redirect_stderr(erro):
        codigo = rf.main(argv)
    return codigo, saida.getvalue(), erro.getvalue()


class TestTabelaRegressiva(unittest.TestCase):
    """Limites de faixa da tabela regressiva."""

    def test_fronteiras(self) -> None:
        """180→22,5; 181→20; 360→20; 361→17,5; 720→17,5; 721→15."""
        casos = {1: 22.5, 180: 22.5, 181: 20.0, 360: 20.0, 361: 17.5, 720: 17.5, 721: 15.0, 3650: 15.0}
        for prazo, esperado in casos.items():
            with self.subTest(prazo=prazo):
                self.assertEqual(rf.aliquota_regressiva_pct(prazo), esperado)


class TestParse(unittest.TestCase):
    """Interpretação do formato de oferta."""

    def test_campos_e_virgula_decimal(self) -> None:
        """Taxa com vírgula e alíquota fixa são aceitas."""
        oferta = rf.parse_oferta("Deb;pre;12,5;400;aliquota:15")
        self.assertEqual((oferta.tipo, oferta.taxa, oferta.prazo_dias, oferta.aliquota_ir_pct), ("pre", 12.5, 400, 15.0))

    def test_regressiva_resolve_aliquota(self) -> None:
        """Tributação regressiva resolve a alíquota pelo prazo."""
        self.assertEqual(rf.parse_oferta("CDB;cdi;100;200;regressiva").aliquota_ir_pct, 20.0)

    def test_entradas_invalidas(self) -> None:
        """Campos faltando, tipo e tributação desconhecidos, taxa absurda e prazo inválido."""
        casos = (
            "CDB;cdi;100;365",
            "CDB;poupanca;100;365;isento",
            "CDB;cdi;100;365;meio",
            "CDB;cdi;1000;365;isento",
            "CDB;pre;-1;365;isento",
            "CDB;cdi;100;0;isento",
            "CDB;cdi;100;12.5;isento",
            "CDB;cdi;100;365;aliquota:150",
            ";cdi;100;365;isento",
        )
        for texto in casos:
            with self.subTest(texto=texto), self.assertRaises(rf.ErroEntrada):
                rf.parse_oferta(texto)


class TestCalculos(unittest.TestCase):
    """Valores fechados de rentabilidade."""

    def test_prefixado_um_ano(self) -> None:
        """Pré 10% em 365 dias, IR 17,5%: 1000 → 1100 bruto, 1082,50 líquido, 8,25% a.a."""
        r = rf.avaliar(rf.parse_oferta("Pre;pre;10;365;regressiva"), None, None, 1000)
        self.assertAlmostEqual(r["valor_final_bruto"], 1100.0)
        self.assertAlmostEqual(r["valor_final_liquido"], 1082.5)
        self.assertAlmostEqual(r["liquida_anual_pct"], 8.25)
        self.assertIsNone(r["cdi_equivalente_bruto_pct"])

    def test_cem_por_cento_cdi_igual_ao_cdi(self) -> None:
        """100% do CDI a 10% a.a. rende exatamente 10% a.a. bruto."""
        r = rf.avaliar(rf.parse_oferta("Pos;cdi;100;365;isento"), 10, None, 1000)
        self.assertAlmostEqual(r["bruta_anual_pct"], 10.0, places=6)

    def test_percentual_aplicado_sobre_cdi_diario(self) -> None:
        """110% do CDI = (1 + 1,1·((1,1)^(1/252) − 1))^252 − 1, acima de 11%."""
        esperado = (1 + 1.1 * (1.1 ** (1 / 252) - 1)) ** 252 - 1
        r = rf.avaliar(rf.parse_oferta("Pos;cdi;110;365;isento"), 10, None, 1000)
        self.assertAlmostEqual(r["bruta_anual_pct"], round(esperado * 100, 4))
        self.assertGreater(r["bruta_anual_pct"], 11.0)

    def test_ipca_composto(self) -> None:
        """IPCA 4% + 6%: (1,04·1,06) − 1 = 10,24% a.a."""
        r = rf.avaliar(rf.parse_oferta("NTN-B;ipca;6;365;isento"), None, 4, 1000)
        self.assertAlmostEqual(r["bruta_anual_pct"], 10.24, places=6)

    def test_prazo_dois_anos(self) -> None:
        """Pré 10% em 730 dias, IR 15%: bruto 1000·1,1² = 1210, líquido 1000 + 210·0,85."""
        r = rf.avaliar(rf.parse_oferta("Pre;pre;10;730;regressiva"), None, None, 1000)
        self.assertAlmostEqual(r["valor_final_bruto"], 1210.0)
        self.assertAlmostEqual(r["valor_final_liquido"], 1178.5)

    def test_custodia(self) -> None:
        """Custódia 0,2%: 1000·1,1·0,998 = 1097,80 bruto em um ano."""
        r = rf.avaliar(rf.parse_oferta("Tesouro;pre;10;365;isento"), None, None, 1000, custodia_pct=0.2)
        self.assertAlmostEqual(r["valor_final_bruto"], 1097.8)

    def test_gross_up_isento(self) -> None:
        """LCI 90% do CDI isenta, 365 dias: bruta equivalente = líquida/0,825, convertida em % do CDI."""
        cdi = 0.10
        r = rf.avaliar(rf.parse_oferta("LCI;cdi;90;365;isento"), 10, None, 1000)
        liquida = (1 + 0.9 * (1.1 ** (1 / 252) - 1)) ** 252 - 1
        bruta = liquida / 0.825
        esperado = ((1 + bruta) ** (1 / 252) - 1) / ((1 + cdi) ** (1 / 252) - 1) * 100
        self.assertAlmostEqual(r["cdi_equivalente_bruto_pct"], round(esperado, 2))
        self.assertGreater(r["cdi_equivalente_bruto_pct"], 108)

    def test_gross_up_de_tributado_regressivo_devolve_o_proprio_percentual(self) -> None:
        """CDB 105% do CDI com tabela regressiva equivale a 105% do CDI bruto."""
        r = rf.avaliar(rf.parse_oferta("CDB;cdi;105;500;regressiva"), 10, None, 1000)
        self.assertAlmostEqual(r["cdi_equivalente_bruto_pct"], 105.0, places=2)

    def test_ranking_por_liquida(self) -> None:
        """Ranking ordena pela taxa líquida anual decrescente."""
        ofertas = [rf.parse_oferta(t) for t in ("A;pre;10;365;regressiva", "B;pre;9;365;isento")]
        ranking = rf.ranquear([rf.avaliar(o, None, None, 1000) for o in ofertas])
        self.assertEqual([r["nome"] for r in ranking], ["B", "A"])
        self.assertEqual(ranking[0]["posicao"], 1)


class TestCli(unittest.TestCase):
    """Contrato da CLI: JSON, texto, projeções obrigatórias e código 2."""

    def test_json(self) -> None:
        """--json traz ranking e alerta de IOF para prazo curto."""
        codigo, saida, _ = _rodar(
            ["--cdi-anual-pct", "10", "--oferta", "CDB;cdi;110;720;regressiva", "--oferta", "Curto;cdi;100;20;regressiva", "--json"]
        )
        self.assertEqual(codigo, 0)
        dados = json.loads(saida)
        self.assertEqual(len(dados["ranking"]), 2)
        self.assertTrue(any("IOF" in a for a in dados["alertas"]))

    def test_texto(self) -> None:
        """Saída texto mostra posição e taxa líquida."""
        codigo, saida, _ = _rodar(["--oferta", "Pre;pre;10;365;regressiva", "--valor", "5000"])
        self.assertEqual(codigo, 0)
        self.assertIn("1. Pre", saida)
        self.assertIn("8,25%", saida)

    def test_cdi_ausente_sai_com_2(self) -> None:
        """Oferta cdi sem --cdi-anual-pct encerra com código 2."""
        codigo, _, erro = _rodar(["--oferta", "CDB;cdi;110;720;regressiva"])
        self.assertEqual(codigo, 2)
        self.assertIn("--cdi-anual-pct", erro)

    def test_ipca_ausente_sai_com_2(self) -> None:
        """Oferta ipca sem --ipca-anual-pct encerra com código 2."""
        codigo, _, _ = _rodar(["--oferta", "NTN;ipca;6;720;isento"])
        self.assertEqual(codigo, 2)

    def test_valores_absurdos_saem_com_2(self) -> None:
        """CDI de 500%, valor negativo e custódia de 50% encerram com código 2."""
        oferta = ["--oferta", "Pre;pre;10;365;isento"]
        for extra in (["--cdi-anual-pct", "500"], ["--valor", "-10"], ["--custodia-anual-pct", "50"], ["--cdi-anual-pct", "0"]):
            with self.subTest(extra=extra):
                codigo, _, _ = _rodar([*oferta, *extra])
                self.assertEqual(codigo, 2)


if __name__ == "__main__":
    unittest.main()
