```markdown
# 🛡️ Dropi Shield

![Hackathon](https://img.shields.io/badge/Hackathon-Dropi%20MCP-orange)
![Claude](https://img.shields.io/badge/Claude-Skill-purple)
![MCP Tools](https://img.shields.io/badge/MCP%20Tools-11-blue)
![Países](https://img.shields.io/badge/Países-11%20LATAM-green)

**Copiloto inteligente de operaciones COD construido como una Skill de Claude conectada al MCP oficial de Dropi.**

Convierte el caos diario del dropshipping — chats de WhatsApp sin procesar, compradores desconocidos, devoluciones inesperadas — en un flujo ordenado y protegido:

> **ENCONTRAR → CAPTURAR → VERIFICAR → DESPACHAR → PROTEGER**

---

## ¿Para quién es?

Para cualquier vendedor que opere con Dropi en los 11 países latinoamericanos: desde el emprendedor que maneja 5 pedidos al día desde su celular, hasta el equipo de operaciones que procesa 50 chats simultáneos.

No requiere conocimientos técnicos, ni comandos, ni instalar nada más allá del MCP de Dropi.

---

## ¿Qué hace?

### 🔍 SCOUT — Encuentra productos rentables
Calcula el margen real descontando devoluciones antes de que pongas un peso en publicidad. Si no sabes qué vender, el Niche Detector sugiere nichos con margen viable para tu país.

### 📋 COPILOT — Captura y verifica pedidos
Pega un chat de WhatsApp y Shield extrae automáticamente nombre, dirección, producto y variante. Verifica la dirección campo por campo — las incompletas causan el 15-25% de los RTOs. Detecta objeciones del comprador y genera la respuesta persuasiva lista para copiar.

### 🛡️ GUARDIAN — Protege cada despacho
Consulta la Huella Digital real del comprador vía MCP (`get_customer_fingerprint_profile`) y genera un semáforo combinando historial de entrega con 3 factores operativos: tiempo transcurrido desde el pedido, hora en que fue hecho y monto del pedido.

| Semáforo | Significado | Acción sugerida |
|----------|-------------|-----------------|
| 🟢 >80 | Bajo riesgo | Despachar con confianza |
| 🟡 50-80 | Riesgo medio | Confirmar antes de despachar |
| 🔴 <50 | Alto riesgo | Ofrecer prepago como promoción |
| ⚪ Sin datos | Sin historial | Confirmar y crear huella |
| ⭐ VIP | ≥85% entregas | Trato prioritario |

Los compradores de riesgo reciben oferta de prepago presentada como promoción — sin que el comprador sepa jamás que fue evaluado.

### 📅 RUTINA — Organiza tu operación diaria
Cada mañana revisa todos los pedidos pendientes, los puntúa, los ordena por semáforo y te dice exactamente qué hacer con cada uno. Al cerrar el día genera un resumen ejecutivo visual con distribución de riesgos y margen estimado.

---

## Instalación en 3 pasos

### Paso 1 — Instala el MCP de Dropi
Asegúrate de tener el Dropi MCP Server (https://mcp.dropi.co/mcp) configurado en Claude. La autenticación es automática vía OAuth 2.1 con tu cuenta Dropi.

### Paso 2 — Carga la Skill
Abre el archivo `skills/dropi-shield/SKILL.md` de este repositorio y copia todo su contenido.

### Paso 3 — Activa en Claude
Pega el contenido en un nuevo chat de Claude y empieza a hablar naturalmente:

- **"Buenos días"** → Inicia la Rutina Matutina
- **Pega un chat de WhatsApp** → Activa el Copilot automáticamente
- **"Cierre del día"** → Genera el resumen ejecutivo
- **Un número de teléfono** → Activa el Guardian

No necesitas comandos. Shield detecta la intención automáticamente.

---

## Ejemplo — Carlos Mendoza

**Lo que el vendedor pega en Claude:**

```
Buenos días! Me interesa el cinturón reductor talla M negro.
Soy Carlos Mendoza, vivo en Calle 45 #12-30 Bogotá.
Mi teléfono es 3001234567. Está un poco caro...
```

**Lo que Dropi Shield responde:**

```
📋 DATOS EXTRAÍDOS
- Nombre: Carlos Mendoza
- Producto: Cinturón reductor talla M negro
- Dirección: Calle 45 #12-30, Bogotá
- Teléfono: 3001234567

⚠️ DIRECCIÓN INCOMPLETA
Falta: barrio/localidad
Acción: Solicitar antes de crear la orden

🛡️ HUELLA DIGITAL — Score 68/100 🟡
- Probabilidad de entrega: 72%
- Probabilidad de devolución: 28%
- Factor tiempo: pedido hace 6h (+0)
- Factor hora: 14:00h (+0)
- Factor monto: dentro de rango normal (+0)

💬 OBJECIÓN DETECTADA: "está un poco caro"
Respuesta sugerida lista para copiar en WhatsApp.

✅ ¿Creo esta orden en Dropi una vez confirmes el barrio?
```

---

## Países soportados

| País | Moneda | Umbral bajo | Umbral alto | Muy alto |
|------|--------|-------------|-------------|----------|
| Colombia | COP | $100.000 | $200.000 | $500.000 |
| México | MXN | $500 | $1.000 | $2.500 |
| Ecuador | USD | $25 | $50 | $125 |
| Perú | PEN | S/95 | S/190 | S/475 |
| Chile | CLP | $22.500 | $45.000 | $112.500 |
| Panamá | USD | $25 | $50 | $125 |
| Paraguay | PYG | ₲180.000 | ₲360.000 | ₲900.000 |
| Argentina | ARS | $22.500 | $45.000 | $112.500 |
| Guatemala | GTQ | Q190 | Q380 | Q950 |
| Costa Rica | CRC | ₡12.500 | ₡25.000 | ₡62.500 |
| Venezuela | USD | $25 | $50 | $125 |

---

## Herramientas MCP utilizadas

Dropi Shield utiliza las 11 herramientas reales del MCP oficial de Dropi:

| Tool | Para qué se usa |
|------|-----------------|
| `get_customer_fingerprint_profile` | Huella Digital y semáforo de riesgo |
| `list_products` | Buscar productos |
| `list_categories` | Explorar categorías |
| `create_order` | Crear orden con confirmación del vendedor |
| `list_orders` | Revisar pedidos pendientes |
| `get_order` | Consultar detalle de una orden |
| `list_statuses` | Consultar estados disponibles |
| `list_carriers` | Consultar transportadoras |
| `search_cities` | Verificar ciudades |
| `list_departments` | Verificar departamentos |
| `quote_shipping` | Cotizar envíos |
---

## Transparencia — REAL vs SIMULADO

Declarado para transparencia:

### ✅ REAL
- Integración con el MCP oficial de Dropi
- Consulta real de Huella Digital con `get_customer_fingerprint_profile`
- Lógica del semáforo de riesgo 🟢🟡🔴⚪
- Extracción de datos desde chats de WhatsApp
- Verificación de direcciones
- Generación de mensajes listos para copiar
- Dashboards visuales en Artifacts
- Flujo completo ENCONTRAR → CAPTURAR → VERIFICAR → DESPACHAR → PROTEGER

### ⚠️ SIMULADO
- Historial de órdenes, por ser una cuenta nueva sin pedidos reales
- Catálogo de productos, por no tener productos cargados en la cuenta de prueba
- Datos de ejemplo mostrados en dashboards

---

## Estructura del repositorio

```
dropi-shield/
├── README.md
├── LICENSE
└── skills/
    └── dropi-shield/
        └── SKILL.md
```

---

## Licencia

Este proyecto está bajo la Licencia MIT.

---

Desarrollado para el **Hackathon Dropi MCP** por [@alejandrodesign](https://github.com/alejandrodesign)
```
