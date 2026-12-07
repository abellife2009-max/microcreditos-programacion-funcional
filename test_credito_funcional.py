import unittest

from credito_funcional import DictamenCredito, SolicitudEvaluacion, evaluar


class PruebasCredito(unittest.TestCase):
    def comprobar(self, vip: bool, score: int, monto: float, ingresos: float,
                  aprobado: bool, cuota: float, tasa: float) -> None:
        entrada = SolicitudEvaluacion("001", ingresos, 0.0, vip, monto, 10, score, "2026-12-06")
        esperado = DictamenCredito("001", aprobado, cuota, tasa, entrada.fecha)
        for _ in range(3):
            self.assertEqual(evaluar(entrada), esperado)

    def test_aprobada_vip(self) -> None:
        self.comprobar(True, 720, 1000, 500, True, 109.0, 0.09)

    def test_aprobada_estandar(self) -> None:
        self.comprobar(False, 650, 1000, 500, True, 112.0, 0.12)

    def test_score_insuficiente(self) -> None:
        self.comprobar(True, 649, 1000, 500, False, 112.0, 0.12)

    def test_capacidad_excedida(self) -> None:
        self.comprobar(True, 810, 1000, 275, False, 112.0, 0.12)

    def test_cuota_igual_a_capacidad(self) -> None:
        self.comprobar(False, 650, 1250, 350, True, 140.0, 0.12)


if __name__ == "__main__":
    unittest.main(verbosity=2)
