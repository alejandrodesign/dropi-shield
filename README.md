
```markdown
# 🛡️ Dropi Shield

**Copiloto inteligente de operaciones COD para Dropi** — automatiza la verificación de pedidos, detecta fraude antes del despacho, calcula rentabilidad real con impuestos y riesgo, genera páginas de producto, pronostica el flujo de caja y ejecuta la rutina operativa diaria de un vendedor de comercio electrónico con pago contra entrega en Latinoamérica.

Funciona como un skill de Claude conectado al MCP oficial de Dropi. Se activa por lenguaje natural — sin comandos, sin formularios, sin fricciones.

---

## ¿Qué hace Dropi Shield?

Dropi Shield cubre el ciclo completo de una operación COD: desde encontrar el producto correcto hasta cobrar el dinero, pasando por verificar al comprador, despachar con seguridad y recuperar pedidos en riesgo.

### 🔍 SCOUT — Inteligencia de producto

**Búsqueda de productos con rentabilidad real**
Busca productos en el catálogo de Dropi y calcula instantáneamente el margen neto ajustado: deduce costo del producto, flete, comisión Dropi (rango 2–5%, siempre confirmado con el vendedor), IVA local del país, impuestos especiales (IGTF en Venezuela, ITBMS en Panamá) y el costo esperado de devoluciones según la Huella Digital del comprador o las tasas históricas del sector por país. El resultado es un número honesto: lo que realmente queda en el bolsillo.

**Generador de Página de Producto (F26)**
Genera la ficha de venta completa de cualquier producto: título SEO de hasta 70 caracteres con la palabra clave principal al inicio, descripción en estructura PAS (Problema-Agitación-Solución), precio con envío incluido calculado con cotización real, 3 preguntas frecuentes para resolver objeciones COD, propuesta de bundle si hay productos relacionados en el catálogo, y 10–15 hashtags locales según el país y la plataforma principal. Funciona con los datos que el vendedor proporcione directamente, sin necesidad de que el producto esté en el catálogo MCP.

**Niche Detector**
Para vendedores nuevos: analiza categorías del catálogo de Dropi y presenta los 3–5 nichos con mejor combinación de margen estimado y nivel de competencia, con clasificación 🟢 Ideal para empezar / 🟡 Requiere experiencia / 🔴 Alta competencia.

**Calculadora de Descuento (F30)**
Evalúa si un descuento propuesto es viable. Recalcula los 6 pasos de rentabilidad con el precio reducido, compara margen ANTES y DESPUÉS, y cuando el descuento no es viable calcula automáticamente el descuento máximo posible sin llegar a pérdidas.

**Optimizador de Precios (F16)**
Calcula tres niveles de precio: mínimo viable (apenas cubre costos y devoluciones), recomendado (margen saludable para reinvertir en publicidad) y premium (para productos diferenciados). Aplica psicología de precios: charm pricing para tickets bajos, números redondos para tickets medios, estrategia de "precio tachado" y fórmula de bundles.

**Smart Bundle Builder (F41)**
Propone combos de productos del catálogo con precios psicológicos optimizados, verificando que el margen del bundle sea viable con F30 antes de sugerirlo.

---

### 🤖 COPILOT — Captura y creación de órdenes

**Extracción de chat de WhatsApp**
El vendedor pega la conversación con el comprador tal como la tiene en WhatsApp. Dropi Shield extrae automáticamente nombre, teléfono, dirección, ciudad, producto, variante, cantidad y precio acordado. Si falta algún dato obligatorio, pregunta exactamente qué falta.

**Verificador de Dirección**
Se ejecuta automáticamente antes de cualquier confirmación. Evalúa 5 componentes: calle + número, barrio/colonia, referencia cercana, ciudad y código postal (donde aplica). Asigna un score de completitud y genera el mensaje de WhatsApp específico para pedir solo los campos que faltan.

**Validación Estructural por País (F23)**
Valida que los componentes de la dirección sean correctos para el país del vendedor: formatos de vías en Colombia (CLL, CRA, KR, AV), colonias y CP de 5 dígitos en México, municipios y CP de 4 dígitos en Venezuela, CPAs alfanuméricos en Argentina, comunas y regiones en Chile, distritos y provincias en Perú.

**Validación de Ciudad**
Busca en el MCP de Dropi y maneja typos automáticamente ("Riobamaba" → "¿Es Riobamba?"). En Venezuela, mapea ciudades a municipios correctamente (Barquisimeto → municipio IRIBARREN, departamento LARA).

**Address Autocomplete Helper (F37)**
Se activa automáticamente cuando detecta un typo de ciudad. Si la búsqueda directa falla, intenta con las primeras 4 letras del término. Presenta hasta 3 sugerencias con departamento e ID para confirmación del vendedor.

**Manejo de Objeciones**
Cuando el chat del comprador contiene objeciones ("está caro", "no confío", "lo vi más barato"), Shield genera una respuesta sugerida de menos de 100 palabras y una nota privada para el vendedor. Nunca miente, nunca promete lo que no puede cumplir, nunca revela el scoring interno.

**Pre-Flight Check (F8)**
Cadena de 11 verificaciones antes de crear cualquier pedido de alto riesgo: inventario activo, categoría, ciudad válida, departamento, carriers disponibles, cotización de envío, Huella Digital, semáforo GUARDIAN, fraude cruzado D1-D10, rentabilidad neta. Resultado en tabla compacta con veredicto GO / REVISAR / NO GO.

**Smart Order Guard (F27)**
Guardrail silencioso que corre automáticamente antes de cada create_order: Huella Digital, 4 detectores de fraude express (D1, D5, D6, D10), cotización de envío y veredicto en 1 línea. El vendedor siempre ve el veredicto antes de que se ejecute la orden.

**Semáforo Masivo (F32)**
Evalúa en lote las últimas N órdenes existentes (cualquier estado). Genera tabla ordenada de mayor a menor riesgo con score, semáforo, fraude y acción recomendada por orden.

**Modo Escuadrón**
Análisis masivo de múltiples chats (separados por `---`) o de todos los pedidos pendientes del día. Detecta patrones cruzados entre lotes: teléfonos duplicados con nombres diferentes, mismas direcciones con compradores distintos, picos de pedidos por ciudad o por rango horario. Prioriza el orden de despacho por fórmula compuesta: score × (1 − tasa_riesgo) × margen.

**COD → Prepaid (F7)**
Para pedidos amarillos o rojos, ofrece al comprador un descuento por pago anticipado como promoción (nunca como desconfianza). Montos y métodos de pago por país: Nequi/Daviplata en Colombia, OXXO Pay/SPEI en México, Pago Móvil en Venezuela, Yape/Plin en Perú, MACH/Tenpo en Chile, Mercado Pago/Ualá en Argentina.

**Order Cloner (F39)**
Clona una orden existente con un comando natural ("repite el pedido #1234"). Extrae todos los datos del original con get_order, permite modificar solo los campos necesarios, corre el semáforo y el Smart Order Guard con el nuevo comprador, y crea la orden con confirmación explícita.

---

### 🛡️ GUARDIAN — Protección y seguimiento

**Semáforo de Riesgo**
Evalúa cada comprador antes del despacho en 4 pasos:
1. Score base = delivery_probability de la Huella Digital de Dropi (campo real: buyer_type, risk_label, delivery_probability, return_probability)
2. Ajustes por tiempo desde el pedido, hora del día, monto vs umbrales del país y zona geográfica
3. Score final 0–100 con clamp
4. Clasificación: 🟢 Despachar (>80) · 🟡 Confirmar (50–80) · 🔴 Alto riesgo (<50) · ⚪ Sin historial · ⭐ VIP (delivery ≥ 85%)

**Sistema de Fraude Cruzado (D1–D10)**
10 detectores con score acumulativo y multiplicador por señales simultáneas:
- D1 Identidad Fantasma: nombre genérico + teléfono sospechoso + dirección incompleta
- D2 Multidentidad: mismo teléfono con nombres distintos en pedidos diferentes
- D3 Zona Caliente: ciudad con volumen anómalo vs su promedio histórico
- D4 Monto Anómalo: monto >3× el ticket promedio de los últimos 30 pedidos
- D5 Teléfono Sospechoso: evalúa solo los 7 dígitos del suscriptor (no el prefijo). Prefijos VE válidos (0414, 0424, 0412, 0416, 0426) nunca penalizados. +15 por dígitos repetidos o longitud incorrecta; +5 por secuencias que pueden ser reales
- D6 Serial Returner: return_probability ≥ 60% con historial negativo
- D7 Dirección Duplicada: misma dirección normalizada con compradores distintos
- D8 Producto Alto Riesgo: electrónicos, ropa con tallas, productos de lujo, suplementos
- D9 Velocidad de Pedidos: 3+ pedidos del mismo teléfono en 48h (con excepción VIP)
- D10 Dirección Incompleta Estructural: 3 checks independientes de longitud, dígitos y palabras

Multiplicador por señales simultáneas: 3 detectores activos × 1.2 · 4 × 1.4 · 5+ × 1.6

Bandas de fraude: 0–10 🟢 · 11–25 🟡 · 26–50 🔴 · 51+ 🚫

**Watch List**
Lista de teléfonos sospechosos que persiste durante la sesión. Se verifica automáticamente antes de procesar cualquier pedido. Exportable para importar en la siguiente sesión.

**Detector de Órdenes Atascadas (F10)**
Revisa todas las órdenes activas y detecta stalls por estado y tiempo: >48h en bodega, >48h en tránsito sin actualización, >96h en tránsito, >24h con intento fallido, >48h con intento fallido.

**Protocolo No Contesta (F11)**
Secuencia de 4 intentos de recontacto con templates de WhatsApp listos para copiar, respetando ventanas horarias (nunca entre 9 PM y 7 AM local) y alternando AM/PM para maximizar la probabilidad de respuesta.

**Zone Risk Intelligence (F12)**
Clasifica zonas geográficas en 🟢 Segura (≥80% entrega, ≥10 pedidos) · 🟡 Moderada · 🔴 Riesgo (<60% entrega, ≥5 pedidos) · ⚪ Sin datos. El ajuste de zona suma directamente al score del semáforo (+5 / 0 / -10 / -5).

**Carrier Performance (F1)**
Tabla de rendimiento por transportadora: total pedidos, entregados, devueltos, en tránsito, tasa de entrega. Clasifica cada carrier: 🟢 Confiable (≥80%) · 🟡 Usar con precaución · 🔴 Evitar.

**Carrier Showdown (F33)**
Compara todos los carriers habilitados para una misma ruta: cotización real con quote_shipping, tiempo estimado, tasa de entrega histórica en esa ciudad y margen neto resultante con cada carrier. Recomendaciones: 💰 Más barato · ⚡ Más rápido · ⭐ Mejor balance.

**Recontact Scheduler (F42) — Modo Sugerencia**
Genera un plan de seguimiento para todas las órdenes activas: cuándo recontactar, qué template usar, en qué horario. Shield nunca envía mensajes — el vendedor decide qué ejecutar con confirmación explícita.

**Autopsia Express (F44)**
Análisis individual de una orden fallida: reconstruye la secuencia de eventos, cruza con la Huella Digital del comprador, identifica la causa probable entre las 6 categorías definidas y propone la solución específica de Shield para prevenirlo en el futuro.

**Autopsia de Pérdidas (F13)**
Análisis del período completo de devoluciones: pérdida por orden (fletes ida + retorno + comisión + margen perdido), pérdida total acumulada, categorización por causa y ahorro potencial si se hubieran filtrado los pedidos 🔴.

---

### 📊 ANÁLISIS — Inteligencia de negocio

**Profit Leaderboard (F34)**
Ranking de productos por ganancia neta absoluta (dinero real, no porcentaje): multiplica el margen ajustado unitario por las unidades efectivamente entregadas en los últimos 30 días. Identifica qué escalar, qué está dormido y qué está quemando dinero.

**Analizador de Productos (F14)**
Ranking por performance_score = tasa de entrega × margen neto porcentual. Clasifica cada producto en 4 cuadrantes y genera recomendaciones accionables por cuadrante.

**Store Health Score (F36)**
Una sola cifra de salud de la tienda (0–100) compuesta por 4 dimensiones ponderadas: tasa de entrega efectiva (40%), margen promedio real (25%), tasa de órdenes atascadas (20%) y distribución de riesgo del portafolio (15%). Clasificación: 🟢 Saludable · 🟡 En crecimiento · 🟠 En riesgo · 🔴 En crisis.

**Cash Flow Forecast (F28)**
Proyección de ingresos a 7, 14 y 30 días basada en las órdenes activas reales: clasifica cada orden en 4 grupos de flujo (en tránsito, por despachar, entregado pendiente de liquidación, intento fallido), calcula el cash neto esperado ajustado por tasa de devolución del país y aplica el ciclo de liquidación real de Dropi (2–7 días hábiles post-entrega). Nunca accede al wallet real — siempre proyección marcada.

**Zone Profitability Map (F43)**
Mapa de rentabilidad neta por zona geográfica: combina tasa de entrega histórica de F12 con el margen ajustado promedio de cada zona para identificar las ciudades donde realmente conviene invertir en publicidad.

**Risk-Adjusted Campaign (F40)**
Genera un plan de campaña publicitaria filtrando automáticamente las zonas 🔴 de F12 y priorizando las 🟢. Integra F15 (copy + formato + timing) con la inteligencia de zona para maximizar el ROAS real.

**Generador de Campañas (F15)**
Para cualquier producto: copy de WhatsApp broadcast (≤160 palabras), caption de Instagram/TikTok con hashtags locales, copy de Facebook Ad (titular + cuerpo dentro de límites de caracteres), especificaciones de creativos (formatos, ratios, hook de 3 segundos para video), timing óptimo, zonas objetivo y presupuesto por plataforma y país.

Presupuestos mínimos verificados para TikTok Ads 2026: $50 USD/día por campaña, $20 USD/día por ad group. Con $200 de presupuesto → máximo 4 días de campaña TikTok.

**Win-Back Advisor (F35) — Modo Sugerencia**
Detecta compradores con historial positivo que no han comprado en más de 30 días. Para cada uno: resumen del historial, estrategia de reactivación personalizada por categoría del producto y template de WhatsApp listo. Shield nunca envía — el vendedor confirma cada acción.

**Customer Lifetime Value (F17)**
Clasifica compradores en 5 niveles basados en los 4 campos reales de la Huella Digital + historial de list_orders: 🥇 VIP Gold, 🥈 VIP Silver, 🟢 Regular, 🟡 Nuevo, 🔴 Problemático. Cada nivel tiene comportamiento automático en el semáforo y recomendaciones de acción.

**Predictor de Restock (F20)**
Calcula la velocidad de venta de cada producto (unidades/día en 30 días) y los días de stock restantes. Clasifica urgencia: 🔴 <3 días, 🟡 3–7 días, 🟢 >7 días.

**Análisis de Competencia (F21)**
Con el precio del competidor que el vendedor informa, evalúa 4 opciones: bajar precio si el margen lo permite, agregar valor (bundle/garantía/velocidad), ajuste de psicología de precios, o reducir RTO primero para bajar el costo real.

---

### ⚙️ RUTINA — Operación diaria

**Daily Briefing (F31)**
Al decir "buenos días", genera el dashboard del día: órdenes pendientes de acción por color, ⭐ VIPs para despacho express, alertas de órdenes atascadas, proyección de ingresos del día y contexto del mercado si Dropdata está conectado.

**Resumen Semanal (F5)**
Reporte de la semana: pedidos totales, tasa de entrega, margen promedio, top producto, peor zona, mejor carrier y comparativa vs semana anterior.

**Quick Tax Calculator (F38)**
Calcula impuestos al instante para cualquier monto en cualquiera de los 11 países Dropi. Tasas verificadas 2026: Colombia 19%, México 16% (8% en zona fronteriza norte — tasa reducida que reemplaza al 16%, no se suma), Venezuela 16% + IGTF 3% USD, Ecuador 15%, Perú 18%, Chile 19%, Panamá 7%, Paraguay 10%, Argentina 21% + IIBB ~3.5%, Guatemala 12%, Costa Rica 13%.

**Métodos de Pago por País (F24)**
Instrucciones de pago anticipado (COD→Prepaid F7) con los datos específicos de cada billetera digital por país.

---

### 🎯 EXPANSIÓN — Escenarios y simulaciones

**Simulador de precios**
"¿Qué pasa si subo el precio a $X?" → tabla comparativa Actual vs Nuevo con rentabilidad, score de riesgo por monto y precio óptimo.

**Simulador de carrier**
Compara el impacto en margen de cada carrier disponible para una misma ruta.

**Simulador de país**
Compara rentabilidad de vender el mismo producto en diferentes países usando las tasas fiscales y de devolución de cada uno.

**Simulador de volumen**
"¿Cuántos pedidos necesito para ganar $X al mes?" → cálculo de pedidos brutos y netos necesarios considerando la tasa de devolución.

**ROI de Shield**
"¿Cuánto me ahorras?" → comparativa SIN Shield vs CON Shield filtrando el ~15% de pedidos 🔴, expresada en ahorro mensual de fletes y en pedidos de ganancia equivalentes.

**Simulador de temporada**
Para Black Friday, Navidad, Hot Sale: ajusta tasa de devolución ×1.4, baja umbrales de fraude -10 pts, sube el umbral verde a 85 y genera 5–7 recomendaciones específicas del evento.

---

## Cobertura geográfica

11 países con moneda, fiscalidad, tasa de devolución base y umbrales de monto locales:

| País | Moneda | IVA | Plataforma principal |
|---|---|---|---|
| Colombia | COP | 19% | TikTok |
| México | MXN | 16% (8% frontera) | Facebook |
| Venezuela | USD/VES | 16% + IGTF 3% USD | Instagram |
| Ecuador | USD | 15% | Facebook |
| Perú | PEN | 18% | Facebook |
| Chile | CLP | 19% | Instagram |
| Argentina | ARS | 21% + IIBB | Instagram |
| Panamá | USD | 7% ITBMS | Facebook |
| Paraguay | PYG | 10% | Facebook |
| Guatemala | GTQ | 12% | Facebook |
| Costa Rica | CRC | 13% | Facebook |

---

## Reglas de operación

Dropi Shield opera bajo 18 reglas sagradas que no pueden violarse:

- **R1 Invisibilidad:** el comprador nunca sabe que fue evaluado. Nunca aparecen las palabras score, riesgo, fraude, huella digital ni VIP en mensajes al comprador.
- **R2 Recomienda, no decide:** Shield sugiere. El vendedor tiene la última palabra siempre, incluso con 🚫 Fraude probable.
- **R3 Confirmación humana:** create_order requiere resumen previo y confirmación explícita "sí". Es la única acción irreversible disponible.
- **R6 Fallo seguro:** tool que falla → detenerse, avisar, preguntar. Nunca datos inventados.
- **R8 Honestidad en simulaciones:** proyecciones siempre marcadas "⚠️ PROYECCIÓN", datos de ejemplo siempre marcados "⚠️ DATOS DE SIMULACIÓN".
- **R9 Prepago = promoción:** el prepago parcial siempre se presenta como beneficio para el comprador, nunca como desconfianza.
- **R10 Solo datos reales:** lo que las tools no retornan se dice "dato no disponible". Sin invención.
- **R13 Respuestas compactas:** semáforo en 3–4 líneas, expandir solo si el vendedor pide detalle. Esta regla aplica a las respuestas, nunca al contenido del SKILL.md.
- **R15 Mobile-First:** todos los artifacts se renderizan correctamente en pantallas móviles.
- **R16 Auto-artifacts:** los artifacts se generan automáticamente cuando el contexto lo activa. El vendedor nunca tiene que pedirlos.
- **R17 Funcionar sin MCP:** las funciones que pueden operar con datos del usuario lo hacen inmediatamente, sin bloquear por catálogo vacío.
- **R18 Sin referencias cruzadas inventadas:** Shield nunca afirma que un dato "ya apareció" en otra sesión a menos que esté en la sesión actual.

---

## Arquitectura técnica

```
Claude (con SKILL.md como system prompt)
    └── MCP Client (OAuth 2.1 automático)
        └── Dropi MCP Server (https://mcp.dropi.co/mcp)
            ├── list_products
            ├── list_categories
            ├── create_order
            ├── list_orders
            ├── get_order
            ├── list_statuses
            ├── list_carriers
            ├── search_cities
            ├── list_departments
            ├── quote_shipping
            └── get_customer_fingerprint_profile
```

**SKILL.md** es el system prompt completo (~1,400 líneas). Contiene toda la lógica operativa, reglas, fórmulas, tablas fiscales y templates. Claude lo lee como instrucciones de operación y ejecuta los flujos automáticamente según el contexto del mensaje.

**engine.py** es un mirror de la lógica del SKILL.md en Python para testing y validación. No se usa en producción.

**Detección de intención automática:** no hay comandos. Claude detecta el módulo correcto (SCOUT, COPILOT, GUARDIAN, RUTINA, SIMULADOR, ANÁLISIS, EXPANSIÓN) por el contexto del mensaje.

---

## Instalación

### Requisitos

- Claude Desktop o cualquier cliente compatible con MCP
- Cuenta activa en [Dropi](https://dropi.la) con OAuth habilitado
- Python 3.9+ (solo para tests locales con engine.py)

### Paso 1 — Clonar el repositorio

```bash
git clone https://github.com/alejandrodesign/dropi-shield.git
cd dropi-shield
```

### Paso 2 — Instalar dependencias de testing (opcional)

```bash
pip install -r requirements.txt
```

### Paso 3 — Conectar el MCP de Dropi en Claude Desktop

Agrega esta configuración a tu archivo `claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "dropi-mcp": {
      "command": "npx",
      "args": [
        "-y",
        "@modelcontextprotocol/server-http",
        "https://mcp.dropi.co/mcp"
      ]
    }
  }
}
```

O usando la CLI de Claude:

```bash
claude mcp add --transport http dropi-mcp https://mcp.dropi.co/mcp -s user
```

### Paso 4 — Cargar el SKILL.md como system prompt

En Claude Desktop, crea un nuevo Project y sube `SKILL.md` como instrucción del proyecto. Claude leerá el archivo automáticamente al iniciar cada conversación.

### Paso 5 — Autorizar OAuth

Al iniciar la primera conversación, Claude intentará conectarse a Dropi MCP. Se abrirá el flujo de autorización OAuth 2.1 de Dropi. Autoriza con tu cuenta de Dropi y la conexión queda activa.

### Paso 6 — Verificar la instalación

Escribe en el chat:

```
Buenos días, opero en Colombia
```

Si la instalación es correcta, Shield responde con la bienvenida, confirma la conexión OAuth y hace las preguntas de configuración inicial.

### Ejecutar tests locales (opcional)

```bash
python test_engine.py
```

---

## Artifacts generados

Shield genera 24 tipos de artifacts (visualizaciones interactivas en Claude):

| # | Artifact | Función |
|---|---|---|
| 1 | Semáforo individual | Score + Huella Digital + factores |
| 3 | Daily Briefing | Dashboard matutino |
| 4 | Profit Leaderboard | Ranking por ganancia neta |
| 8 | Niche Detector | Top nichos con margen estimado |
| 9 | Rentabilidad visual | Desglose completo de márgenes |
| 10 | Escuadrón | Tabla priorizada de pedidos masivos |
| 11 | Carrier Performance | Rendimiento por transportadora |
| 13 | Stuck Orders | Órdenes atascadas con alerta |
| 14 | Zone Risk Map | Mapa de riesgo por ciudad |
| 15 | Loss Breakdown | Autopsia de pérdidas del período |
| 16 | Product Ranking | Performance por producto |
| 17 | Pricing Table | Tabla de precios óptimos |
| 18 | CLV Profile | Clasificación de compradores |
| 19 | Product Page | Ficha de venta completa |
| 20 | Daily Briefing Visual | Dashboard con métricas del día |
| 21 | Carrier Showdown | Comparativa de carriers para una ruta |
| 22 | Cash Flow Forecast | Proyección de ingresos a 7/14/30 días |
| 23 | Zone Profitability Map | Rentabilidad neta por zona |
| 24 | Health Score | Score de salud de la tienda |

Todos los artifacts son mobile-first: se renderizan correctamente en la app móvil de Claude y en navegadores móviles.

---

## Autor

**Alejandro Segovia** — creador y arquitecto de Dropi Shield.

---

## Licencia

MIT License — ver [LICENSE](LICENSE)
```
