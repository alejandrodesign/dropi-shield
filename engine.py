# -*- coding: utf-8 -*-
"""Dropi Shield v3.0 — Engine
Motor determinista que espeja la logica del SKILL.md.
No es para operar: existe para verificar la logica con tests.
Autor: Dropi Shield Team | Hackathon Dic 2026
"""

import re
import unicodedata
from typing import Any, Dict, List, Optional

# ---------------------------------------------------------------------------
# BLOQUE 2 — TABLA MONEDAS (umbrales y fiscalidad)
# ---------------------------------------------------------------------------
MONEDAS: Dict[str, Dict[str, Any]] = {
    "CO": {"moneda": "COP", "umbral_bajo": 100000, "umbral_alto": 200000,
           "umbral_muy_alto": 500000, "costo_dev": 18000,
           "iva": 0.19, "imp_especial": 0.0, "tasa_rto": 0.27},
    "MX": {"moneda": "MXN", "umbral_bajo": 500, "umbral_alto": 1000,
           "umbral_muy_alto": 2500, "costo_dev": 120,
           "iva": 0.16, "imp_especial": 0.08, "tasa_rto": 0.32},
    "EC": {"moneda": "USD", "umbral_bajo": 25, "umbral_alto": 50,
           "umbral_muy_alto": 125, "costo_dev": 5,
           "iva": 0.13, "imp_especial": 0.0, "tasa_rto": 0.24},
    "PE": {"moneda": "PEN", "umbral_bajo": 95, "umbral_alto": 190,
           "umbral_muy_alto": 475, "costo_dev": 15,
           "iva": 0.18, "imp_especial": 0.0, "tasa_rto": 0.26},
    "CL": {"moneda": "CLP", "umbral_bajo": 22500, "umbral_alto": 45000,
           "umbral_muy_alto": 112500, "costo_dev": 5000,
           "iva": 0.19, "imp_especial": 0.0, "tasa_rto": 0.28},
    "PA": {"moneda": "USD", "umbral_bajo": 25, "umbral_alto": 50,
           "umbral_muy_alto": 125, "costo_dev": 5,
           "iva": 0.07, "imp_especial": 0.0, "tasa_rto": 0.17},
    "PY": {"moneda": "PYG", "umbral_bajo": 180000, "umbral_alto": 360000,
           "umbral_muy_alto": 900000, "costo_dev": 30000,
           "iva": 0.10, "imp_especial": 0.0, "tasa_rto": 0.21},
    "AR": {"moneda": "ARS", "umbral_bajo": 22500, "umbral_alto": 45000,
           "umbral_muy_alto": 112500, "costo_dev": 3000,
           "iva": 0.21, "imp_especial": 0.035, "tasa_rto": 0.31},
    "GT": {"moneda": "GTQ", "umbral_bajo": 190, "umbral_alto": 380,
           "umbral_muy_alto": 950, "costo_dev": 35,
           "iva": 0.12, "imp_especial": 0.0, "tasa_rto": 0.25},
    "CR": {"moneda": "CRC", "umbral_bajo": 12500, "umbral_alto": 25000,
           "umbral_muy_alto": 62500, "costo_dev": 3000,
           "iva": 0.13, "imp_especial": 0.0, "tasa_rto": 0.21},
    "VE": {"moneda": "USD", "umbral_bajo": 25, "umbral_alto": 50,
           "umbral_muy_alto": 125, "costo_dev": 4,
           "iva": 0.16, "imp_especial": 0.03, "tasa_rto": 0.22},
}

PUNTOS_FRAUDE: Dict[str, int] = {
    "D1": 25, "D2": 40, "D3": 15, "D4": 20,
    "D5": 15, "D6": 35, "D7": 20, "D8": 10,
}

NOMBRES_GENERICOS = [
    "juan", "test", "prueba", "cliente", "comprador",
    "pedro", "maria", "jose", "ana", "usuario",
]

KEYWORDS_PRODUCTO_RIESGO = [
    "tv", "smart tv", "celular", "tablet", "laptop", "iphone",
    "samsung", "gaming", "consola", "talla", "xs", "xl", "xxl",
    "talle", "premium", "importado", "original", "gold",
    "platinum", "pro", "adelgazante", "quemador", "proteina",
]


# ---------------------------------------------------------------------------
# UTILIDADES DE NORMALIZACION (R7, R11)
# ---------------------------------------------------------------------------
def normalizar_texto(texto: Optional[str]) -> str:
    """Lowercase, sin tildes, sin puntuacion."""
    if texto is None:
        return ""
    s = unicodedata.normalize("NFD", str(texto))
    s = "".join(ch for ch in s if unicodedata.category(ch) != "Mn")
    s = s.lower().strip()
    s = re.sub(r"[^a-z0-9\s]", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s


def normalizar_telefono(telefono: Optional[str]) -> str:
    """R11: telefono normalizado = solo digitos."""
    if telefono is None:
        return ""
    return re.sub(r"\D", "", str(telefono))


def formatear_telefono_parcial(telefono: Optional[str]) -> str:
    """R7: dato protegido, formato parcial '300***4567'."""
    t = normalizar_telefono(telefono)
    if len(t) < 8:
        return t
    return t[:3] + "***" + t[-4:]


def get_moneda(pais: str) -> Dict[str, Any]:
    """Retorna la fila MONEDAS del pais. KeyError si no existe."""
    return MONEDAS[pais]


# ---------------------------------------------------------------------------
# BLOQUE 1 — SEMAFORO (scoring de riesgo de entrega)
# ---------------------------------------------------------------------------
def calcular_score(
    delivery_probability: Optional[float],
    return_probability: Optional[float],
    horas_desde_pedido: float,
    hora_pedido: int,
    monto: float,
    pais: str,
) -> Dict[str, Any]:
    """Score de riesgo 0-100 con semaforo, VIP y datos insuficientes."""
    fila = get_moneda(pais)

    # PASO 1 — score_base
    if delivery_probability is None:
        datos_insuficientes = True
    elif delivery_probability == 0 and (
        return_probability is None or return_probability == 0
    ):
        datos_insuficientes = True
    else:
        datos_insuficientes = False

    if datos_insuficientes:
        score_base = 50.0
    else:
        d = float(delivery_probability)  # type: ignore[arg-type]
        score_base = d * 100.0 if d < 2 else d

    # PASO 2 — ajustes acumulativos
    horas = float(horas_desde_pedido or 0)
    if horas < 24:
        ajuste_tiempo = 0
    elif horas < 48:
        ajuste_tiempo = -5
    elif horas <= 72:
        ajuste_tiempo = -10
    else:
        ajuste_tiempo = -15

    hora = int(hora_pedido)
    if 6 <= hora <= 22:
        ajuste_hora = 0
    elif hora == 23 or hora == 0:
        ajuste_hora = -5
    elif 1 <= hora <= 5:
        ajuste_hora = -10
    else:
        ajuste_hora = 0

    monto_f = float(monto or 0)
    if monto_f >= fila["umbral_muy_alto"]:
        ajuste_monto = -20
    elif monto_f >= fila["umbral_alto"]:
        ajuste_monto = -10
    else:
        ajuste_monto = 0

    # PASO 3 — score_final (clamp)
    score_final = max(
        0.0, min(100.0, score_base + ajuste_tiempo + ajuste_hora + ajuste_monto)
    )

    # PASO 4 — semaforo
    if datos_insuficientes:
        semaforo = "BLANCO"
    elif score_final > 80:
        semaforo = "VERDE"
    elif score_final >= 50:
        semaforo = "AMARILLO"
    else:
        semaforo = "ROJO"

    # VIP
    vip = False
    if not datos_insuficientes and delivery_probability is not None:
        d = float(delivery_probability)
        limite = 0.85 if d < 2 else 85.0
        vip = d >= limite

    return {
        "score_base": score_base,
        "ajuste_tiempo": ajuste_tiempo,
        "ajuste_hora": ajuste_hora,
        "ajuste_monto": ajuste_monto,
        "score_final": score_final,
        "semaforo": semaforo,
        "vip": vip,
        "datos_insuficientes": datos_insuficientes,
    }


# ---------------------------------------------------------------------------
# BLOQUE 3 — RENTABILIDAD NETA (6 pasos)
# ---------------------------------------------------------------------------
def calcular_rentabilidad(
    precio_venta: float,
    costo_producto: float,
    costo_envio: float,
    comision_dropi: float,
    pais: str,
    delivery_probability: Optional[float] = None,
    zona_fronteriza_mx: bool = False,
) -> Dict[str, Any]:
    """Margen neto real: bruto -> fiscal -> riesgo -> clasificacion -> quiebre."""
    fila = get_moneda(pais)
    precio = float(precio_venta)

    # PASO 1 — margen bruto
    margen_bruto = precio - float(costo_producto) - float(costo_envio) - (
        precio * float(comision_dropi)
    )
    pct_bruto = (margen_bruto / precio * 100.0) if precio else 0.0

    # PASO 2 — carga fiscal
    iva = precio * fila["iva"]
    imp_esp = precio * fila["imp_especial"]
    if pais == "MX" and not zona_fronteriza_mx:
        imp_esp = 0.0
    carga_fiscal_total = iva + imp_esp
    margen_post_impuestos = margen_bruto - carga_fiscal_total

    # PASO 3 — tasa de riesgo
    if delivery_probability is not None:
        if float(delivery_probability) <= 1.0:
            tasa_riesgo = 1 - float(delivery_probability)
        else:
            tasa_riesgo = 1 - (float(delivery_probability) / 100.0)
        fuente_riesgo = "huella_digital"
    else:
        tasa_riesgo = float(fila["tasa_rto"])
        fuente_riesgo = "tasa_pais"

    costo_devolucion = (float(costo_envio) * 2) * tasa_riesgo

    # PASO 4 — margen ajustado
    margen_ajustado = margen_post_impuestos - costo_devolucion
    pct_ajustado = (margen_ajustado / precio * 100.0) if precio else 0.0

    # PASO 5 — clasificacion
    if pct_ajustado > 20:
        clasificacion = "MUY_RENTABLE"
    elif pct_ajustado > 0:
        clasificacion = "RENTABLE"
    elif pct_ajustado >= -5:
        clasificacion = "MARGINAL"
    else:
        clasificacion = "NO_RENTABLE"

    # PASO 6 — punto de quiebre
    if (float(costo_envio) * 2) > 0:
        punto_quiebre = margen_post_impuestos / (float(costo_envio) * 2) * 100.0
    else:
        punto_quiebre = 100.0

    return {
        "margen_bruto": margen_bruto,
        "pct_bruto": pct_bruto,
        "iva": iva,
        "imp_especial": imp_esp,
        "carga_fiscal_total": carga_fiscal_total,
        "margen_post_impuestos": margen_post_impuestos,
        "tasa_riesgo": tasa_riesgo,
        "fuente_riesgo": fuente_riesgo,
        "costo_devolucion": costo_devolucion,
        "margen_ajustado": margen_ajustado,
        "pct_ajustado": pct_ajustado,
        "clasificacion": clasificacion,
        "punto_quiebre": punto_quiebre,
    }


# ---------------------------------------------------------------------------
# BLOQUE 4 — SISTEMA DE FRAUDE CRUZADO (8 detectores)
# ---------------------------------------------------------------------------
def _secuencia_inicio(digits: str) -> bool:
    """True si los digitos iniciales son una secuencia de 3+ (asc o desc)."""
    if len(digits) < 3:
        return False
    d = [int(c) for c in digits]
    n = 1
    while n < len(d) and d[n] - d[n - 1] == 1:
        n += 1
    if n >= 3:
        return True
    n = 1
    while n < len(d) and d[n - 1] - d[n] == 1:
        n += 1
    return n >= 3


def telefono_sospechoso(telefono: Optional[str], pais: str) -> bool:
    """D5: patron de telefono sospechoso (repetidos, secuencia, largo, 00)."""
    t = normalizar_telefono(telefono)
    if not t:
        return False
    if re.search(r"(\d)\1\1", t):
        return True
    if pais in ("CO", "MX") and len(t) < 10:
        return True
    if pais == "VE" and len(t) < 11:
        return True
    if pais not in ("CO", "MX", "VE") and len(t) < 8:
        return True
    if t.startswith("00"):
        return True
    return _secuencia_inicio(t)


def calcular_fraude(
    telefono: Optional[str],
    nombre: Optional[str],
    direccion: Optional[str],
    monto: float,
    pais: str,
    producto_nombre: Optional[str],
    score_direccion: int = 5,
    return_probability: Optional[float] = None,
    buyer_type: Optional[str] = None,
    risk_label: Optional[str] = None,
    pedidos_lote: Optional[List[Dict[str, Any]]] = None,
    ticket_promedio: Optional[float] = None,
    pedidos_zona_48h: int = 0,
    pedidos_zona_umbral: int = 0,
) -> Dict[str, Any]:
    """Suma puntos de los 8 detectores de fraude cruzado."""
    pedidos_lote = pedidos_lote or []
    nombre_n = normalizar_texto(nombre)
    dir_n = normalizar_texto(direccion)
    tel_n = normalizar_telefono(telefono)
    prod_n = normalizar_texto(producto_nombre)

    # D1 — Identidad fantasma (+25)
    nombre_generico = nombre_n in NOMBRES_GENERICOS or len(nombre_n.split()) < 2
    direccion_insuficiente = int(score_direccion or 0) <= 2
    tel_sospechoso = telefono_sospechoso(telefono, pais)
    activa_d1 = nombre_generico or direccion_insuficiente or tel_sospechoso

    # D2 — Multidentidad (+40): solo con multiples pedidos
    activa_d2 = False
    if len(pedidos_lote) > 0:
        for otro in pedidos_lote:
            otro_tel = normalizar_telefono(otro.get("telefono"))
            otro_nom = normalizar_texto(otro.get("nombre"))
            otro_dir = normalizar_texto(otro.get("direccion"))
            mismo_tel = bool(tel_n) and tel_n == otro_tel
            misma_dir = bool(dir_n) and dir_n == otro_dir
            if otro_nom != nombre_n and (mismo_tel or misma_dir):
                activa_d2 = True
                break

    # D3 — Zona caliente (+15)
    umbral_zona = int(pedidos_zona_umbral) if pedidos_zona_umbral else 5
    activa_d3 = int(pedidos_zona_48h or 0) >= umbral_zona + 5

    # D4 — Monto anomalo (+20)
    activa_d4 = False
    if ticket_promedio is not None and float(ticket_promedio) > 0:
        activa_d4 = float(monto) > (float(ticket_promedio) * 3)

    # D5 — Telefono sospechoso (+15)
    activa_d5 = tel_sospechoso

    # D6 — Serial returner (+35)
    activa_d6 = False
    if return_probability is not None:
        rp = float(return_probability)
        rp = rp if rp > 1 else rp * 100.0
        activa_d6 = rp >= 60

    # D7 — Direccion duplicada (+20): solo con multiples pedidos
    activa_d7 = False
    if len(pedidos_lote) > 0 and bool(dir_n):
        for otro in pedidos_lote:
            otro_dir = normalizar_texto(otro.get("direccion"))
            otro_nom = normalizar_texto(otro.get("nombre"))
            if otro_dir == dir_n and otro_nom != nombre_n:
                activa_d7 = True
                break

    # D8 — Producto alto riesgo (+10): amplificador
    activa_d8 = any(k in prod_n for k in KEYWORDS_PRODUCTO_RIESGO)

    detectores: List[str] = []
    puntos: Dict[str, int] = {}
    flags = [
        ("D1", activa_d1), ("D2", activa_d2), ("D3", activa_d3),
        ("D4", activa_d4), ("D5", activa_d5), ("D6", activa_d6),
        ("D7", activa_d7),
    ]
    for cod, flag in flags:
        if flag:
            detectores.append(cod)
            puntos[cod] = PUNTOS_FRAUDE[cod]

    if activa_d8 and detectores:
        detectores.append("D8")
        puntos["D8"] = PUNTOS_FRAUDE["D8"]

    score_fraude = sum(puntos.values())

    if score_fraude <= 10:
        nivel_fraude = "LIMPIO"
    elif score_fraude <= 25:
        nivel_fraude = "PRECAUCION"
    elif score_fraude <= 50:
        nivel_fraude = "ALTO_RIESGO"
    else:
        nivel_fraude = "FRAUDE_PROBABLE"

    return {
        "detectores_activos": detectores,
        "puntos": puntos,
        "score_fraude": score_fraude,
        "nivel_fraude": nivel_fraude,
        "recomendacion_prepago": activa_d6,
    }


def aplicar_override_fraude(semaforo_actual: str, nivel_fraude: str) -> str:
    """Override del semaforo por fraude: solo baja, nunca sube."""
    if semaforo_actual == "VERDE" and nivel_fraude == "PRECAUCION":
        return "AMARILLO"
    if semaforo_actual == "VERDE" and nivel_fraude in (
        "ALTO_RIESGO", "FRAUDE_PROBABLE"
    ):
        return "ROJO"
    if semaforo_actual == "AMARILLO" and nivel_fraude in (
        "ALTO_RIESGO", "FRAUDE_PROBABLE"
    ):
        return "ROJO"
    return semaforo_actual


# ---------------------------------------------------------------------------
# BLOQUE 5 — PRIORIZACION ESCUADRON
# ---------------------------------------------------------------------------
def calcular_prioridad(
    score_final: float, tasa_riesgo: float, margen_pct: float
) -> float:
    """prioridad = score_final * (1 - tasa_riesgo) * margen_pct. 0 si margen <= 0."""
    if margen_pct is None or float(margen_pct) <= 0:
        return 0.0
    valor = (
        float(score_final)
        * (1.0 - float(tasa_riesgo))
        * float(margen_pct)
    )
    return max(0.0, valor)


if __name__ == "__main__":
    print("Dropi Shield Engine v3.0 — OK")
