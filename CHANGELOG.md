# Changelog — Dropi Shield

## v5.1 — Correcciones operativas y fiscales (2026-12)

- **R16** auto-generación de artifacts (sin pedir), **R17** operar con datos del
  usuario sin MCP, **R18** prohibición de referencias cruzadas inventadas.
- **D5 Teléfono Sospechoso** en dos bandas (+15 / +5 / 0) con prefijos VE
  (0414, 0424, 0412, 0416, 0426) nunca penalizados.
- **Comisión Dropi** sin default de 4%: siempre se pregunta al usuario.
- **Dropdata**: eliminada del setup y de las preguntas de inicio; solo se
  menciona si el usuario lo pregunta.
- **F15**: mínimos reales de TikTok Ads ($50 USD/día de campaña).
- **F26**: PASO 0 para generar la página con datos del usuario (sin catálogo).
- **Fraude**: multiplicador ×1.2 / ×1.4 / ×1.6 con 3+ detectores simultáneos.
- **MONEDAS**: Venezuela 38% RTO / 62% entrega por defecto (22% y 78%
  eliminados) · México IVA fronterizo 8% REDUCIDO (nunca 16%+8%) · Ecuador IVA 15%.
- **engine.py**: VE `tasa_rto` 0.38, EC `iva` 0.15, IVA fronterizo MX reemplaza
  al general → **167 tests en verde**.

## v5.0 — Inteligencia de negocio (2026-12)

- **R15 — Mobile-First Artifacts**: requisitos técnicos para los artifacts #1–#24.
- **19 features nuevas (F26–F44)**: Product Page Generator, Smart Order Guard,
  Cash Flow Forecast, Discount Calculator, Daily Briefing, Semáforo Masivo,
  Carrier Showdown, Profit Leaderboard, Win-Back Advisor, Store Health Score,
  Address Autocomplete, Quick Tax Calculator, Order Cloner, Risk-Adjusted
  Campaign, Smart Bundle Builder, Recontact Scheduler, Zone Profitability Map,
  Autopsia Express (+ F29 diferido a v6.0).
- **Flujo maestro** ampliado con ESCALAR.
- **Artifacts #19–#24**: Product Page, Daily Briefing, Carrier Showdown,
  Cash Flow Forecast, Zone Profitability Map, Health Score.
- **engine.py**: `calcular_descuento()` (F30), `calcular_health_score()` (F36),
  `precio_bundle()` (F41) y helper `_rentabilidad_param()`.
- **Tests**: grupos 10 (descuento), 11 (health score) y 12 (bundle) → **167 tests**.

## v4.0 — Sistema operativo COD completo (2026-12)

### Nuevas reglas sagradas
- **R13 — Eficiencia de tokens**: respuestas compactas por defecto con objetivos por tipo
  (semáforo ~100-150, pre-flight ~200-300, escuadrón ~400-600). Aplica SOLO a las respuestas
  del AI, nunca al contenido de `SKILL.md`.
- **R14 — Calidad de contenido generado**: 4 dimensiones (País, Categoría, Datos, Acción) y
  prohibición explícita de prometer, inventar precios, zonas, productos, tiempos o métricas.

### Nuevos módulos
- **COPILOT**: F4 Phantom Inventory, F3+F7 Gated Flow con timer de 24h y COD→Prepaid,
  F8 Pre-Flight Check (11/11 tools), F23 validador de dirección por país.
- **GUARDIAN**: D9 Velocidad de pedidos (+30 / excepción VIP +10), D10 Dirección incompleta
  estructural (+25/+15/+5/+0), F1 Carrier Performance, F10 Órdenes atascadas,
  F11 Protocolo No Contesta, F12 Zone Risk Intelligence, F13 Autopsia de Pérdidas,
  F25 Analizador de Causas de Devolución.
- **RUTINA**: F5 Resumen Semanal, F18 Automatización Post-Entrega (5 mensajes),
  F19 Mejor Hora y Día para Despachar.
- **ANÁLISIS** (nuevo): F14 Analizador de Productos, F15 Generador de Campañas,
  F16 Optimizador de Precios, F17 CLV, F20 Predictor de Restock, F21 Competencia.
- **EXPANSIÓN** (nuevo): F22 Asesor de Temporada con calendario embebido de los 11 países,
  F24 Asesor de Métodos de Pago.

### Cambios técnicos
- `MONEDAS` +2 columnas: `wallet_primario` y `wallet_alt` (11 países).
- `calcular_d10()`, `ajuste_zona()` y `pre_flight_check()` nuevas en `engine.py`.
- `calcular_fraude()` con 3 parámetros nuevos (`pedidos_misma_linea_48h`,
  `buyer_es_repetido`, `delivery_prob_hd`); D8 amplifica también a D9 y D10.
- `PUNTOS_FRAUDE` con D9/D10; máximo acumulado **235 puntos** (bandas sin cambio).
- Artifacts **#11 a #18** (Carrier Table, Weekly Summary, Stuck Orders, Zone Risk Map,
  Loss Breakdown, Product Ranking, Pricing Table, CLV Profile).
- Tests: grupos 8 (D9) y 9 (D10) + pre-flight → **145 tests en verde**.

## v3.0 — Rentabilidad neta y fraude cruzado (2026-12)

- Tabla fiscal expandida: IVA%, impuesto especial y tasa RTO base por país.
- Calculadora de rentabilidad neta en 6 pasos con punto de quiebre explícito.
- 8 detectores de fraude cruzado (máx. 180) con override que solo baja el semáforo.
- Modo Escuadrón (forma reactiva y proactiva) con priorización compuesta.
- Módulo Simulador con 6 escenarios y disclaimer obligatorio.
- Dashboard ejecutivo expandido y datos de contexto del sector dentro de IDENTIDAD.

## v2.0 — Tools reales del MCP (2026-12)

- Reemplazo de tools teóricas por las 11 reales (`list_products`, `create_order`,
  `list_orders`, `get_order`, `list_statuses`, `list_carriers`, `search_cities`,
  `list_departments`, `quote_shipping`, `list_categories`,
  `get_customer_fingerprint_profile`).
- Detección de intención, verificador de dirección, objeciones, reconfirmación escalonada,
  seguimiento post-despacho, modo lote y detector VIP.
- Corrección de umbrales de México y nota de municipios en Venezuela.

## v1.0 — Versión inicial (2026-12)

- Los 4 módulos SCOUT / COPILOT / GUARDIAN / RUTINA, 12 reglas sagradas,
  Huella Digital, watch list, carrier comparator y templates de WhatsApp.
