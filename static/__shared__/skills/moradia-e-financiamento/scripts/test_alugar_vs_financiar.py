"""Testes de financiamento, analise_moradia e da CLI alugar_vs_financiar, contra fórmulas fechadas."""

from __future__ import annotations

import contextlib
import io
import json
import tempfile
import unittest
from dataclasses import replace
from pathlib import Path

import alugar_vs_financiar as cli
import analise_moradia as am
import financiamento as fin


def _rodar(argv: list[str]) -> tuple[int, str, str]:
    """Executa a CLI capturando stdout e stderr; devolve (código, saída, erro)."""
    saida, erro = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(saida), contextlib.redirect_stderr(erro):
        codigo = cli.main(argv)
    return codigo, saida.getvalue(), erro.getvalue()


class TestFinanciamento(unittest.TestCase):
    """Cronogramas SAC e PRICE contra fórmulas fechadas."""

    def test_taxa_equivalente(self) -> None:
        """12% a.a. equivalem a 1,12^(1/12) − 1 ≈ 0,9489% a.m., e 12 meses recompõem 12%."""
        taxa = fin.taxa_mensal_equivalente(12)
        self.assertAlmostEqual(taxa, 0.009488793, places=8)
        self.assertAlmostEqual((1 + taxa) ** 12 - 1, 0.12, places=12)

    def test_price_formula_fechada(self) -> None:
        """PRICE de 100 000 a 1% a.m. em 120 meses: PMT = P·i/(1−(1+i)^−n) ≈ 1434,71."""
        parcelas = fin.cronograma(100_000, 0.01, 120, "PRICE")
        pmt = 100_000 * 0.01 / (1 - 1.01**-120)
        self.assertAlmostEqual(pmt, 1434.71, places=2)
        for parcela in parcelas:
            self.assertAlmostEqual(parcela.prestacao, pmt, places=6)
        self.assertAlmostEqual(fin.total_juros(parcelas), 120 * pmt - 100_000, places=4)
        self.assertEqual(parcelas[-1].saldo, 0.0)

    def test_sac_formula_fechada(self) -> None:
        """SAC de 120 000 a 1% em 120: A=1000, 1ª=2200, última=1010, juros = i·A·n(n+1)/2."""
        parcelas = fin.cronograma(120_000, 0.01, 120, "sac")
        self.assertAlmostEqual(parcelas[0].prestacao, 2200.0)
        self.assertAlmostEqual(parcelas[-1].prestacao, 1010.0)
        self.assertAlmostEqual(fin.total_juros(parcelas), 0.01 * 1000 * 120 * 121 / 2, places=6)

    def test_juros_zero_e_seguro(self) -> None:
        """Sem juros a PRICE vira P/n; o seguro entra no total, não no saldo."""
        parcelas = fin.cronograma(12_000, 0.0, 12, "PRICE", seguro_taxas=50)
        self.assertAlmostEqual(parcelas[0].prestacao, 1000.0)
        self.assertAlmostEqual(parcelas[0].total, 1050.0)
        self.assertAlmostEqual(parcelas[5].saldo, 6000.0)

    def test_prazo_reduzido_price_bate_forma_fechada(self) -> None:
        """Prazo do cronograma reduzido PRICE coincide com ceil(−ln(1−P·i/PMT)/ln(1+i))."""
        pmt = fin.parcela_price(100_000, 0.01, 120)
        parcelas = fin.cronograma_prazo_reduzido(80_000, 0.01, "PRICE", pmt)
        self.assertEqual(len(parcelas), fin.prazo_price_reduzido(80_000, 0.01, pmt))
        self.assertLess(parcelas[-1].prestacao, pmt)

    def test_erros(self) -> None:
        """Sistema inválido, prazo zero e prestação que não cobre juros geram ErroEntrada."""
        with self.assertRaises(fin.ErroEntrada):
            fin.cronograma(1000, 0.01, 10, "SACRE")
        with self.assertRaises(fin.ErroEntrada):
            fin.cronograma(1000, 0.01, 0, "SAC")
        with self.assertRaises(fin.ErroEntrada):
            fin.cronograma_prazo_reduzido(1000, 0.01, "PRICE", 5)


def _params(**mudancas: object) -> am.ParametrosComparacao:
    """Cenário sem juros nem rendimentos (contas à mão), com sobrescritas opcionais."""
    base = am.ParametrosComparacao(
        preco_imovel=120_000,
        entrada=20_000,
        custos_compra_pct=0,
        juros_anual_pct=0,
        meses=100,
        sistema="PRICE",
        aluguel_inicial=1000,
        reajuste_aluguel_anual_pct=0,
        valorizacao_imovel_anual_pct=0,
        rendimento_liquido_anual_pct=0,
        horizonte_anos=5,
    )
    return replace(base, **mudancas)


class TestComparar(unittest.TestCase):
    """Alugar vs. financiar em cenários calculáveis à mão."""

    def test_sem_juros_parcela_igual_aluguel(self) -> None:
        """Parcela = aluguel = 1000: comprador tem 120k − 40k; inquilino guarda a entrada."""
        resultado = am.comparar_aluguel_compra(_params())
        self.assertAlmostEqual(resultado["patrimonio_comprador"], 80_000)
        self.assertAlmostEqual(resultado["patrimonio_inquilino"], 20_000)
        self.assertEqual(resultado["mes_virada"], 1)

    def test_inquilino_investe_diferenca_com_custos(self) -> None:
        """Aluguel 500 e custos 5%: inquilino = 20 000 + 6 000 + 60·500."""
        resultado = am.comparar_aluguel_compra(_params(aluguel_inicial=500, custos_compra_pct=5))
        self.assertAlmostEqual(resultado["patrimonio_inquilino"], 56_000)
        self.assertAlmostEqual(resultado["custos_compra"], 6_000)

    def test_rendimento_composto_formula_fechada(self) -> None:
        """Inquilino a 6% a.a.: 20 000·1,06^5 + 500·((1+i)^60 − 1)/i."""
        resultado = am.comparar_aluguel_compra(_params(aluguel_inicial=500, rendimento_liquido_anual_pct=6))
        i = 1.06 ** (1 / 12) - 1
        esperado = 20_000 * 1.06**5 + 500 * ((1 + i) ** 60 - 1) / i
        self.assertAlmostEqual(resultado["patrimonio_inquilino"], round(esperado, 2), places=2)

    def test_apos_quitar_comprador_investe_aluguel(self) -> None:
        """Financiamento de 12 meses sem juros: depois o comprador investe os 48 aluguéis."""
        resultado = am.comparar_aluguel_compra(_params(meses=12, aluguel_inicial=1000))
        # Parcela 100 000/12 > aluguel nos 12 primeiros meses; depois o comprador investe 1000/mês.
        self.assertAlmostEqual(resultado["patrimonio_comprador"], 120_000 + 48 * 1000)
        self.assertAlmostEqual(resultado["patrimonio_inquilino"], 20_000 + 12 * (100_000 / 12 - 1000))

    def test_sem_virada_quando_aluguel_barato_e_rendimento_alto(self) -> None:
        """Juros altos, aluguel baixo e rendimento alto: comprador não passa à frente."""
        resultado = am.comparar_aluguel_compra(
            _params(juros_anual_pct=14, meses=360, aluguel_inicial=400, rendimento_liquido_anual_pct=12)
        )
        self.assertIsNone(resultado["mes_virada"])
        self.assertLess(resultado["diferenca"], 0)

    def test_sensibilidade_nove_linhas_monotonas(self) -> None:
        """9 linhas; mais valorização ajuda o comprador, mais rendimento ajuda o inquilino."""
        linhas = am.sensibilidade(_params(rendimento_liquido_anual_pct=5, valorizacao_imovel_anual_pct=4))
        self.assertEqual(len(linhas), 9)
        por_chave = {(l["valorizacao_pct"], l["rendimento_pct"]): l["diferenca"] for l in linhas}
        self.assertGreater(por_chave[(6.0, 5.0)], por_chave[(2.0, 5.0)])
        self.assertLess(por_chave[(4.0, 7.0)], por_chave[(4.0, 3.0)])

    def test_entrada_maior_que_preco(self) -> None:
        """Entrada acima do preço é rejeitada."""
        with self.assertRaises(fin.ErroEntrada):
            am.comparar_aluguel_compra(_params(entrada=200_000))


class TestAmortizar(unittest.TestCase):
    """Amortizar vs. investir: juros economizados e regra do spread."""

    def test_price_modo_parcela_formula_fechada(self) -> None:
        """Juros economizados = n·(PMT(S) − PMT(S−E)) − E."""
        taxa = fin.taxa_mensal_equivalente(12)
        r = am.amortizar_vs_investir(100_000, 12, 120, "PRICE", 10_000, 8, "parcela")
        delta = fin.parcela_price(100_000, taxa, 120) - fin.parcela_price(90_000, taxa, 120)
        self.assertAlmostEqual(r["juros_economizados"], round(120 * delta - 10_000, 2), places=1)
        self.assertEqual(r["prazo_novo_meses"], 120)
        self.assertEqual(r["decisao"], "amortizar")

    def test_sac_modo_prazo_formula_fechada(self) -> None:
        """SAC 120k/120 com extra 12k mantém A=1000: prazo 108 e economia i·A·(120·121 − 108·109)/2."""
        taxa = fin.taxa_mensal_equivalente(10)
        r = am.amortizar_vs_investir(120_000, 10, 120, "SAC", 12_000, 6, "prazo")
        self.assertEqual(r["prazo_novo_meses"], 108)
        esperado = taxa * 1000 * (120 * 121 - 108 * 109) / 2
        self.assertAlmostEqual(r["juros_economizados"], round(esperado, 2), places=1)

    def test_regra_do_spread_coincide_com_fluxos(self) -> None:
        """Em todos os sistemas e modos, valor futuro amortizando > investindo ⇔ CET > rendimento."""
        for sistema in ("SAC", "PRICE"):
            for modo in ("prazo", "parcela"):
                for cet, rend, decisao in ((12, 8, "amortizar"), (8, 12, "investir")):
                    with self.subTest(sistema=sistema, modo=modo, cet=cet):
                        r = am.amortizar_vs_investir(200_000, cet, 240, sistema, 20_000, rend, modo)
                        self.assertEqual(r["decisao"], decisao)
                        vence = r["valor_futuro_amortizando"] > r["valor_futuro_investindo"]
                        self.assertEqual(vence, decisao == "amortizar")

    def test_spread_zero_indiferente(self) -> None:
        """CET igual ao rendimento: indiferente e valores futuros iguais."""
        r = am.amortizar_vs_investir(100_000, 10, 120, "PRICE", 10_000, 10, "parcela")
        self.assertEqual(r["decisao"], "indiferente")
        self.assertAlmostEqual(r["valor_futuro_amortizando"], r["valor_futuro_investindo"], places=1)

    def test_quitacao_total(self) -> None:
        """Extra igual ao saldo quita: prazo novo zero e economia igual a todos os juros."""
        r = am.amortizar_vs_investir(50_000, 12, 60, "SAC", 50_000, 8, "prazo")
        self.assertEqual(r["prazo_novo_meses"], 0)
        taxa = fin.taxa_mensal_equivalente(12)
        self.assertAlmostEqual(r["juros_economizados"], round(fin.total_juros(fin.cronograma(50_000, taxa, 60, "SAC")), 2))

    def test_erros(self) -> None:
        """Extra acima do saldo, extra zero e modo inválido geram ErroEntrada."""
        for extra, modo in ((60_000, "prazo"), (0, "prazo"), (1000, "meio")):
            with self.subTest(extra=extra, modo=modo), self.assertRaises(fin.ErroEntrada):
                am.amortizar_vs_investir(50_000, 12, 60, "SAC", extra, 8, modo)


class TestCli(unittest.TestCase):
    """Contrato da CLI: subcomandos, JSON, CSV e código de saída 2."""

    TABELA = ["tabela", "--valor-financiado", "100000", "--juros-anual-pct", "12", "--meses", "120", "--sistema", "price"]

    def test_tabela_json(self) -> None:
        """tabela --json traz primeira, última parcela e total de juros."""
        codigo, saida, _ = _rodar([*self.TABELA, "--json"])
        self.assertEqual(codigo, 0)
        dados = json.loads(saida)
        self.assertAlmostEqual(dados["primeira_parcela"], dados["ultima_parcela"], places=2)
        self.assertGreater(dados["total_juros"], 0)

    def test_tabela_csv(self) -> None:
        """--csv grava cabeçalho mais uma linha por parcela, com ; e vírgula decimal."""
        with tempfile.TemporaryDirectory() as pasta:
            destino = Path(pasta) / "cronograma.csv"
            codigo, saida, _ = _rodar([*self.TABELA, "--csv", str(destino)])
            self.assertEqual(codigo, 0)
            linhas = destino.read_text(encoding="utf-8").splitlines()
            self.assertEqual(len(linhas), 121)
            self.assertIn(";", linhas[1])
            self.assertIn(",", linhas[1].split(";")[1])
            self.assertIn("Primeira parcela", saida)

    def test_comparar_texto(self) -> None:
        """comparar imprime patrimônios e a tabela de sensibilidade."""
        argv = [
            "comparar", "--preco-imovel", "500000", "--entrada", "100000", "--custos-compra-pct", "4",
            "--juros-anual-pct", "11", "--meses", "360", "--sistema", "SAC", "--aluguel-inicial", "2500",
            "--reajuste-aluguel-anual-pct", "4", "--valorizacao-imovel-anual-pct", "4",
            "--rendimento-liquido-anual-pct", "8", "--horizonte-anos", "10",
        ]
        codigo, saida, _ = _rodar(argv)
        self.assertEqual(codigo, 0)
        self.assertIn("Patrimônio do comprador", saida)
        self.assertIn("Sensibilidade", saida)

    def test_amortizar_json(self) -> None:
        """amortizar --json traz a decisão pelo spread."""
        argv = [
            "amortizar", "--saldo-devedor", "200000", "--juros-anual-pct", "11", "--meses-restantes", "240",
            "--sistema", "SAC", "--valor-extra", "20000", "--rendimento-liquido-anual-pct", "9", "--modo", "prazo", "--json",
        ]
        codigo, saida, _ = _rodar(argv)
        self.assertEqual(codigo, 0)
        self.assertEqual(json.loads(saida)["decisao"], "amortizar")

    def test_entradas_invalidas_saem_com_2(self) -> None:
        """Valor negativo, taxa absurda e NaN encerram com código 2."""
        casos = (
            ["tabela", "--valor-financiado", "-1", "--juros-anual-pct", "12", "--meses", "12", "--sistema", "SAC"],
            ["tabela", "--valor-financiado", "1000", "--juros-anual-pct", "500", "--meses", "12", "--sistema", "SAC"],
            ["tabela", "--valor-financiado", "nan", "--juros-anual-pct", "12", "--meses", "12", "--sistema", "SAC"],
        )
        for argv in casos:
            with self.subTest(argv=argv):
                codigo, _, erro = _rodar(argv)
                self.assertEqual(codigo, 2)
                self.assertIn("erro:", erro)

    def test_flag_obrigatoria_ausente(self) -> None:
        """Faltar --sistema encerra via argparse com código 2."""
        with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit) as ctx:
            cli.main(["tabela", "--valor-financiado", "1000", "--juros-anual-pct", "12", "--meses", "12"])
        self.assertEqual(ctx.exception.code, 2)


if __name__ == "__main__":
    unittest.main()
