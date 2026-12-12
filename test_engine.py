# -*- coding: utf-8 -*-
"""Tests del motor determinista de Dropi Shield v3.0.
Ejecutar: python -m unittest test_engine  |  python -m pytest test_engine.py
"""

import unittest

import engine
from engine import *


def score(**kw):
    """Helper: score con defaults estables (CO, dia, monto bajo)."""
    base = dict(
        delivery_probability=0.9,
        return_probability=None,
        horas_desde_pedido=10,
        hora_pedido=12,
        monto=1000.0,
        pais="CO",
    )
    base.update(kw)
    return calcular_score(**base)


def fraude(**kw):
    """Helper: caso de fraude limpio por defecto (sin senales)."""
    base = dict(
        telefono="3001234567",
        nombre="Maria Perez",
        direccion="Calle 45 12-30",
        monto=89900.0,
        pais="CO",
        producto_nombre="Faja reductora",
        score_direccion=5,
        return_probability=None,
        buyer_type=None,
        risk_label=None,
        pedidos_lote=None,
        ticket_promedio=None,
        pedidos_zona_48h=0,
        pedidos_zona_umbral=0,
    )
    base.update(kw)
    return calcular_fraude(**base)


# ===========================================================================
# GRUPO 1 — TestScoringBase (15 tests)
# ===========================================================================
class TestScoringBase(unittest.TestCase):

    def test_delivery_escala_0_1(self):
        self.assertEqual(score(delivery_probability=0.9)["score_base"], 90.0)

    def test_delivery_escala_100(self):
        self.assertEqual(score(delivery_probability=90)["score_base"], 90.0)

    def test_ceros_ambos_datos_insuficientes(self):
        r = score(delivery_probability=0, return_probability=0)
        self.assertTrue(r["datos_insuficientes"])
        self.assertEqual(r["score_base"], 50.0)
        self.assertEqual(r["semaforo"], "BLANCO")

    def test_none_ambos_datos_insuficientes(self):
        r = score(delivery_probability=None, return_probability=None)
        self.assertTrue(r["datos_insuficientes"])
        self.assertEqual(r["semaforo"], "BLANCO")

    def test_delivery_medio_score_base_50(self):
        self.assertEqual(score(delivery_probability=0.5)["score_base"], 50.0)

    def test_delivery_uno_score_base_100(self):
        self.assertEqual(score(delivery_probability=1.0)["score_base"], 100.0)

    def test_delivery_cero_con_return_valido(self):
        r = score(delivery_probability=0.0, return_probability=0.5)
        self.assertFalse(r["datos_insuficientes"])
        self.assertEqual(r["score_base"], 0.0)

    def test_vip_en_0_85(self):
        self.assertTrue(score(delivery_probability=0.85)["vip"])

    def test_vip_no_en_0_84(self):
        self.assertFalse(score(delivery_probability=0.84)["vip"])

    def test_vip_escala_100(self):
        self.assertTrue(score(delivery_probability=85)["vip"])

    def test_clamp_inferior(self):
        r = score(
            delivery_probability=0.1,
            horas_desde_pedido=100,
            hora_pedido=3,
            monto=600000.0,
        )
        self.assertGreaterEqual(r["score_final"], 0.0)

    def test_clamp_superior(self):
        r = score(delivery_probability=1.5, horas_desde_pedido=1, hora_pedido=12)
        self.assertLessEqual(r["score_final"], 100.0)

    def test_uno_sin_ajustes_verde(self):
        r = score(delivery_probability=1.0, horas_desde_pedido=1, hora_pedido=12)
        self.assertEqual(r["score_final"], 100.0)
        self.assertEqual(r["semaforo"], "VERDE")

    def test_cero_punto_tres_rojo(self):
        r = score(delivery_probability=0.3, horas_desde_pedido=1, hora_pedido=12)
        self.assertEqual(r["score_final"], 30.0)
        self.assertEqual(r["semaforo"], "ROJO")

    def test_cero_punto_seis_amarillo(self):
        r = score(delivery_probability=0.6, horas_desde_pedido=1, hora_pedido=12)
        self.assertEqual(r["score_final"], 60.0)
        self.assertEqual(r["semaforo"], "AMARILLO")


# ===========================================================================
# GRUPO 2 — TestAjusteHorario (12 tests)
# ===========================================================================
class TestAjusteHorario(unittest.TestCase):

    def test_hora_12(self):
        self.assertEqual(score(hora_pedido=12)["ajuste_hora"], 0)

    def test_hora_6(self):
        self.assertEqual(score(hora_pedido=6)["ajuste_hora"], 0)

    def test_hora_22(self):
        self.assertEqual(score(hora_pedido=22)["ajuste_hora"], 0)

    def test_hora_23(self):
        self.assertEqual(score(hora_pedido=23)["ajuste_hora"], -5)

    def test_hora_0(self):
        self.assertEqual(score(hora_pedido=0)["ajuste_hora"], -5)

    def test_hora_1(self):
        self.assertEqual(score(hora_pedido=1)["ajuste_hora"], -10)

    def test_hora_5(self):
        self.assertEqual(score(hora_pedido=5)["ajuste_hora"], -10)

    def test_hora_3(self):
        self.assertEqual(score(hora_pedido=3)["ajuste_hora"], -10)

    def test_horas_10(self):
        self.assertEqual(score(horas_desde_pedido=10)["ajuste_tiempo"], 0)

    def test_horas_30(self):
        self.assertEqual(score(horas_desde_pedido=30)["ajuste_tiempo"], -5)

    def test_horas_60(self):
        self.assertEqual(score(horas_desde_pedido=60)["ajuste_tiempo"], -10)

    def test_horas_80(self):
        self.assertEqual(score(horas_desde_pedido=80)["ajuste_tiempo"], -15)


# ===========================================================================
# GRUPO 3 — TestReglasSagradas (24 tests)
# ===========================================================================
class TestReglasSagradas(unittest.TestCase):

    # R2 — nunca bloquea, solo recomienda
    def test_r2_rojo_no_bloquea(self):
        r = score(delivery_probability=0.3)
        self.assertIsInstance(r, dict)
        self.assertEqual(r["semaforo"], "ROJO")

    def test_r2_rojo_conserva_valores(self):
        r = score(delivery_probability=0.3)
        self.assertIsNotNone(r["score_final"])
        self.assertFalse(r["datos_insuficientes"])

    def test_r2_override_baja_verde_a_amarillo(self):
        self.assertEqual(aplicar_override_fraude("VERDE", "PRECAUCION"), "AMARILLO")

    def test_r2_override_nunca_sube(self):
        self.assertEqual(aplicar_override_fraude("AMARILLO", "LIMPIO"), "AMARILLO")

    def test_r2_fraude_probable_sin_excepcion(self):
        self.assertEqual(
            aplicar_override_fraude("ROJO", "FRAUDE_PROBABLE"), "ROJO"
        )

    # R3 — create_order no existe en el engine
    def test_r3_no_create_order(self):
        self.assertNotIn("create_order", dir(engine))

    def test_r3_no_crear_orden(self):
        self.assertFalse(hasattr(engine, "crear_orden"))

    def test_r3_no_generate_guide(self):
        self.assertFalse(any("guide" in n for n in dir(engine)))

    # R6 — tool que falla -> score_base 50
    def test_r6_none_datos_insuficientes(self):
        r = score(delivery_probability=None, return_probability=None)
        self.assertTrue(r["datos_insuficientes"])

    def test_r6_score_base_cincuenta(self):
        r = score(delivery_probability=None, return_probability=None)
        self.assertEqual(r["score_base"], 50.0)

    # R7 — datos protegidos en formato parcial
    def test_r7_telefono_parcial(self):
        self.assertEqual(formatear_telefono_parcial("3001234567"), "300***4567")

    def test_r7_telefono_parcial_sin_dato_completo(self):
        parcial = formatear_telefono_parcial("3001234567")
        self.assertNotIn("3001234567", parcial)

    # R8 — simulacion/proyeccion marcada: clasificacion siempre presente
    def test_r8_clasificacion_presente(self):
        r = calcular_rentabilidad(100000, 30000, 10000, 0.04, "CO")
        self.assertIn("clasificacion", r)

    def test_r8_clasificacion_valida(self):
        r = calcular_rentabilidad(100000, 30000, 10000, 0.04, "CO")
        self.assertIn(
            r["clasificacion"],
            ["MUY_RENTABLE", "RENTABLE", "MARGINAL", "NO_RENTABLE"],
        )

    # R9 — prepago como promocion
    def test_r9_d6_prepago(self):
        r = fraude(return_probability=0.7)
        self.assertTrue(r["recomendacion_prepago"])

    def test_r9_sin_d6_sin_prepago(self):
        self.assertFalse(fraude()["recomendacion_prepago"])

    # R10 — sin inventar datos: todas las claves presentes
    def test_r10_claves_score(self):
        r = score(delivery_probability=None)
        self.assertEqual(
            set(r.keys()),
            {
                "score_base", "ajuste_tiempo", "ajuste_hora", "ajuste_monto",
                "score_final", "semaforo", "vip", "datos_insuficientes",
            },
        )

    def test_r10_claves_rentabilidad(self):
        r = calcular_rentabilidad(100000, 30000, 10000, 0.04, "CO")
        self.assertEqual(
            set(r.keys()),
            {
                "margen_bruto", "pct_bruto", "iva", "imp_especial",
                "carga_fiscal_total", "margen_post_impuestos", "tasa_riesgo",
                "fuente_riesgo", "costo_devolucion", "margen_ajustado",
                "pct_ajustado", "clasificacion", "punto_quiebre",
            },
        )

    def test_r10_claves_fraude(self):
        r = fraude()
        self.assertEqual(
            set(r.keys()),
            {
                "detectores_activos", "puntos", "score_fraude",
                "nivel_fraude", "recomendacion_prepago",
            },
        )

    # R11 — watch list: telefono normalizado solo digitos
    def test_r11_normaliza_digitos(self):
        self.assertEqual(normalizar_telefono("+57 300 123 4567"), "573001234567")

    def test_r11_quita_formato(self):
        self.assertEqual(normalizar_telefono("+57 (300) 123-4567"), "573001234567")

    # R12 — monto >= umbral_muy_alto -> -20
    def test_r12_co_muy_alto(self):
        self.assertEqual(score(monto=600000.0, pais="CO")["ajuste_monto"], -20)

    def test_r12_mx_muy_alto(self):
        self.assertEqual(score(monto=3000.0, pais="MX")["ajuste_monto"], -20)

    def test_r12_ve_muy_alto(self):
        self.assertEqual(score(monto=130.0, pais="VE")["ajuste_monto"], -20)


# ===========================================================================
# GRUPO 4 — TestUmbralesPorPais (34 tests: 3 por pais + banda alta)
# ===========================================================================
class TestUmbralesPorPais(unittest.TestCase):

    # Colombia
    def test_co_bajo(self):
        self.assertEqual(score(pais="CO", monto=50000.0)["ajuste_monto"], 0)

    def test_co_entre(self):
        self.assertEqual(score(pais="CO", monto=150000.0)["ajuste_monto"], 0)

    def test_co_muy_alto(self):
        self.assertEqual(score(pais="CO", monto=600000.0)["ajuste_monto"], -20)

    def test_co_banda_alta(self):
        self.assertEqual(score(pais="CO", monto=300000.0)["ajuste_monto"], -10)

    # Mexico
    def test_mx_bajo(self):
        self.assertEqual(score(pais="MX", monto=200.0)["ajuste_monto"], 0)

    def test_mx_entre(self):
        self.assertEqual(score(pais="MX", monto=800.0)["ajuste_monto"], 0)

    def test_mx_muy_alto(self):
        self.assertEqual(score(pais="MX", monto=3000.0)["ajuste_monto"], -20)

    # Ecuador
    def test_ec_bajo(self):
        self.assertEqual(score(pais="EC", monto=10.0)["ajuste_monto"], 0)

    def test_ec_entre(self):
        self.assertEqual(score(pais="EC", monto=40.0)["ajuste_monto"], 0)

    def test_ec_muy_alto(self):
        self.assertEqual(score(pais="EC", monto=130.0)["ajuste_monto"], -20)

    # Peru
    def test_pe_bajo(self):
        self.assertEqual(score(pais="PE", monto=50.0)["ajuste_monto"], 0)

    def test_pe_entre(self):
        self.assertEqual(score(pais="PE", monto=150.0)["ajuste_monto"], 0)

    def test_pe_muy_alto(self):
        self.assertEqual(score(pais="PE", monto=500.0)["ajuste_monto"], -20)

    # Chile
    def test_cl_bajo(self):
        self.assertEqual(score(pais="CL", monto=10000.0)["ajuste_monto"], 0)

    def test_cl_entre(self):
        self.assertEqual(score(pais="CL", monto=35000.0)["ajuste_monto"], 0)

    def test_cl_muy_alto(self):
        self.assertEqual(score(pais="CL", monto=120000.0)["ajuste_monto"], -20)

    # Panama
    def test_pa_bajo(self):
        self.assertEqual(score(pais="PA", monto=10.0)["ajuste_monto"], 0)

    def test_pa_entre(self):
        self.assertEqual(score(pais="PA", monto=40.0)["ajuste_monto"], 0)

    def test_pa_muy_alto(self):
        self.assertEqual(score(pais="PA", monto=130.0)["ajuste_monto"], -20)

    # Paraguay
    def test_py_bajo(self):
        self.assertEqual(score(pais="PY", monto=100000.0)["ajuste_monto"], 0)

    def test_py_entre(self):
        self.assertEqual(score(pais="PY", monto=280000.0)["ajuste_monto"], 0)

    def test_py_muy_alto(self):
        self.assertEqual(score(pais="PY", monto=950000.0)["ajuste_monto"], -20)

    # Argentina
    def test_ar_bajo(self):
        self.assertEqual(score(pais="AR", monto=10000.0)["ajuste_monto"], 0)

    def test_ar_entre(self):
        self.assertEqual(score(pais="AR", monto=35000.0)["ajuste_monto"], 0)

    def test_ar_muy_alto(self):
        self.assertEqual(score(pais="AR", monto=120000.0)["ajuste_monto"], -20)

    # Guatemala
    def test_gt_bajo(self):
        self.assertEqual(score(pais="GT", monto=100.0)["ajuste_monto"], 0)

    def test_gt_entre(self):
        self.assertEqual(score(pais="GT", monto=300.0)["ajuste_monto"], 0)

    def test_gt_muy_alto(self):
        self.assertEqual(score(pais="GT", monto=1000.0)["ajuste_monto"], -20)

    # Costa Rica
    def test_cr_bajo(self):
        self.assertEqual(score(pais="CR", monto=5000.0)["ajuste_monto"], 0)

    def test_cr_entre(self):
        self.assertEqual(score(pais="CR", monto=20000.0)["ajuste_monto"], 0)

    def test_cr_muy_alto(self):
        self.assertEqual(score(pais="CR", monto=65000.0)["ajuste_monto"], -20)

    # Venezuela
    def test_ve_bajo(self):
        self.assertEqual(score(pais="VE", monto=10.0)["ajuste_monto"], 0)

    def test_ve_entre(self):
        self.assertEqual(score(pais="VE", monto=40.0)["ajuste_monto"], 0)

    def test_ve_muy_alto(self):
        self.assertEqual(score(pais="VE", monto=130.0)["ajuste_monto"], -20)

    # Banda alta (-10) y consistencia de la tabla
    def test_banda_alta_negativa(self):
        for pais in MONEDAS:
            f = get_moneda(pais)
            r = score(pais=pais, monto=f["umbral_alto"])
            self.assertEqual(r["ajuste_monto"], -10, pais)

    def test_orden_umbrales(self):
        for pais in MONEDAS:
            f = get_moneda(pais)
            self.assertLess(f["umbral_bajo"], f["umbral_alto"], pais)
            self.assertLess(f["umbral_alto"], f["umbral_muy_alto"], pais)

    def test_ochos_paises_fiscal(self):
        for pais in MONEDAS:
            f = get_moneda(pais)
            self.assertGreaterEqual(f["iva"], 0.0, pais)
            self.assertGreaterEqual(f["imp_especial"], 0.0, pais)
            self.assertGreater(f["tasa_rto"], 0.0, pais)


# ===========================================================================
# GRUPO 5 — TestRentabilidadNeta (15 tests)
# ===========================================================================
class TestRentabilidadNeta(unittest.TestCase):

    def test_margen_bruto_formula(self):
        r = calcular_rentabilidad(100000, 30000, 10000, 0.04, "CO")
        self.assertAlmostEqual(r["margen_bruto"], 56000.0, places=6)

    def test_iva_colombia_19(self):
        r = calcular_rentabilidad(100000, 30000, 10000, 0.04, "CO")
        self.assertAlmostEqual(r["iva"], 19000.0, places=6)

    def test_mexico_sin_zona_fronteriza(self):
        r = calcular_rentabilidad(1000, 300, 100, 0.04, "MX")
        self.assertAlmostEqual(r["imp_especial"], 0.0, places=6)

    def test_mexico_zona_fronteriza(self):
        r = calcular_rentabilidad(
            1000, 300, 100, 0.04, "MX", zona_fronteriza_mx=True
        )
        self.assertAlmostEqual(r["imp_especial"], 80.0, places=6)

    def test_venezuela_igtf_3(self):
        r = calcular_rentabilidad(100, 30, 10, 0.04, "VE")
        self.assertAlmostEqual(r["imp_especial"], 3.0, places=6)

    def test_argentina_iibb_3_5(self):
        r = calcular_rentabilidad(1000, 300, 100, 0.04, "AR")
        self.assertAlmostEqual(r["imp_especial"], 35.0, places=6)

    def test_fuente_huella_digital(self):
        r = calcular_rentabilidad(
            100000, 30000, 10000, 0.04, "CO", delivery_probability=0.9
        )
        self.assertEqual(r["fuente_riesgo"], "huella_digital")

    def test_fuente_tasa_pais(self):
        r = calcular_rentabilidad(100000, 30000, 10000, 0.04, "CO")
        self.assertEqual(r["fuente_riesgo"], "tasa_pais")

    def test_tasa_riesgo_desde_delivery(self):
        r = calcular_rentabilidad(
            100000, 30000, 10000, 0.04, "CO", delivery_probability=0.9
        )
        self.assertAlmostEqual(r["tasa_riesgo"], 0.1, places=6)

    def test_tasa_riesgo_escala_100(self):
        r = calcular_rentabilidad(
            100000, 30000, 10000, 0.04, "CO", delivery_probability=90
        )
        self.assertAlmostEqual(r["tasa_riesgo"], 0.1, places=6)

    def test_clasificacion_muy_rentable(self):
        r = calcular_rentabilidad(100000, 30000, 10000, 0.04, "CO")
        self.assertEqual(r["clasificacion"], "MUY_RENTABLE")

    def test_clasificacion_rentable(self):
        r = calcular_rentabilidad(100000, 50000, 5000, 0.04, "CO")
        self.assertEqual(r["clasificacion"], "RENTABLE")
        self.assertGreater(r["pct_ajustado"], 0)
        self.assertLessEqual(r["pct_ajustado"], 20)

    def test_clasificacion_marginal(self):
        r = calcular_rentabilidad(100000, 71300, 5000, 0.04, "CO")
        self.assertEqual(r["clasificacion"], "MARGINAL")
        self.assertGreaterEqual(r["pct_ajustado"], -5)
        self.assertLessEqual(r["pct_ajustado"], 0)

    def test_clasificacion_no_rentable(self):
        r = calcular_rentabilidad(100000, 76000, 5000, 0.04, "CO")
        self.assertEqual(r["clasificacion"], "NO_RENTABLE")
        self.assertLess(r["pct_ajustado"], -5)

    def test_punto_quiebre_envio_cero(self):
        r = calcular_rentabilidad(100000, 30000, 0, 0.04, "CO")
        self.assertEqual(r["punto_quiebre"], 100.0)


# ===========================================================================
# GRUPO 6 — TestModoEscuadron (10 tests)
# ===========================================================================
class TestModoEscuadron(unittest.TestCase):

    def test_prioridad_positiva(self):
        self.assertGreater(calcular_prioridad(85, 0.2, 15.5), 0.0)

    def test_prioridad_cero_sin_margen(self):
        self.assertEqual(calcular_prioridad(85, 0.2, 0.0), 0.0)
        self.assertEqual(calcular_prioridad(85, 0.2, -5.0), 0.0)

    def test_mayor_score_mayor_prioridad(self):
        self.assertGreater(
            calcular_prioridad(90, 0.2, 10), calcular_prioridad(70, 0.2, 10)
        )

    def test_menor_tasa_mayor_prioridad(self):
        self.assertGreater(
            calcular_prioridad(85, 0.1, 10), calcular_prioridad(85, 0.5, 10)
        )

    def test_mayor_margen_mayor_prioridad(self):
        self.assertGreater(
            calcular_prioridad(85, 0.2, 20), calcular_prioridad(85, 0.2, 8)
        )

    def test_vip_mayor_prioridad(self):
        vip = score(delivery_probability=0.85)["score_final"]
        verde = score(delivery_probability=0.82)["score_final"]
        self.assertGreater(
            calcular_prioridad(vip, 0.2, 15), calcular_prioridad(verde, 0.2, 15)
        )

    def test_d2_no_activa_sin_lote(self):
        self.assertNotIn("D2", fraude()["detectores_activos"])

    def test_d7_no_activa_sin_lote(self):
        self.assertNotIn("D7", fraude()["detectores_activos"])

    def test_d2_mismo_telefono_nombre_distinto(self):
        lote = [
            {
                "telefono": "3001234567",
                "nombre": "Carlos Gomez",
                "direccion": "Cra 7 45-10",
            }
        ]
        r = fraude(pedidos_lote=lote)
        self.assertIn("D2", r["detectores_activos"])
        self.assertGreaterEqual(r["score_fraude"], 40)

    def test_d7_direccion_duplicada_nombre_distinto(self):
        lote = [
            {
                "telefono": "3105551234",
                "nombre": "Carlos Gomez",
                "direccion": "calle 45 12 30",
            }
        ]
        r = fraude(direccion="Calle 45 #12-30", pedidos_lote=lote)
        self.assertIn("D7", r["detectores_activos"])


# ===========================================================================
# GRUPO 7 — TestDeteccionFraude (11 tests)
# ===========================================================================
class TestDeteccionFraude(unittest.TestCase):

    def test_d1_nombre_test(self):
        self.assertIn("D1", fraude(nombre="Test")["detectores_activos"])

    def test_d1_nombre_juan(self):
        self.assertIn("D1", fraude(nombre="Juan")["detectores_activos"])

    def test_d1_nombre_completo_no_activa(self):
        r = fraude(nombre="Maria Garcia")
        self.assertNotIn("D1", r["detectores_activos"])
        self.assertEqual(r["score_fraude"], 0)

    def test_d6_activo(self):
        r = fraude(return_probability=0.65)
        self.assertIn("D6", r["detectores_activos"])
        self.assertTrue(r["recomendacion_prepago"])

    def test_d6_no_activo(self):
        r = fraude(return_probability=0.5)
        self.assertNotIn("D6", r["detectores_activos"])
        self.assertFalse(r["recomendacion_prepago"])

    def test_d5_repetidos(self):
        self.assertIn("D5", fraude(telefono="3000000000")["detectores_activos"])

    def test_d5_normal(self):
        self.assertNotIn("D5", fraude(telefono="3001234567")["detectores_activos"])

    def test_d5_secuencia(self):
        self.assertIn("D5", fraude(telefono="123456789")["detectores_activos"])

    def test_d4_activo(self):
        r = fraude(monto=5000, ticket_promedio=1000)
        self.assertIn("D4", r["detectores_activos"])

    def test_d4_no_activo(self):
        r = fraude(monto=2500, ticket_promedio=1000)
        self.assertNotIn("D4", r["detectores_activos"])

    def test_d8_solo_no_suma(self):
        r = fraude(producto_nombre="Laptop Gaming")
        self.assertEqual(r["score_fraude"], 0)
        self.assertEqual(r["detectores_activos"], [])
        self.assertEqual(r["nivel_fraude"], "LIMPIO")


if __name__ == "__main__":
    unittest.main(verbosity=2)
