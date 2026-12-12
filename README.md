```
# 🛡️ Dropi Shield v2.0

## Copiloto Inteligente de Operaciones COD para Dropi

Dropi Shield es un sistema de inteligencia artificial que transforma la manera en que los vendedores COD (Cash on Delivery) gestionan sus operaciones en LATAM. Funciona como un único archivo SKILL.md dentro de Claude, conectado en tiempo real al MCP oficial de Dropi (https://mcp.dropi.co/mcp).

Shield no es un dashboard de solo lectura. No es un buscador de productos. Es un copiloto completo que captura pedidos desde chats de WhatsApp, evalúa el riesgo real de cada comprador consultando la Huella Digital de toda la red Dropi, verifica direcciones campo por campo, genera mensajes profesionales listos para WhatsApp, prioriza la cartera diaria por nivel de riesgo y protege cada envío antes de que salga.

Todo sin comandos, sin código, sin instalaciones adicionales. Si sabes chatear, sabes usar Shield.

---

## 📋 Tabla de contenidos

- [El problema que resuelve](#-el-problema-que-resuelve)
- [Cómo funciona](#-cómo-funciona)
- [Módulos](#-módulos)
  - [COPILOT — Captura inteligente de pedidos](#1️⃣-copilot--captura-inteligente-de-pedidos)
  - [GUARDIAN — Protección anti-devolución](#2️⃣-guardian--protección-anti-devolución)
  - [SCOUT — Búsqueda de productos](#3️⃣-scout--búsqueda-de-productos)
  - [DISPATCH — Gestión diaria de operaciones](#4️⃣-dispatch--gestión-diaria-de-operaciones)
- [Semáforo de riesgo](#-semáforo-de-riesgo)
- [Herramientas MCP](#-herramientas-mcp)
- [Países y monedas](#-países-y-monedas)
- [Reglas sagradas](#-reglas-sagradas)
- [Instalación](#-instalación)
- [Cómo se usa](#-cómo-se-usa)
- [Ejemplos reales](#-ejemplos-reales)
- [Qué funciona hoy y qué está simulado](#-qué-funciona-hoy-y-qué-está-simulado)
- [Tecnologías](#-tecnologías)
- [Licencia](#-licencia)

---

## 🎯 El problema que resuelve

El ecommerce COD en LATAM tiene un problema enorme: entre el 25% y 40% de los pedidos nunca se entregan. El vendedor paga el envío, el comprador rechaza el paquete, y el vendedor pierde el producto + el flete de ida + el flete de vuelta. Esto se llama RTO (Return to Origin) y es la causa número uno de quiebra de vendedores COD.

Las causas principales son tres:

**1. Compradores no confiables.** El vendedor no tiene forma de saber si la persona que pide por WhatsApp tiene historial de devoluciones con otros vendedores. Despacha a ciegas.

**2. Direcciones incorrectas o incompletas.** El comprador dice "Calle 45, Bogotá" sin barrio, sin número, sin referencia. El mensajero no encuentra la dirección y el paquete vuelve. Las direcciones incompletas causan entre el 15% y 25% de todos los RTOs.

**3. Confirmaciones tardías.** El comprador pidió hace 3 días. Para cuando el vendedor despacha, el comprador ya no quiere el producto o compró en otro lado. Confirmar antes de despachar reduce el RTO entre 30% y 50%.

Dropi Shield ataca estos tres problemas desde un solo lugar, antes de que el vendedor gaste un centavo en envío.

---

## ⚙️ Cómo funciona

Shield opera con una arquitectura simple pero poderosa:

```
WhatsApp Chat → Claude + SKILL.md → MCP Dropi → Decisión informada
```

1. El vendedor pega un chat de WhatsApp en Claude
2. Shield (SKILL.md) extrae todos los datos automáticamente
3. Se conecta al MCP oficial de Dropi para verificar dirección, consultar Huella Digital, cotizar envío
4. Genera un semáforo de riesgo con 4 factores
5. Recomienda la mejor acción al vendedor
6. Genera mensajes WhatsApp listos para copiar
7. Si el vendedor aprueba, crea el pedido via MCP

Shield RECOMIENDA pero NUNCA decide solo. El vendedor siempre tiene la última palabra.

---

## 🧩 Módulos

Shield integra 4 módulos en un solo archivo SKILL.md. No son herramientas separadas — trabajan juntos en cada interacción.

### 1️⃣ COPILOT — Captura inteligente de pedidos

COPILOT transforma chats desordenados de WhatsApp en pedidos verificados y listos para despachar. Es el módulo que más tiempo ahorra al vendedor.

**Extracción automática de datos:**
El vendedor pega el chat completo de WhatsApp tal cual. Shield identifica y extrae automáticamente:
- Nombre completo del comprador
- Número de teléfono
- Dirección de envío (calle, número, barrio, referencia)
- Ciudad y departamento/estado/provincia
- Producto(s) solicitado(s)
- Cantidad
- Objeciones detectadas ("está caro", "me lo pensaré", "para cuándo llega")

No hay formularios, no hay campos, no hay comandos. Solo pegar y listo.

**Verificación de dirección campo por campo:**
Una vez extraída la dirección, Shield la verifica usando search_cities y list_departments del MCP. Revisa que la ciudad exista, que el departamento coincida y que la dirección tenga todos los componentes necesarios: calle, número, barrio y referencia.

Si falta cualquier dato, Shield genera automáticamente un mensaje de WhatsApp profesional y amable para pedirle al comprador exactamente lo que falta. El vendedor solo copia y pega.

**Detección de objeciones:**
Shield analiza el chat buscando objeciones comunes del comprador. Si detecta frases como "está un poco caro", "lo voy a pensar" o "cuánto tarda", genera respuestas persuasivas profesionales que el vendedor puede enviar por WhatsApp.

**Consulta de Huella Digital:**
Antes de crear cualquier pedido, Shield consulta automáticamente la Huella Digital del comprador usando get_customer_fingerprint_profile del MCP. Esta herramienta cruza datos de TODA la red de Dropi en 11 países. Si ese comprador devolvió paquetes a otros vendedores, Shield lo sabe.

**Creación de pedido con confirmación humana:**
Cuando todo está verificado, Shield presenta un resumen completo al vendedor: datos del comprador, dirección verificada, semáforo de riesgo, recomendación y mensaje WhatsApp listo. Solo cuando el vendedor dice explícitamente que sí, Shield usa create_order del MCP para crear el pedido. Esta es la ÚNICA acción que requiere confirmación humana obligatoria.

---

### 2️⃣ GUARDIAN — Protección anti-devolución

GUARDIAN es el sistema de protección que opera en tres fases: antes, durante y después del despacho.

**ANTES del despacho — Evaluación de riesgo:**

Guardian calcula un semáforo de riesgo para cada comprador basado en 4 factores:

- **Huella Digital:** Probabilidad de entrega y devolución del comprador según historial en toda la red Dropi
- **Tiempo transcurrido:** Cuánto tiempo pasó desde que el comprador hizo el pedido
- **Hora del pedido:** Los pedidos de madrugada (1-5 AM) tienen mayor riesgo
- **Monto del pedido:** Montos muy altos en COD tienen mayor probabilidad de devolución

Fórmula del score:
```
score_base = probabilidad_de_entrega × 100
Ajuste por tiempo: <24h (+0), 24-48h (-5), 48-72h (-10), >72h (-15)
Ajuste por hora: 06-23h (+0), 23-01h (-5), 01-05h (-10)
Ajuste por monto: bajo (+0), alto (+0), muy alto (-10), extremo (-20)
score_final = máximo(0, mínimo(100, score_base + ajustes))
```

Si el semáforo es 🔴 (rojo), Guardian sugiere ofrecer prepago al comprador. Pero NUNCA le dice al comprador que tiene riesgo. El prepago se disfraza como una "Promoción VIP": paga ahora y recibe envío gratis o un descuento especial. El comprador siente que le dan un beneficio, no una barrera.

**DURANTE el despacho — Confirmación escalonada:**

Guardian genera confirmaciones escalonadas según el tiempo transcurrido:
- **Nivel 1 (0-24h):** Confirmación simple y amable
- **Nivel 2 (24-48h):** Confirmación con sentido de urgencia
- **Nivel 3 (>48h):** Reconfirmación completa con todos los datos

Cada nivel es un mensaje de WhatsApp listo para copiar y pegar.

**DESPUÉS del despacho — Seguimiento post-despacho:**

Guardian genera 4 mensajes de seguimiento según el estado del pedido:
1. **Pedido confirmado:** Agradecimiento y datos del pedido
2. **Despachado:** Datos de seguimiento y estimado de entrega
3. **En camino:** Aviso de que está próximo a llegar
4. **Entregado:** Agradecimiento y fidelización

Estos mensajes mantienen al comprador comprometido con la recepción del paquete y reducen significativamente las devoluciones.

---

### 3️⃣ SCOUT — Búsqueda de productos

SCOUT permite buscar productos en el catálogo de Dropi usando lenguaje natural. El vendedor describe lo que busca y Scout encuentra las mejores opciones.

**Búsqueda por descripción:**
El vendedor escribe cosas como "busca productos de skincare con buen margen" o "necesito fajas colombianas" y Scout busca en el catálogo usando list_products y list_categories del MCP.

**Filtrado inteligente:**
Scout filtra por categoría, precio, disponibilidad y margen de ganancia. Presenta los resultados organizados con toda la información relevante para que el vendedor tome la decisión.

**Conexión futura con Dropdata:**
En versiones futuras, Scout se conectará con Dropdata para analizar tendencias de mercado, productos ganadores y competencia por país.

NOTA: La cuenta de demostración no tiene productos cargados. Esta funcionalidad está declarada como simulada según las bases del hackathon.

---

### 4️⃣ DISPATCH — Gestión diaria de operaciones

DISPATCH organiza la operación diaria del vendedor. Es como tener un gerente de operaciones que cada mañana te dice exactamente qué hacer.

**Rutina matutina automática:**

Paso 1: Consulta list_orders para obtener todos los pedidos pendientes.

Paso 2: Para cada pedido consulta la Huella Digital del comprador.

Paso 3: Clasifica y prioriza toda la cartera por semáforo:
- ⭐ VIP → Despachar primero, son los compradores más confiables
- 🟢 Verde → Despachar con confianza
- 🟡 Amarillo → Enviar confirmación antes de despachar
- 🔴 Rojo → Ofrecer prepago como promoción
- ⚪ Sin datos → Confirmar antes de despachar

Paso 4: Genera un dashboard visual usando Artifacts de Claude que muestra:
- Total de pedidos por estado
- Distribución por semáforo
- Monto total en riesgo
- Acciones recomendadas para cada pedido
- Pedidos que necesitan atención urgente

**Watch list:**
DISPATCH mantiene una lista de pedidos en riesgo que el vendedor debe revisar primero. Los pedidos con semáforo 🔴 y los que llevan más de 48 horas sin confirmación aparecen al inicio.

**Mensajes masivos:**
DISPATCH puede generar mensajes de seguimiento para múltiples pedidos a la vez, organizados por estado. El vendedor copia y pega cada mensaje en WhatsApp.

---

## 🚦 Semáforo de riesgo

El semáforo es el corazón de Shield. Resume en un color la confiabilidad de cada comprador.

| Semáforo | Score | Significado | Acción recomendada |
|----------|-------|-------------|-------------------|
| 🟢 Verde | >80 | Comprador confiable | Despachar con confianza |
| 🟡 Amarillo | 50-80 | Riesgo moderado | Confirmar antes de despachar |
| 🔴 Rojo | <50 | Riesgo alto | Ofrecer prepago como promoción |
| ⭐ VIP | Entrega ≥85% | Comprador excelente | Despacho prioritario |
| ⚪ Sin datos | Datos insuficientes | Comprador nuevo | Confirmar antes de despachar |

**IMPORTANTE:** El semáforo y el score NUNCA se revelan al comprador. Son herramientas internas exclusivas del vendedor. El comprador nunca sabe que fue evaluado.

---

## 🔧 Herramientas MCP

Shield utiliza las 11 herramientas del MCP oficial de Dropi (https://mcp.dropi.co/mcp):

| # | Herramienta | Módulo | Función |
|---|------------|--------|---------|
| 1 | `get_customer_fingerprint_profile` | GUARDIAN | Consulta la Huella Digital del comprador en toda la red Dropi. Devuelve tipo de comprador, etiqueta de riesgo, probabilidad de entrega y probabilidad de devolución |
| 2 | `search_cities` | COPILOT | Verifica que la ciudad del comprador exista y sea válida para envío |
| 3 | `list_departments` | COPILOT | Verifica departamento, estado o provincia según el país |
| 4 | `list_products` | SCOUT | Busca productos en el catálogo de Dropi con filtros |
| 5 | `list_categories` | SCOUT | Lista categorías disponibles para filtrar búsquedas |
| 6 | `create_order` | COPILOT | Crea el pedido en Dropi. ÚNICA herramienta con confirmación humana obligatoria |
| 7 | `quote_shipping` | COPILOT | Cotiza el envío antes de crear el pedido |
| 8 | `list_orders` | DISPATCH | Lista todos los pedidos del vendedor con sus estados |
| 9 | `get_order` | DISPATCH | Obtiene el detalle completo de una orden específica |
| 10 | `list_statuses` | DISPATCH | Lista los estados disponibles para filtrar pedidos |
| 11 | `list_carriers` | COPILOT | Lista las transportadoras disponibles para el envío |

Todas las herramientas se conectan via OAuth 2.1 automático. El vendedor no necesita configurar tokens, API keys ni credenciales.

---

## 🌎 Países y monedas

Shield opera en los 11 países donde Dropi tiene presencia, con umbrales de monto calibrados en la moneda local de cada país:

| País | Moneda | Umbral bajo | Umbral alto | Muy alto | Costo devolución |
|------|--------|-------------|-------------|----------|-----------------|
| 🇨🇴 Colombia | COP | $100.000 | $200.000 | $500.000 | $18.000 |
| 🇲🇽 México | MXN | $500 | $1.000 | $2.500 | $120 |
| 🇪🇨 Ecuador | USD | $25 | $50 | $125 | $5 |
| 🇵🇪 Perú | PEN | S/95 | S/190 | S/475 | S/15 |
| 🇨🇱 Chile | CLP | $22.500 | $45.000 | $112.500 | $5.000 |
| 🇵🇦 Panamá | USD | $25 | $50 | $125 | $5 |
| 🇵🇾 Paraguay | PYG | ₲180.000 | ₲360.000 | ₲900.000 | ₲30.000 |
| 🇦🇷 Argentina | ARS | $22.500 | $45.000 | $112.500 | $3.000 |
| 🇬🇹 Guatemala | GTQ | Q190 | Q380 | Q950 | Q35 |
| 🇨🇷 Costa Rica | CRC | ₡12.500 | ₡25.000 | ₡62.500 | ₡3.000 |
| 🇻🇪 Venezuela | USD | $25 | $50 | $125 | $4 |

Los umbrales determinan los ajustes de score por monto:
- **Bajo:** Sin ajuste al score
- **Alto:** Sin ajuste al score
- **Muy alto:** -10 puntos al score
- **Extremo (>muy alto):** -20 puntos al score

---

## 📜 Reglas sagradas

Shield opera bajo 12 reglas inquebrantables que garantizan la ética, privacidad y efectividad del sistema:

| # | Regla | Descripción |
|---|-------|-------------|
| R1 | Invisibilidad | NUNCA revela scoring, riesgo, semáforo, VIP ni Huella Digital al comprador |
| R2 | Recomendar, no decidir | Shield recomienda pero el vendedor siempre tiene la última palabra |
| R3 | Confirmación humana | Solo create_order requiere aprobación explícita del vendedor |
| R4 | Sin credenciales | Nunca almacena ni solicita contraseñas, tokens o API keys |
| R5 | Transparencia al vendedor | Siempre muestra al vendedor el POR QUÉ de cada recomendación |
| R6 | Fallo seguro | Si el MCP falla, avisa al vendedor y continúa sin bloquear la operación |
| R7 | Privacidad en dashboards | Los Artifacts y dashboards no muestran datos sensibles del comprador |
| R8 | Simulaciones marcadas | Todo dato simulado se marca claramente como SIMULADO |
| R9 | Prepago invisible | El prepago siempre se disfraza como beneficio o promoción |
| R10 | Solo datos reales | No inventa datos, estadísticas ni resultados |
| R11 | Watch list primero | Los pedidos en riesgo se revisan antes que los demás |
| R12 | Monto alto = prepago | Montos muy altos siempre sugieren prepago como primera opción |

---

## 🚀 Instalación

Shield no requiere servidor, base de datos, dependencias, terminal ni código adicional. Solo necesitas dos cosas: Claude y el MCP de Dropi.

### Requisitos

- Una cuenta en [Claude](https://claude.ai) (funciona con plan gratuito)
- Una cuenta en [Dropi](https://dropi.co)

### Pasos para instalar

**Paso 1 — Descargar SKILL.md:**
Descarga el archivo `SKILL.md` de este repositorio. Es el único archivo que necesitas.

**Paso 2 — Crear proyecto en Claude:**
- Abre Claude en tu navegador → [claude.ai](https://claude.ai)
- Ve a **Configuración → Features → Claude Skills** y actívalo si no lo tienes activado
- Crea un nuevo proyecto (ponle el nombre que quieras)
- En la sección **Knowledge** del proyecto, sube el archivo `SKILL.md`

**Paso 3 — Conectar el MCP de Dropi:**
- Ve a **Configuración → Integrations → Add MCP Server**
- Nombre: Dropi MCP
- URL: `https://mcp.dropi.co/mcp`
- Autenticación: OAuth 2.1 (se configura automáticamente al conectar)
- Claude te pedirá autorizar la conexión con tu cuenta de Dropi la primera vez

**Paso 4 — Listo:**
Abre un chat dentro del proyecto y escribe cualquier cosa. Shield se activa automáticamente. No hay comandos de inicio, no hay configuración adicional.

### Verificar que funciona

Escribe en el chat: "¿Qué herramientas MCP tienes disponibles?"

Shield debería responder listando las 11 herramientas del MCP de Dropi. Si las ves, todo está conectado correctamente.

---

## 💬 Cómo se usa

Shield se opera completamente en lenguaje natural. No tiene comandos, menús ni botones. Hablas con él como hablarías con un asistente humano.

### Flujos principales

**Capturar un pedido desde WhatsApp:**
Pega el chat de WhatsApp directamente en Claude. Shield extrae todo, verifica la dirección, consulta la Huella Digital, genera el semáforo y te muestra el resumen con la recomendación. Si apruebas, crea el pedido.

**Evaluar un comprador:**
Escribe el teléfono o nombre del comprador y pide evaluar su riesgo. Shield consulta la Huella Digital y genera el semáforo.

**Buscar productos:**
Describe lo que buscas en lenguaje natural. Shield busca en el catálogo de Dropi y te muestra las opciones.

**Rutina diaria:**
Escribe algo como "¿cómo va mi operación?" o "rutina del día" y Shield consulta todos tus pedidos pendientes, los clasifica por riesgo y te genera el dashboard con las acciones recomendadas.

**Cotizar envío:**
Pide cotizar envío a cualquier ciudad y Shield usa quote_shipping para darte el precio con la transportadora activa.

**Seguimiento de pedidos:**
Pregunta por cualquier pedido y Shield consulta get_order para darte el estado actual y generar el mensaje de seguimiento correspondiente.

### Ejemplos de lo que puedes escribir

| Lo que escribes | Lo que hace Shield |
|----------------|-------------------|
| *[Pegas un chat de WhatsApp]* | Extrae datos, verifica dirección, consulta Huella Digital, genera semáforo y mensaje |
| "¿Este comprador es confiable?" | Consulta Huella Digital y genera semáforo 🟢🟡🔴 |
| "Búscame productos de skincare" | Busca en el catálogo de Dropi con filtros |
| "¿Cómo va mi operación hoy?" | Rutina diaria con dashboard y priorización |
| "Cotiza envío a Medellín" | Consulta quote_shipping con la transportadora activa |
| "¿Qué pedidos tengo pendientes?" | Lista pedidos con list_orders y los clasifica por riesgo |
| "Genera mensaje de confirmación para Carlos" | Crea mensaje WhatsApp según nivel de confirmación |
| "¿Cuánto me cuesta la devolución si envío a Chile?" | Muestra el costo de devolución según el país |

---

## 📌 Ejemplos reales

### Ejemplo 1: Pedido desde WhatsApp

**Entrada — Chat de WhatsApp pegado:**
```
Hola buenas quiero el sérum vitamina C
Soy Carlos Mendoza
Bogotá
3001234567
Calle 45
Está un poco caro pero bueno
```

**Salida de Shield:**
```
📋 DATOS EXTRAÍDOS
• Nombre: Carlos Mendoza
• Teléfono: 3001234567
• Ciudad: Bogotá ✅ (verificada con search_cities)
• Dirección: Calle 45
• Producto: Sérum vitamina C
• Objeción detectada: "está un poco caro"

⚠️ DIRECCIÓN INCOMPLETA
Falta: barrio y número de casa/apartamento
Mensaje sugerido para WhatsApp:
"Hola Carlos! Para asegurar que tu sérum llegue 
sin problemas, me ayudas con el barrio y número 
de casa o apartamento? 😊"

🚦 SEMÁFORO: 🟡 AMARILLO (68/100)
• Huella Digital: entrega 73%, devolución 22%
• Tiempo: pedido reciente (+0)
• Hora: horario normal (+0)
• Monto: rango bajo (+0)

📌 RECOMENDACIÓN: Confirmar dirección completa 
antes de despachar.

¿Creo el pedido cuando confirmes la dirección? 
(Necesito tu aprobación para usar create_order)
```

### Ejemplo 2: Rutina diaria

**Entrada:** "¿Cómo va mi operación hoy?"

**Salida:** Dashboard visual con pedidos priorizados por semáforo, acciones pendientes y mensajes de seguimiento listos para cada pedido.

---

## ✅ Qué funciona hoy y qué está simulado

### REAL — Probado con el MCP oficial de Dropi

| Funcionalidad | Herramienta MCP | Estado |
|--------------|----------------|--------|
| Huella Digital del comprador | get_customer_fingerprint_profile | ✅ Funcional |
| Semáforo de riesgo con 4 factores | Cálculo interno con datos del MCP | ✅ Funcional |
| Extractor de datos de WhatsApp | Procesamiento IA | ✅ Funcional |
| Verificación de ciudad | search_cities | ✅ Funcional |
| Verificación de departamento | list_departments | ✅ Funcional |
| Creación de pedido | create_order | ✅ Funcional |
| Cotización de envío | quote_shipping | ✅ Funcional |
| Lista de pedidos | list_orders | ✅ Funcional |
| Detalle de orden | get_order | ✅ Funcional |
| Estados de pedido | list_statuses | ✅ Funcional |
| Transportadoras | list_carriers | ✅ Funcional |
| Mensajes WhatsApp automáticos | Generación IA | ✅ Funcional |
| Dashboards visuales | Artifacts de Claude | ✅ Funcional |

### SIMULADO — Declarado según bases del hackathon

| Funcionalidad | Razón | Estado |
|--------------|-------|--------|
| Catálogo de productos | Cuenta nueva sin productos cargados | ⚠️ Simulado |
| Scout Dropdata | Sin cuenta Dropdata activa | ⚠️ Simulado |
| Historial de órdenes | Cuenta nueva sin órdenes reales | ⚠️ Simulado |

---

## 🛠️ Tecnologías

| Componente | Tecnología |
|-----------|-----------|
| Motor IA | Claude (Anthropic) |
| Conexión a Dropi | MCP oficial (https://mcp.dropi.co/mcp) |
| Autenticación | OAuth 2.1 automático |
| Visualización | Artifacts de Claude |
| Archivo principal | SKILL.md (un solo archivo) |
| Servidor requerido | Ninguno |
| Base de datos | Ninguna |
| Dependencias | Ninguna |

---

## 👤 Autor

Desarrollado para el Hackathon MCP de Dropi 2026.

---

## 📄 Licencia

MIT — ver archivo [LICENSE](LICENSE)
```
