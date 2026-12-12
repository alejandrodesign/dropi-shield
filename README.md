```markdown
# 🛡️ Dropi Shield v3.0

Copiloto inteligente de operaciones COD para vendedores en Dropi. Se conecta directamente al MCP de Dropi y convierte a Claude en un asistente especializado que evalúa cada pedido antes del despacho, detecta fraude, calcula rentabilidad real y gestiona la operación diaria completa.

---

## ¿Qué hace Dropi Shield?

Shield toma el chat de WhatsApp que te envió tu cliente, extrae todos los datos del pedido, verifica la dirección, consulta el historial del comprador en Dropi (Huella Digital), calcula qué tan probable es que ese pedido se entregue o se devuelva, detecta si hay señales de fraude, calcula cuánto vas a ganar o perder en ese pedido con impuestos incluidos, y te da el mensaje de respuesta listo para copiar y enviarle al cliente. Todo eso en un solo flujo, sin que tú hagas nada más que pegar el chat.

No es un chatbot genérico. Tiene reglas fijas que siempre se respetan: nunca crea una orden sin tu confirmación, nunca le dice al comprador que fue evaluado, nunca inventa datos que Dropi no devuelve, y nunca cancela ni bloquea nada por su cuenta. Tú decides siempre. Shield informa y recomienda.

---

## Instalación

### Lo que necesitas antes de empezar

- Cuenta activa en [Dropi](https://dropi.la)
- Claude con soporte MCP instalado
- Python 3.8 o superior (solo si quieres correr los tests)

### Paso 1 — Descargar el repositorio

```bash
git clone https://github.com/alejandrodesign/dropi-shield.git
cd dropi-shield
```

O si no usas git: descarga el ZIP desde GitHub, extrae la carpeta y entra a ella.

### Paso 2 — Conectar el MCP de Dropi a Claude

```bash
claude mcp add --transport http dropi-mcp https://mcp.dropi.co/mcp -s user
```

Esto conecta tu Claude con el servidor MCP real de Dropi. La autenticación es OAuth 2.1 automática — la primera vez que uses Shield, Claude te pedirá que autorices tu cuenta de Dropi en el navegador. Solo se hace una vez.

### Paso 3 — Conectar Dropdata (opcional)

Dropdata te da acceso a tendencias de mercado, productos ganadores y datos de ventas. No es obligatorio — Shield funciona sin él, pero el módulo Scout es más potente con Dropdata activo.

```bash
claude mcp add --transport http dropdata-mcp https://www.dropdata.app/api/mcp -s user
```

Requiere cuenta en [dropdata.app](https://dropdata.app) con plan Starter o superior.

### Paso 4 — Activar Shield en Claude

Coloca el archivo `SKILL.md` en el directorio de trabajo de tu proyecto Claude. Shield se activa automáticamente cuando Claude lee ese archivo al inicio de la sesión. No hay comandos adicionales que ejecutar.

### Verificar que funciona

Al iniciar Claude con el SKILL.md activo, escribe cualquier saludo como "hola" o "buenos días". Shield responderá con la bienvenida, verificará la conexión con Dropi ejecutando una consulta de prueba, y te hará las preguntas iniciales de configuración (país, transportadora preferida, si tienes Dropdata, si trabajas con equipo).

---

## Cómo se usa

Shield no tiene comandos. Detecta sola lo que quieres hacer según lo que escribas o pegues. Estos son los flujos principales:

### Procesar un pedido desde un chat de WhatsApp

Pega el chat completo tal como lo copiaste de WhatsApp. Shield extrae nombre, teléfono, dirección, ciudad, producto y cantidad. Si falta algún dato, te dice exactamente cuál falta y genera el mensaje para pedírselo al cliente. Luego verifica la dirección, consulta la Huella Digital del comprador, calcula el score de riesgo, corre los 8 detectores de fraude, calcula cuánto ganas en ese pedido y te muestra todo junto con el semáforo y el mensaje de respuesta listo para enviar. Al final te pregunta "¿Creo esta orden en Dropi?" y espera tu confirmación antes de hacer cualquier cosa.

### Buscar productos para vender

Escribe algo como "¿qué fajas tienen buen margen?" o "busco un producto para empezar". Shield busca en el catálogo de Dropi, calcula la rentabilidad neta de cada opción con el IVA de tu país, el costo de envío real y la tasa de devolución del sector, y te presenta los mejores resultados con el margen real ajustado por riesgo.

### Analizar todos tus pedidos pendientes a la vez

Escribe "analiza mis pedidos pendientes" o "modo escuadrón". Shield consulta automáticamente tus órdenes en estado pendiente, corre el scoring completo sobre cada una, detecta patrones de fraude cruzado entre los pedidos (como el mismo teléfono con nombres distintos o la misma dirección para compradores diferentes), los ordena por prioridad de despacho y te entrega la tabla completa con el plan de acción para cada uno.

También puedes pegar varios chats separados por `---` y Shield los procesa todos en lote con el mismo análisis completo.

### Rutina diaria

Escribe "buenos días" o "empezar el día". Shield revisa tus pedidos pendientes, los clasifica por semáforo, separa los VIP para despacho express, y te dice exactamente qué hacer con cada uno. Al cerrar el día, escribe "cierre del día" o "resumen" y Shield genera el dashboard ejecutivo con pedidos procesados, rentabilidad estimada, alertas de fraude activas, ciudades con más riesgo y la watch list del día.

### Simular escenarios

Escribe preguntas como "¿qué pasa si subo el precio a $45?", "¿conviene más enviar con Interrapidísimo?", "¿me conviene vender en Ecuador?", "¿cuántos pedidos necesito para ganar $2.000 al mes?" o "¿cuánto me ahorra Shield?". El simulador corre el escenario con la lógica real de rentabilidad y te da la comparativa con una proyección marcada siempre como estimada.

---

## Módulos en detalle

### SCOUT

Busca productos en el catálogo de Dropi y calcula si realmente convienen venderlos. La calculadora de rentabilidad neta tiene 6 pasos: parte del precio de venta, le resta el costo del producto, el envío y la comisión de Dropi, luego aplica el IVA y los impuestos especiales del país, y finalmente resta el costo esperado de devoluciones usando la Huella Digital del comprador si hay o la tasa histórica del país si no hay. El resultado es el margen real ajustado por riesgo, que es lo que realmente te va a quedar en el bolsillo.

También calcula el punto de quiebre: el porcentaje de devoluciones a partir del cual ese pedido te da pérdidas.

Si eres vendedor nuevo y no sabes qué vender, el Niche Detector analiza categorías del catálogo (y tendencias de Dropdata si está activo) y te recomienda los 3 a 5 mejores nichos con ejemplos de productos, margen estimado y nivel de competencia.

### COPILOT

Es el módulo que procesa pedidos. Tiene cuatro subflujos que se activan automáticamente:

**Verificador de dirección**: evalúa la dirección del cliente en 5 campos (calle con número, barrio, referencia, ciudad, código postal cuando aplica). Da un score de completitud del 1 al 5. Una dirección con 3 o menos campos activa una alerta porque las direcciones incompletas causan el 15-25% de las devoluciones. Si falta algo, genera el mensaje exacto para pedirle al cliente solo los campos que faltan.

**Validación de ciudad**: busca la ciudad en Dropi con `search_cities` y `list_departments`. Si hay un error de tipeo como "Riobamaba", lo detecta y pregunta si era Riobamba. En Venezuela busca por municipio porque Dropi no usa ciudades directamente ahí (por ejemplo Barquisimeto es el municipio IRIBARREN en el departamento LARA).

**Manejo de objeciones**: cuando el chat del cliente contiene frases como "está caro", "no sé si confiar", "lo vi más barato" o "déjame pensarlo", Shield detecta el tipo de objeción y genera una respuesta profesional lista para enviar, más una nota privada para ti con el consejo de qué hacer. Nunca genera respuestas agresivas ni presiona al cliente.

**Modo Escuadrón**: procesa hasta 20 pedidos a la vez. Tiene dos formas: reactiva (pegas los chats separados por `---`) y proactiva (Shield consulta tus pedidos pendientes en Dropi automáticamente). En ambos casos corre el scoring completo, los 8 detectores de fraude, calcula la rentabilidad de cada uno y los ordena por una fórmula de prioridad compuesta que cruza el score de entrega, el riesgo de devolución y el margen del pedido. Los clasifica en 5 grupos: despacho express (VIP), despacho seguro, verificar antes, revisar manualmente y no despachar.

### GUARDIAN

Es el módulo de protección. Tiene cinco componentes:

**Semáforo**: consulta la Huella Digital del comprador (`get_customer_fingerprint_profile`) que devuelve la probabilidad de entrega, la probabilidad de devolución, el tipo de comprador y la etiqueta de riesgo. Con ese dato calcula el score base y le aplica tres ajustes: por el tiempo que lleva el pedido sin confirmarse (penaliza pedidos de más de 24 horas), por la hora en que se hizo el pedido (penaliza pedidos entre la 1 y las 5 de la mañana) y por el monto (penaliza montos altos según los umbrales de cada país). El resultado final va de 0 a 100 y determina el color del semáforo: verde si supera 80, amarillo entre 50 y 80, rojo bajo 50 y blanco cuando no hay datos suficientes.

Si la probabilidad de entrega es 85% o más, el comprador recibe la etiqueta VIP y va al grupo de despacho express.

**Sistema de Fraude Cruzado**: 8 detectores que suman puntos de riesgo de fraude de forma independiente al semáforo:

- **D1 Identidad Fantasma** (+25 puntos): nombre genérico como "Juan" o "Test", teléfono sospechoso o dirección con 2 o menos campos completados. Un cliente nuevo sin ninguna de estas señales no activa este detector.
- **D2 Multidentidad** (+40 puntos): el mismo teléfono o la misma dirección aparece con nombres distintos en pedidos diferentes. Solo aplica cuando hay varios pedidos para comparar.
- **D3 Zona Caliente** (+15 puntos): la ciudad tiene 5 o más pedidos en las últimas 48 horas por encima de su volumen normal. No penaliza ciudades grandes con volumen habitual alto.
- **D4 Monto Anómalo** (+20 puntos): el monto del pedido es más del triple del ticket promedio de los últimos 30 pedidos.
- **D5 Teléfono Sospechoso** (+15 puntos): tiene 3 o más dígitos repetidos consecutivos como 0000 o 9999, o 3 dígitos en secuencia como 123 o 987, o es más corto de lo normal para el país.
- **D6 Serial Returner** (+35 puntos): la probabilidad de devolución de la Huella Digital es 60% o más. Cuando activa, Shield sugiere automáticamente el prepago parcial como promoción.
- **D7 Dirección Duplicada** (+20 puntos): la misma dirección física aparece con compradores de nombre distinto. Solo aplica con varios pedidos para comparar.
- **D8 Producto Alto Riesgo** (+10 puntos): el producto es electrónico, tiene tallas o es de categoría premium. Este detector solo suma puntos si ya hay otro detector activo, nunca por sí solo.

El score total de fraude puede llegar a 180 puntos. Se clasifica como limpio (0-10), precaución (11-25), alto riesgo (26-50) o fraude probable (51+). Si el score de fraude es suficientemente alto, puede bajar el color del semáforo (un verde con fraude alto pasa a amarillo o rojo), pero nunca puede subirlo.

**Watch List**: lista de teléfonos que marcas como sospechosos durante la sesión. Antes de procesar cualquier pedido, Shield verifica si el teléfono está en la lista. Si aparece, detiene todo y te avisa antes de seguir. Al cerrar el día puedes exportar la lista como texto para importarla en la próxima sesión.

**Carrier Comparator**: antes de que vayas al panel de Dropi a generar la guía, Shield cotiza el envío con `quote_shipping` para todos los carriers disponibles en esa ciudad, cruza con el historial de entregas por carrier en esa zona, y te recomienda cuál usar según costo y tasa de éxito.

**City Performance Dashboard**: analiza el historial de pedidos por ciudad de los últimos 30 días (o el rango que pidas), calcula la tasa de entrega y devolución por ciudad, y genera una tabla y gráfico ordenados de peor a mejor. Te dice qué ciudades evitar y cuáles son tus zonas más rentables.

### RUTINA

Gestiona el flujo del día completo.

La rutina matutina revisa todos los pedidos pendientes, corre el scoring y el análisis de fraude sobre cada uno, los clasifica en grupos por semáforo y te presenta el plan de acción del día. Los VIP van primero, luego los verdes, amarillos, blancos y rojos. Para cada grupo te pregunta qué quieres hacer: crear las órdenes, generar los mensajes de confirmación o decidir caso por caso.

El cierre del día genera el dashboard ejecutivo expandido con el resumen de pedidos procesados, la distribución por semáforo, la rentabilidad neta estimada del día con impuestos y riesgo incluidos, el bloque de alertas de fraude activas, las 5 ciudades con mayor riesgo, la tendencia de los últimos 7 días y los tips personalizados según cómo fue el día. No incluye el saldo del wallet porque eso no está disponible vía MCP — para ver el saldo hay que ir al panel de Dropi.

### SIMULADOR

Responde preguntas hipotéticas con cálculos reales. Siempre marca los resultados como proyección. Los 6 escenarios:

1. **Cambio de precio**: recalcula rentabilidad, verifica si el nuevo precio cruza algún umbral de riesgo y calcula el precio óptimo que maximiza el margen sin activar penalizaciones de monto.
2. **Cambio de carrier**: cotiza con todos los carriers disponibles y te muestra cuál deja mejor margen en ese pedido.
3. **Cambio de país**: compara vender el mismo producto en otro país con la fiscalidad local de ese país. El costo de envío internacional se marca como estimado porque no hay cotización entre países en el MCP.
4. **Volumen necesario**: calcula cuántos pedidos tienes que despachar al mes para llegar a tu meta de ingreso neto, descontando la tasa de devoluciones.
5. **Impacto de Shield**: compara cuánto pierdes en devoluciones sin filtrar pedidos rojo versus cuánto ahorras cuando los filtras o aplicas prepago.
6. **Temporada/evento**: ajusta todos los cálculos para fechas de alto volumen como Black Friday o Navidad, donde la tasa de devoluciones sube 40% sobre la base normal y se recomienda elevar los umbrales del semáforo.

---

## Cobertura por país

| País | Moneda | IVA | Imp. especial | Tasa RTO base |
|---|---|---|---|---|
| Colombia | COP | 19% | — | 27% |
| México | MXN | 16% | 8% zona fronteriza | 32% |
| Ecuador | USD | 13% | — | 24% |
| Perú | PEN | 18% | — | 26% |
| Chile | CLP | 19% | — | 28% |
| Panamá | USD | 7% | — | 17% |
| Paraguay | PYG | 10% | — | 21% |
| Argentina | ARS | 21% | IIBB ~3.5% | 31% |
| Guatemala | GTQ | 12% | — | 25% |
| Costa Rica | CRC | 13% | — | 21% |
| Venezuela | USD | 16% | IGTF 3% | 22% |

Cada país tiene además sus propios umbrales de monto para las penalizaciones del semáforo y el costo estimado de devolución en moneda local.

---

## Herramientas MCP

Shield usa las 11 herramientas reales del MCP de Dropi. No usa ninguna herramienta que no exista.

| Tool | Para qué la usa Shield |
|---|---|
| `list_products` | Buscar productos en Scout y vincular el producto al crear una orden |
| `list_categories` | Explorar categorías en Scout y Niche Detector |
| `create_order` | Crear la orden en Dropi, siempre con confirmación del vendedor primero |
| `list_orders` | Rutina matutina, Modo Escuadrón proactivo, City Performance, fraude cruzado |
| `get_order` | Consultar el detalle de una orden para seguimiento post-despacho |
| `list_statuses` | Obtener los IDs de estados para filtrar pedidos en Rutina y Escuadrón |
| `list_carriers` | Carrier Comparator, ver disponibilidad de transportadoras |
| `search_cities` | Validar la ciudad del pedido, normalizar nombres con typos |
| `list_departments` | Validar departamento o estado junto con la ciudad |
| `quote_shipping` | Cotizar el costo de envío real para rentabilidad y Carrier Comparator |
| `get_customer_fingerprint_profile` | Consultar Huella Digital: delivery_probability, return_probability, buyer_type, risk_label |

Lo que NO existe en el MCP y Shield nunca intenta usar: login, generación de guías, cancelación de órdenes, consulta de saldo o wallet, búsqueda por número de guía. Todo eso se hace directamente en el panel de Dropi en dropi.la.

---

## Tests

`engine.py` es un motor Python que implementa la misma lógica del SKILL.md de forma determinista. Sirve para verificar con tests automatizados que la lógica de scoring, rentabilidad, fraude y priorización es correcta y consistente. No es parte del flujo operativo — Shield funciona con el SKILL.md y Claude, no con engine.py.

Para correr los tests:

```bash
python -m unittest test_engine.py -v
```

Resultado esperado:

```
test_ambos_cero_datos_insuficientes ... ok
test_delivery_0_1_scale ... ok
test_delivery_0_100_scale ... ok
test_vip_delivery_85 ... ok
...
----------------------------------------------------------------------
Ran 120 tests in 0.4s

OK
```

Los 120 tests están divididos en 7 grupos:

| Grupo | Tests | Qué cubre |
|---|---|---|
| TestScoringBase | 15 | Cálculo de score_base en escala 0-1 y 0-100, VIP, datos insuficientes, clamp 0-100 |
| TestAjusteHorario | 12 | Penalizaciones por hora del pedido (nocturno/madrugada) y por tiempo transcurrido |
| TestReglasSagradas | 24 | Que las 12 reglas del SKILL.md se reflejan correctamente en la lógica del motor |
| TestUmbralesPorPais | 33 | 3 casos por cada uno de los 11 países: monto bajo, monto medio y monto muy alto |
| TestRentabilidadNeta | 15 | Fórmula completa de 6 pasos, IVA por país, impuestos especiales, punto de quiebre |
| TestModoEscuadron | 10 | Fórmula de prioridad, D2 y D7 solo con múltiples pedidos, patrones cruzados |
| TestDeteccionFraude | 11 | Los 8 detectores con sus condiciones exactas, D8 como amplificador, override del semáforo |

No tiene dependencias externas. Solo usa la biblioteca estándar de Python.

---

## Estructura del repositorio

```
dropi-shield/
├── SKILL.md           ← Instrucciones completas para Claude (cerebro de Shield)
├── engine.py          ← Motor Python que espeja la lógica del SKILL.md
├── test_engine.py     ← 120+ tests automatizados para verificar la lógica
├── requirements.txt   ← Sin dependencias externas, solo Python estándar
├── README.md          ← Este archivo
├── CHANGELOG.md       ← Historial de cambios por versión
└── LICENSE            ← MIT
```

---

## Autor

**Alejandro Segovia**

---

## Licencia

MIT
```
