```markdown
# Changelog — Dropi Shield

## v3.0 (Diciembre 2026)

### Añadido
- Tabla Fiscal completa: IVA%, impuestos especiales y tasa RTO base para los 11 países Dropi
- Rentabilidad Neta: formula de 6 pasos (margen bruto → carga fiscal → riesgo de devolución → margen ajustado)
- Sistema de Fraude Cruzado: 8 detectores con scoring acumulativo hasta 180 puntos
  - D1 Identidad Fantasma (+25)
  - D2 Multidentidad (+40)
  - D3 Zona Caliente (+15)
  - D4 Monto Anomalo (+20)
  - D5 Telefono Sospechoso (+15)
  - D6 Serial Returner (+35)
  - D7 Direccion Duplicada (+20)
  - D8 Producto Alto Riesgo (+10, solo amplificador)
- Modo Escuadron: analisis masivo reactivo (chats pegados) y proactivo (list_orders automatico)
- Priorización compuesta: score x (1 - tasa_riesgo) x margen_pct
- Modulo Simulador con 6 escenarios de proyeccion
- Dashboard Ejecutivo expandido: bloque fraude, ciudades de riesgo top 5, tendencia semanal, KPI VIP
- Datos de contexto del sector: benchmarks verificados COD/RTO en LATAM dentro de IDENTIDAD
- engine.py: motor determinista Python que espeja la logica del SKILL.md
- test_engine.py: 120+ tests automatizados en 7 grupos
- Artifact 9: Rentability Breakdown (desglose visual de rentabilidad)
- Artifact 10: Escuadron Report (panel de analisis masivo)

### Mejorado
- Semaforo integrado con fraude cruzado: override que solo baja, nunca sube
- Detector VIP separado con grupo de despacho express en Escuadron y Rutina
- Modo Lote reemplazado por Modo Escuadron (mas potente, dos formas de activacion)
- Manejo de errores ampliado: detectores sin historial, Escuadron vacio, Simulador sin datos
- Mexico: umbrales corregidos a $500 / $1.000 / $2.500 MXN
- Venezuela: nota de municipios reforzada en validacion de ciudad

## v2.0 (Diciembre 2026)

### Añadido
- 12 Reglas Sagradas (R1-R12)
- Semaforo con ajustes por tiempo, hora y monto
- Detector VIP (delivery >= 85%)
- Watch List por sesion con importar/exportar
- Carrier Comparator por zona
- City Performance Dashboard
- Verificador de direccion (scoring 5/5)
- Manejo de objeciones del comprador
- Seguimiento post-despacho con templates por etapa
- Modo Lote (hasta 10 pedidos)
- 13 templates WhatsApp
- 8 Artifacts React
- Soporte para municipios en Venezuela
- Integracion opcional con Dropdata

## v1.0 (Diciembre 2026)

### Añadido
- Conexion MCP con 11 tools reales de Dropi
- Modulos Scout, Copilot, Guardian, Rutina
- Scoring basico con Huella Digital
- Templates WhatsApp basicos
- Soporte multi-pais (11 paises LATAM)
