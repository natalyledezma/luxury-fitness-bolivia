#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Update inventory logic for TopStock/BotStock column structure."""

with open(r'c:\Users\PC\Desktop\antigravity\proyectolandingnat\index.html', 'rb') as f:
    raw = f.read()

text = raw.replace(b'\r\n', b'\n').replace(b'\r', b'\n').decode('utf-8')

# ── Helper: get first text-node content of a button (strips indicator spans)
# JS: const nombre = pbtn.firstChild && pbtn.firstChild.nodeType === 3
#       ? pbtn.firstChild.textContent.trim() : pbtn.textContent.trim();
GET_NOMBRE = "(pbtn.firstChild && pbtn.firstChild.nodeType === 3 ? pbtn.firstChild.textContent.trim() : pbtn.textContent.trim())"

# ── 1. CSS: add .pieza-btn.soldout rule after .pieza-btn.selected ─────────────

OLD_CSS_PIEZA = """    .pieza-btn.selected {
      background: #111 !important;
      color: white !important;
      border-color: #111 !important;
    }"""

NEW_CSS_PIEZA = """    .pieza-btn.selected {
      background: #111 !important;
      color: white !important;
      border-color: #111 !important;
    }
    .pieza-btn.soldout {
      opacity: 0.3 !important;
      text-decoration: line-through !important;
      cursor: not-allowed !important;
      pointer-events: none !important;
      background: white !important;
      color: #374151 !important;
      border-color: #e5e7eb !important;
    }"""

assert OLD_CSS_PIEZA in text, "CSS .pieza-btn.selected not found"
text = text.replace(OLD_CSS_PIEZA, NEW_CSS_PIEZA, 1)
print("1. CSS soldout rule added")

# ── 2. Replace getStock with getStockPieza + buildStockMap + buildCombinedStockMap ─

OLD_GET_STOCK = """    function getStock(datos, talla) {
      const raw = datos[`Stock${talla}`];
      if (!raw || raw.trim() === '') return null;
      const n = parseInt(raw);
      return isNaN(n) ? null : Math.max(0, n);
    }"""

NEW_GET_STOCK = """    function getStockPieza(datos, prefix, talla) {
      const raw = datos[`${prefix}Stock${talla}`];
      if (!raw || raw.trim() === '') return null;
      const n = parseInt(raw);
      return isNaN(n) ? null : Math.max(0, n);
    }

    function buildStockMap(datos, prefix) {
      const map = {};
      ['P', 'M', 'L', 'XL'].forEach(t => { map[t] = getStockPieza(datos, prefix, t); });
      return map;
    }

    function buildCombinedStockMap(datos) {
      const topMap = buildStockMap(datos, 'Top');
      const botMap = buildStockMap(datos, 'Bot');
      const combined = {};
      ['P', 'M', 'L', 'XL'].forEach(t => {
        const top = topMap[t], bot = botMap[t];
        if (top === null && bot === null) { combined[t] = null; }
        else { combined[t] = Math.max(top !== null ? top : 0, bot !== null ? bot : 0); }
      });
      return combined;
    }"""

assert OLD_GET_STOCK in text, "getStock function not found"
text = text.replace(OLD_GET_STOCK, NEW_GET_STOCK, 1)
print("2. getStock replaced with getStockPieza + buildStockMap + buildCombinedStockMap")

# ── 3. Add actualizarBotonesPieza and actualizarBotonesPiezaPorTalla before mostrarBadgeAgotado ─

OLD_BADGE_ANCHOR = "    function mostrarBadgeAgotado(card) {"

NEW_PIEZA_FNS = (
    "    function actualizarBotonesPieza(card, datos) {\n"
    "      const tallas = ['P', 'M', 'L', 'XL'];\n"
    "      card.querySelectorAll('.pieza-btn').forEach(pbtn => {\n"
    "        const nombre = " + GET_NOMBRE + ";\n"
    "        const prefix = nombre === 'Top' ? 'Top' : 'Bot';\n"
    "        const stockMap = buildStockMap(datos, prefix);\n"
    "        const conInfo = tallas.filter(t => stockMap[t] !== null);\n"
    "        const totalStock = conInfo.reduce((sum, t) => sum + (stockMap[t] || 0), 0);\n"
    "        const pocoStock = conInfo.some(t => stockMap[t] !== null && stockMap[t] > 0 && stockMap[t] <= 3);\n"
    "        const ind = pbtn.querySelector('.pieza-ind');\n"
    "        if (ind) ind.remove();\n"
    "        pbtn.disabled = false;\n"
    "        pbtn.classList.remove('soldout', 'selected');\n"
    "        if (conInfo.length > 0 && totalStock === 0) {\n"
    "          pbtn.disabled = true;\n"
    "          pbtn.classList.add('soldout');\n"
    "          const i = document.createElement('span');\n"
    "          i.className = 'pieza-ind';\n"
    "          i.textContent = ' \U0001f534';\n"
    "          pbtn.appendChild(i);\n"
    "        } else if (pocoStock) {\n"
    "          const i = document.createElement('span');\n"
    "          i.className = 'pieza-ind';\n"
    "          i.textContent = ' \U0001f7e1';\n"
    "          pbtn.appendChild(i);\n"
    "        }\n"
    "      });\n"
    "    }\n"
    "\n"
    "    function actualizarBotonesPiezaPorTalla(card, datos, talla) {\n"
    "      card.querySelectorAll('.pieza-btn').forEach(pbtn => {\n"
    "        const nombre = " + GET_NOMBRE + ";\n"
    "        const prefix = nombre === 'Top' ? 'Top' : 'Bot';\n"
    "        const stock = getStockPieza(datos, prefix, talla);\n"
    "        const ind = pbtn.querySelector('.pieza-ind');\n"
    "        if (ind) ind.remove();\n"
    "        pbtn.disabled = false;\n"
    "        pbtn.classList.remove('soldout');\n"
    "        if (stock === 0) {\n"
    "          pbtn.disabled = true;\n"
    "          pbtn.classList.add('soldout');\n"
    "          if (pbtn.classList.contains('selected')) pbtn.classList.remove('selected');\n"
    "          const i = document.createElement('span');\n"
    "          i.className = 'pieza-ind';\n"
    "          i.textContent = ' \U0001f534';\n"
    "          pbtn.appendChild(i);\n"
    "        } else if (stock !== null && stock <= 3) {\n"
    "          const i = document.createElement('span');\n"
    "          i.className = 'pieza-ind';\n"
    "          i.textContent = ' \U0001f7e1';\n"
    "          pbtn.appendChild(i);\n"
    "        }\n"
    "      });\n"
    "    }\n"
    "\n"
    "    function mostrarBadgeAgotado(card) {"
)

assert OLD_BADGE_ANCHOR in text, "mostrarBadgeAgotado anchor not found"
text = text.replace(OLD_BADGE_ANCHOR, NEW_PIEZA_FNS, 1)
print("3. actualizarBotonesPieza + actualizarBotonesPiezaPorTalla added")

# ── 4. Replace aplicarInventario ─────────────────────────────────────────────

OLD_APLICAR = """    // ── Motor principal ──────────────────────────────────────────────
    function aplicarInventario(inventario) {
      document.querySelectorAll('.product-card').forEach(card => {
        const codigo = card.dataset.code;
        const datosNuevos = inventario[codigo];
        if (!datosNuevos) return;

        // Saltar si no hubo cambios en este producto (evita parpadeos innecesarios)
        if (_ultimoInventario[codigo] &&
            JSON.stringify(datosNuevos) === JSON.stringify(_ultimoInventario[codigo])) return;

        actualizarPrecio(card, datosNuevos);

        const tallas = ['P', 'M', 'L', 'XL'];
        const stockMap = {};
        tallas.forEach(t => { stockMap[t] = getStock(datosNuevos, t); });
        actualizarTallas(card, stockMap);

        const conInfo = tallas.filter(t => stockMap[t] !== null);
        const todasEnCero = conInfo.length > 0 && conInfo.every(t => stockMap[t] === 0);
        if (todasEnCero) { mostrarBadgeAgotado(card); }
        else             { limpiarBadgeAgotado(card); }
      });
      _ultimoInventario = inventario;
    }"""

NEW_APLICAR = """    // ── Motor principal ──────────────────────────────────────────────
    function aplicarInventario(inventario) {
      const tallas = ['P', 'M', 'L', 'XL'];
      document.querySelectorAll('.product-card').forEach(card => {
        const codigo = card.dataset.code;
        const datosNuevos = inventario[codigo];
        if (!datosNuevos) return;

        if (_ultimoInventario[codigo] &&
            JSON.stringify(datosNuevos) === JSON.stringify(_ultimoInventario[codigo])) return;

        actualizarPrecio(card, datosNuevos);

        const esDePiezas = card.querySelectorAll('.pieza-btn').length > 0;

        if (esDePiezas) {
          // 2-piece product: talla stock depends on selected piece
          const selectedPieza = card.querySelector('.pieza-btn.selected');
          if (selectedPieza) {
            const nombre = (selectedPieza.firstChild && selectedPieza.firstChild.nodeType === 3 ? selectedPieza.firstChild.textContent.trim() : selectedPieza.textContent.trim());
            const prefix = nombre === 'Top' ? 'Top' : 'Bot';
            actualizarTallas(card, buildStockMap(datosNuevos, prefix));
          } else {
            actualizarTallas(card, buildCombinedStockMap(datosNuevos));
          }
          actualizarBotonesPieza(card, datosNuevos);
          // Re-apply talla-specific piece indicators if a talla is already selected
          const selectedTalla = card.querySelector('.talla-btn.selected');
          if (selectedTalla) actualizarBotonesPiezaPorTalla(card, datosNuevos, selectedTalla.textContent.trim());
          // AGOTADO badge: only when BOTH pieces are fully out of stock
          const topMap = buildStockMap(datosNuevos, 'Top');
          const botMap = buildStockMap(datosNuevos, 'Bot');
          const topInfo = tallas.filter(t => topMap[t] !== null);
          const botInfo = tallas.filter(t => botMap[t] !== null);
          const topAgotado = topInfo.length > 0 && topInfo.every(t => topMap[t] === 0);
          const botAgotado = botInfo.length > 0 && botInfo.every(t => botMap[t] === 0);
          if (topAgotado && botAgotado) { mostrarBadgeAgotado(card); }
          else { limpiarBadgeAgotado(card); }
        } else {
          // 1-piece product: use TopStock columns only
          const stockMap = buildStockMap(datosNuevos, 'Top');
          actualizarTallas(card, stockMap);
          const conInfo = tallas.filter(t => stockMap[t] !== null);
          const todasEnCero = conInfo.length > 0 && conInfo.every(t => stockMap[t] === 0);
          if (todasEnCero) { mostrarBadgeAgotado(card); }
          else { limpiarBadgeAgotado(card); }
        }
      });
      _ultimoInventario = inventario;
    }"""

assert OLD_APLICAR in text, "aplicarInventario not found"
text = text.replace(OLD_APLICAR, NEW_APLICAR, 1)
print("4. aplicarInventario updated")

# ── 5. Update seleccionarPieza to refresh talla stock on piece selection ──────

OLD_SEL_PIEZA = """    function seleccionarPieza(btn) {
      const card = btn.closest('.product-card');
      card.querySelectorAll('.pieza-btn').forEach(b => b.classList.remove('selected'));
      btn.classList.add('selected');
      card.querySelectorAll('.talla-btn').forEach(b => b.classList.remove('selected'));
      const msg = card.querySelector('.val-msg');
      if (msg) msg.remove();
    }"""

NEW_SEL_PIEZA = (
    "    function seleccionarPieza(btn) {\n"
    "      const card = btn.closest('.product-card');\n"
    "      card.querySelectorAll('.pieza-btn').forEach(b => b.classList.remove('selected'));\n"
    "      btn.classList.add('selected');\n"
    "      card.querySelectorAll('.talla-btn').forEach(b => b.classList.remove('selected'));\n"
    "      const msg = card.querySelector('.val-msg');\n"
    "      if (msg) msg.remove();\n"
    "      const datos = _ultimoInventario[card.dataset.code];\n"
    "      if (datos) {\n"
    "        const nombre = " + GET_NOMBRE.replace('pbtn', 'btn') + ";\n"
    "        const prefix = nombre === 'Top' ? 'Top' : 'Bot';\n"
    "        actualizarTallas(card, buildStockMap(datos, prefix));\n"
    "      }\n"
    "    }"
)

assert OLD_SEL_PIEZA in text, "seleccionarPieza not found"
text = text.replace(OLD_SEL_PIEZA, NEW_SEL_PIEZA, 1)
print("5. seleccionarPieza updated")

# ── 6. Update seleccionarTalla to update piece buttons per talla ──────────────

OLD_SEL_TALLA = """    function seleccionarTalla(btn) {
      if (btn.disabled || btn.classList.contains('soldout')) return;
      const card = btn.closest('.product-card');
      card.querySelectorAll('.talla-btn').forEach(b => b.classList.remove('selected'));
      btn.classList.add('selected');
      const msg = card.querySelector('.val-msg');
      if (msg) msg.remove();
    }"""

NEW_SEL_TALLA = """    function seleccionarTalla(btn) {
      if (btn.disabled || btn.classList.contains('soldout')) return;
      const card = btn.closest('.product-card');
      card.querySelectorAll('.talla-btn').forEach(b => b.classList.remove('selected'));
      btn.classList.add('selected');
      const msg = card.querySelector('.val-msg');
      if (msg) msg.remove();
      const datos = _ultimoInventario[card.dataset.code];
      if (datos && card.querySelectorAll('.pieza-btn').length > 0) {
        actualizarBotonesPiezaPorTalla(card, datos, btn.textContent.trim());
      }
    }"""

assert OLD_SEL_TALLA in text, "seleccionarTalla not found"
text = text.replace(OLD_SEL_TALLA, NEW_SEL_TALLA, 1)
print("6. seleccionarTalla updated")

# ── 7. Update seleccionarColor to reset piece+talla stock indicators ──────────

OLD_SEL_COLOR_END = """      card.querySelectorAll('.pieza-btn').forEach(b => b.classList.remove('selected'));
      card.querySelectorAll('.talla-btn').forEach(b => b.classList.remove('selected'));
      const msg = card.querySelector('.val-msg');
      if (msg) msg.remove();
    }"""

NEW_SEL_COLOR_END = """      card.querySelectorAll('.pieza-btn').forEach(b => b.classList.remove('selected'));
      card.querySelectorAll('.talla-btn').forEach(b => b.classList.remove('selected'));
      const msg = card.querySelector('.val-msg');
      if (msg) msg.remove();
      const datos = _ultimoInventario[card.dataset.code];
      if (datos && card.querySelectorAll('.pieza-btn').length > 0) {
        actualizarBotonesPieza(card, datos);
        actualizarTallas(card, buildCombinedStockMap(datos));
      }
    }"""

assert OLD_SEL_COLOR_END in text, "seleccionarColor end not found"
text = text.replace(OLD_SEL_COLOR_END, NEW_SEL_COLOR_END, 1)
print("7. seleccionarColor updated")

# ── 8. Add descontarStockLocal before agregarAlCarritoDesdeCard ───────────────

OLD_AGREGAR_ANCHOR = "    function agregarAlCarritoDesdeCard(card) {"

NEW_DESCONTAR = (
    "    function descontarStockLocal(card, pieza, talla) {\n"
    "      const codigo = card.dataset.code;\n"
    "      if (!_ultimoInventario[codigo]) return;\n"
    "      const prefix = pieza === 'Top' ? 'Top' : (pieza ? 'Bot' : 'Top');\n"
    "      const key = `${prefix}Stock${talla}`;\n"
    "      const current = parseInt(_ultimoInventario[codigo][key] || '0');\n"
    "      if (current > 0) _ultimoInventario[codigo][key] = String(current - 1);\n"
    "      const datos = _ultimoInventario[codigo];\n"
    "      if (card.querySelectorAll('.pieza-btn').length > 0) {\n"
    "        const selectedPieza = card.querySelector('.pieza-btn.selected');\n"
    "        if (selectedPieza) {\n"
    "          const nombre = (selectedPieza.firstChild && selectedPieza.firstChild.nodeType === 3 ? selectedPieza.firstChild.textContent.trim() : selectedPieza.textContent.trim());\n"
    "          const pfx = nombre === 'Top' ? 'Top' : 'Bot';\n"
    "          actualizarTallas(card, buildStockMap(datos, pfx));\n"
    "        }\n"
    "        actualizarBotonesPieza(card, datos);\n"
    "        const selectedTalla = card.querySelector('.talla-btn.selected');\n"
    "        if (selectedTalla) actualizarBotonesPiezaPorTalla(card, datos, selectedTalla.textContent.trim());\n"
    "      } else {\n"
    "        actualizarTallas(card, buildStockMap(datos, 'Top'));\n"
    "      }\n"
    "    }\n"
    "\n"
    "    function agregarAlCarritoDesdeCard(card) {"
)

assert OLD_AGREGAR_ANCHOR in text, "agregarAlCarritoDesdeCard anchor not found"
text = text.replace(OLD_AGREGAR_ANCHOR, NEW_DESCONTAR, 1)
print("8. descontarStockLocal added")

# ── 9. Call descontarStockLocal in agregarAlCarritoDesdeCard after guardar ────

OLD_GUARDAR = """      guardarCarrito();
      actualizarBadge();
      const btn = card.querySelector('.btn-agregar');"""

NEW_GUARDAR = """      guardarCarrito();
      actualizarBadge();
      descontarStockLocal(card, pieza, talla);
      const btn = card.querySelector('.btn-agregar');"""

assert OLD_GUARDAR in text, "guardarCarrito+actualizarBadge not found"
text = text.replace(OLD_GUARDAR, NEW_GUARDAR, 1)
print("9. descontarStockLocal called after cart add")

with open(r'c:\Users\PC\Desktop\antigravity\proyectolandingnat\index.html', 'wb') as f:
    f.write(text.replace('\n', '\r\n').encode('utf-8'))

print("\nAll done. File written successfully.")
