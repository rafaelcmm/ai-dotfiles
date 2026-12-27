"""Testes de quitacao_dividas: valores fechados, efeito cascata, teto de encargos, alertas e erros de entrada."""

from __future__ import annotations

import contextlib
import io
import json
import tempfile
import unittest
from pathlib import Path

import quitacao_dividas as qd


def _divida(nome: str, saldo: float, juros: float, minimo: float, teto: float | None = None) -> qd.Divida:
    """Cria uma dívida já validada para os testes de simulação; ``teto`` é o teto de encargos."""
    return qd.Divida(nome=nome, saldo=saldo, juros_mensal_pct=juros, parcela_minima=minimo, teto_encargos=teto)


def _rodar(argv: list[str]) -> tuple[int, str, str]:
    """Executa a CLI capturando stdout e stderr; devolve (código, saída, erro)."""
    saida, erro = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(saida), contextlib.redirect_stderr(erro):
        codigo = qd.main(argv)
    return codigo, saida.getvalue(), erro.getvalue()


class TestSimulacao(unittest.TestCase):
    """Valores conhecidos por fórmula fechada e por conta manual."""

    def test_sem_juros_divide_saldo_pelo_orcamento(self) -> None:
        """1000 a 0% com 100/mês quita em 10 meses sem juros."""
        resultado = qd.simular([_divida("a", 1000, 0, 10)], 100, "avalanche", 600)
        self.assertTrue(resultado.quitou)
        self.assertEqual(resultado.meses, 10)
        self.assertAlmostEqual(resultado.total_juros, 0.0)
        self.assertAlmostEqual(resultado.total_pago, 1000.0)

    def test_parcela_price_quita_no_prazo_price(self) -> None:
        """Orçamento = PMT Price de 1000 a 1% em 12 meses quita em 12 com juros 12·PMT − 1000."""
        taxa = 0.01
        pmt = 1000 * taxa / (1 - (1 + taxa) ** -12)
        resultado = qd.simular([_divida("a", 1000, 1, 0)], pmt, "avalanche", 600)
        self.assertEqual(resultado.meses, 12)
        self.assertAlmostEqual(resultado.total_juros, 12 * pmt - 1000, places=6)
        self.assertAlmostEqual(resultado.total_juros, 66.19, places=2)

    def test_cascata_bola_de_neve_calculada_a_mao(self) -> None:
        """A=300, B=100, mínimos 50, orçamento 150, sem juros: B no mês 1, A no mês 3."""
        dividas = [_divida("A", 300, 0, 50), _divida("B", 100, 0, 50)]
        resultado = qd.simular(dividas, 150, "bola-de-neve", 600)
        self.assertEqual(resultado.quitacoes, [{"nome": "B", "mes": 1}, {"nome": "A", "mes": 3}])
        self.assertEqual(resultado.meses, 3)

    def test_avalanche_paga_menos_juros_que_bola_de_neve(self) -> None:
        """Dívida grande e cara contra pequena e barata: avalanche ataca a cara primeiro."""
        dividas = [_divida("cara", 1000, 5, 50), _divida("barata", 500, 1, 25)]
        aval = qd.simular(dividas, 200, "avalanche", 600)
        bola = qd.simular(dividas, 200, "bola-de-neve", 600)
        self.assertEqual(aval.quitacoes[0]["nome"], "cara")
        self.assertEqual(bola.quitacoes[0]["nome"], "barata")
        self.assertLess(aval.total_juros, bola.total_juros)
        comparacao = qd.comparar(aval, bola)
        self.assertGreater(comparacao["juros_economizados_avalanche"], 0)

    def test_nao_quita_dentro_do_limite(self) -> None:
        """Orçamento igual aos juros mantém o saldo; resultado não quita e meses é nulo."""
        resultado = qd.simular([_divida("a", 1000, 2, 20)], 20, "avalanche", 24)
        self.assertFalse(resultado.quitou)
        self.assertIsNone(resultado.meses)
        self.assertAlmostEqual(resultado.saldo_restante, 1000.0, places=6)

    def test_estrategia_desconhecida(self) -> None:
        """Estratégia fora da lista gera ErroEntrada."""
        with self.assertRaises(qd.ErroEntrada):
            qd.simular([_divida("a", 1, 0, 1)], 1, "aleatoria", 1)


class TestTetoEncargos(unittest.TestCase):
    """Teto legal de juros e encargos do cartão (100% do valor original)."""

    def test_cartao_com_teto_nao_passa_do_saldo_original(self) -> None:
        """R$ 18.000 a 9% a.m. com mínimo de R$ 1.000: juros do cartão ficam em no máximo R$ 18.000."""
        sem_teto = qd.simular([_divida("cartao", 18000, 9, 1000)], 1000, "avalanche", 600)
        com_teto = qd.simular([_divida("cartao", 18000, 9, 1000, teto=18000)], 1000, "avalanche", 600)
        self.assertGreater(sem_teto.total_juros, 18000)
        self.assertLessEqual(com_teto.total_juros, 18000 + 1e-6)
        self.assertTrue(com_teto.quitou)
        self.assertEqual(com_teto.meses, 36)
        self.assertEqual(len(com_teto.tetos_atingidos), 1)
        self.assertEqual(com_teto.tetos_atingidos[0]["nome"], "cartao")

    def test_teto_zero_cobra_nenhum_juro(self) -> None:
        """Teto já esgotado (0) transforma a dívida em saldo sem juros."""
        resultado = qd.simular([_divida("cartao", 1000, 9, 100, teto=0)], 100, "avalanche", 600)
        self.assertAlmostEqual(resultado.total_juros, 0.0)
        self.assertEqual(resultado.meses, 10)

    def test_teto_folgado_nao_muda_resultado(self) -> None:
        """Teto maior que os juros totais não altera a simulação e não é reportado como atingido."""
        base = qd.simular([_divida("a", 1000, 1, 100)], 100, "avalanche", 600)
        folgado = qd.simular([_divida("a", 1000, 1, 100, teto=10_000)], 100, "avalanche", 600)
        self.assertAlmostEqual(base.total_juros, folgado.total_juros)
        self.assertEqual(folgado.tetos_atingidos, [])

    def test_validacao_do_teto(self) -> None:
        """Teto ausente ou null vira None; negativo ou texto é rejeitado."""
        item = {"nome": "a", "saldo": 1, "juros_mensal_pct": 1, "parcela_minima": 1}
        self.assertIsNone(qd.validar_dividas([item])[0].teto_encargos)
        self.assertIsNone(qd.validar_dividas([{**item, "teto_encargos": None}])[0].teto_encargos)
        self.assertEqual(qd.validar_dividas([{**item, "teto_encargos": 500}])[0].teto_encargos, 500.0)
        for invalido in (-1, "100"):
            with self.assertRaises(qd.ErroEntrada):
                qd.validar_dividas([{**item, "teto_encargos": invalido}])


class TestAlertas(unittest.TestCase):
    """Alertas de orçamento curto e de amortização negativa."""

    def test_orcamento_menor_que_minimos(self) -> None:
        """Orçamento abaixo da soma dos mínimos gera alerta."""
        alertas = qd.alertas_iniciais([_divida("a", 1000, 1, 100), _divida("b", 1000, 1, 100)], 150)
        self.assertTrue(any("soma dos mínimos" in a for a in alertas))

    def test_minimo_nao_cobre_juros(self) -> None:
        """Mínimo de 10 contra juros de 50 gera alerta de crescimento."""
        alertas = qd.alertas_iniciais([_divida("cartao", 1000, 5, 10)], 500)
        self.assertTrue(any("não cobre os juros" in a for a in alertas))

    def test_sem_alertas(self) -> None:
        """Mínimo acima dos juros e orçamento suficiente não geram alerta."""
        self.assertEqual(qd.alertas_iniciais([_divida("a", 1000, 1, 100)], 200), [])


class TestValidacao(unittest.TestCase):
    """Erros de estrutura e de faixa no JSON de entrada."""

    def test_lista_vazia(self) -> None:
        """Lista vazia é rejeitada."""
        with self.assertRaises(qd.ErroEntrada):
            qd.validar_dividas([])

    def test_saldo_negativo(self) -> None:
        """Saldo negativo é rejeitado."""
        with self.assertRaises(qd.ErroEntrada):
            qd.validar_dividas([{"nome": "a", "saldo": -1, "juros_mensal_pct": 1, "parcela_minima": 1}])

    def test_juros_absurdo(self) -> None:
        """Juros de 120% a.m. (provável taxa anual) são rejeitados."""
        with self.assertRaises(qd.ErroEntrada):
            qd.validar_dividas([{"nome": "a", "saldo": 1, "juros_mensal_pct": 120, "parcela_minima": 1}])

    def test_campo_ausente_e_nome_repetido(self) -> None:
        """Campo faltando e nome duplicado são rejeitados."""
        with self.assertRaises(qd.ErroEntrada):
            qd.validar_dividas([{"nome": "a", "saldo": 1, "juros_mensal_pct": 1}])
        item = {"nome": "a", "saldo": 1, "juros_mensal_pct": 1, "parcela_minima": 1}
        with self.assertRaises(qd.ErroEntrada):
            qd.validar_dividas([item, dict(item)])

    def test_booleano_nao_e_numero(self) -> None:
        """``true`` no JSON não é aceito como valor numérico."""
        with self.assertRaises(qd.ErroEntrada):
            qd.validar_dividas([{"nome": "a", "saldo": True, "juros_mensal_pct": 1, "parcela_minima": 1}])


class TestCli(unittest.TestCase):
    """Contrato da CLI: JSON, texto e código de saída 2."""

    def setUp(self) -> None:
        """Grava um arquivo de dívidas temporário válido."""
        self._dir = tempfile.TemporaryDirectory()
        self.arquivo = Path(self._dir.name) / "dividas.json"
        self.arquivo.write_text(
            json.dumps(
                [
                    {"nome": "cartão", "saldo": 3000, "juros_mensal_pct": 12, "parcela_minima": 400},
                    {"nome": "pessoal", "saldo": 5000, "juros_mensal_pct": 3, "parcela_minima": 250},
                ]
            ),
            encoding="utf-8",
        )

    def tearDown(self) -> None:
        """Remove o diretório temporário."""
        self._dir.cleanup()

    def test_json_patologico_vira_erro_de_entrada(self) -> None:
        """Aninhamento profundo e inteiro gigante saem com código 2, sem traceback."""
        for conteudo in ("[" * 100000, '[{"nome":"x","saldo":1' + "0" * 5000 + "}]"):
            self.arquivo.write_text(conteudo, encoding="utf-8")
            codigo, _, erro = _rodar([str(self.arquivo), "--orcamento", "100"])
            self.assertEqual(codigo, 2)
            self.assertIn("JSON inválido", erro)

    def test_json_ambas(self) -> None:
        """--json com ambas as estratégias inclui comparação."""
        codigo, saida, _ = _rodar([str(self.arquivo), "--orcamento", "1200", "--json"])
        self.assertEqual(codigo, 0)
        dados = json.loads(saida)
        self.assertEqual(len(dados["estrategias"]), 2)
        self.assertIn("comparacao", dados)

    def test_texto_mostra_teto_atingido(self) -> None:
        """Dívida com teto esgotado aparece na saída texto com o mês do teto."""
        self.arquivo.write_text(
            json.dumps([{"nome": "cartão", "saldo": 18000, "juros_mensal_pct": 9, "parcela_minima": 1000,
                         "teto_encargos": 18000}]),
            encoding="utf-8",
        )
        codigo, saida, _ = _rodar([str(self.arquivo), "--orcamento", "1000", "--estrategia", "avalanche"])
        self.assertEqual(codigo, 0)
        self.assertIn("teto legal de encargos atingido no mês", saida)

    def test_texto(self) -> None:
        """Saída texto mostra meses e juros em reais."""
        codigo, saida, _ = _rodar([str(self.arquivo), "--orcamento", "1200", "--estrategia", "avalanche"])
        self.assertEqual(codigo, 0)
        self.assertIn("Meses até quitar", saida)
        self.assertIn("R$", saida)

    def test_orcamento_negativo_sai_com_2(self) -> None:
        """Orçamento negativo encerra com código 2 e mensagem em stderr."""
        codigo, _, erro = _rodar([str(self.arquivo), "--orcamento", "-5"])
        self.assertEqual(codigo, 2)
        self.assertIn("erro:", erro)

    def test_arquivo_inexistente_sai_com_2(self) -> None:
        """Arquivo ausente encerra com código 2."""
        codigo, _, _ = _rodar([str(self.arquivo) + ".nada", "--orcamento", "100"])
        self.assertEqual(codigo, 2)

    def test_max_meses_fora_da_faixa(self) -> None:
        """--max-meses 0 encerra com código 2."""
        codigo, _, _ = _rodar([str(self.arquivo), "--orcamento", "100", "--max-meses", "0"])
        self.assertEqual(codigo, 2)


if __name__ == "__main__":
    unittest.main()
