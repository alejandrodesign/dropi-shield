# 🛡️ Dropi Shield

Copiloto inteligente de operaciones COD conectado al MCP oficial de Dropi. Convierte chats de WhatsApp en pedidos verificados, consulta la Huella Digital real de cada comprador y genera un semáforo de riesgo 🟢🟡🔴, organiza la operación diaria y genera mensajes listos para copiar en WhatsApp. Opera en los 11 países de Dropi.

## 🚀 Instalación

No requiere servidor, base de datos, dependencias ni código adicional. Solo necesitas:

1. **Claude** → [claude.ai](https://claude.ai)
2. **MCP de Dropi** → Se conecta automáticamente via OAuth

### Pasos para instalar

1. Descarga el archivo `SKILL.md` de este repositorio
2. Abre Claude en tu navegador
3. Ve a **Configuración → Features → Claude Skills** y actívalo
4. Crea un nuevo proyecto y sube `SKILL.md` como Knowledge del proyecto
5. Agrega el MCP remoto de Dropi:
   - Ve a **Configuración → Integrations → Add MCP Server**
   - URL: `https://mcp.dropi.co/mcp`
   - Autenticación: OAuth 2.1 (automática al conectar)
6. Abre un chat dentro del proyecto y escribe cualquier cosa. Shield se activa solo.

Eso es todo. Sin instalaciones, sin terminal, sin código.

## 💬 Cómo se usa

Shield se usa en lenguaje natural. No tiene comandos. Ejemplos:

| Lo que escribes | Lo que hace Shield |
|----------------|-------------------|
| *Pego un chat de WhatsApp* | Extrae datos, verifica dirección, consulta Huella Digital, genera semáforo y mensaje |
| *¿Este comprador es confiable?* | Consulta Huella Digital y genera semáforo 🟢🟡🔴 |
| *Búscame productos de skincare* | Busca en el catálogo de Dropi con filtros |
| *¿Cómo va mi operación hoy?* | Rutina diaria: prioriza pedidos por riesgo, genera dashboard |
| *Cotiza envío a Bogotá* | Consulta quote_shipping con la transportadora activa |

## 🧩 Módulos

| Módulo | Función |
|--------|---------|
| **COPILOT** | Captura pedidos desde chats de WhatsApp |
| **GUARDIAN** | Protección anti-devolución con Huella Digital y semáforo |
| **SCOUT** | Búsqueda inteligente de productos |
| **DISPATCH** | Gestión y priorización diaria de pedidos |

## 🔧 Herramientas MCP utilizadas

| # | Herramienta | Uso |
|---|------------|-----|
| 1 | `get_customer_fingerprint_profile` | Huella Digital del comprador |
| 2 | `search_cities` | Verificar ciudad |
| 3 | `list_departments` | Verificar departamento |
| 4 | `list_products` | Buscar catálogo |
| 5 | `list_categories` | Filtrar categorías |
| 6 | `create_order` | Crear pedido (confirmación humana) |
| 7 | `quote_shipping` | Cotizar envío |
| 8 | `list_orders` | Listar pedidos |
| 9 | `get_order` | Detalle de orden |
| 10 | `list_statuses` | Estados disponibles |
| 11 | `list_carriers` | Transportadoras |

## 🌎 Países soportados

Colombia 🇨🇴 · México 🇲🇽 · Ecuador 🇪🇨 · Perú 🇵🇪 · Chile 🇨🇱 · Panamá 🇵🇦 · Paraguay 🇵🇾 · Argentina 🇦🇷 · Guatemala 🇬🇹 · Costa Rica 🇨🇷 · Venezuela 🇻🇪

Cada país tiene umbrales de monto calibrados en su moneda local.

## 🚦 Semáforo de riesgo

| Semáforo | Score | Acción |
|----------|-------|--------|
| 🟢 Verde | >80 | Despachar con confianza |
| 🟡 Amarillo | 50-80 | Confirmar antes de despachar |
| 🔴 Rojo | <50 | Ofrecer prepago como promoción |
| ⭐ VIP | Entrega ≥85% | Despacho prioritario |
| ⚪ Sin datos | Insuficiente | Confirmar antes |

## 📜 Reglas

- NUNCA revela scoring ni riesgo al comprador
- Recomienda pero nunca decide — el vendedor siempre tiene la última palabra
- Solo `create_order` requiere confirmación humana
- Prepago siempre disfrazado como beneficio/promoción
- Si el MCP falla, avisa y continúa sin bloquear
- Todo dato simulado se marca claramente como SIMULADO

## 📄 Licencia

MIT — ver archivo [LICENSE](LICENSE)
